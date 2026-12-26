from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
import wave
from pathlib import Path

from chitra_tts.rasa_dataset import (
    RasaDatasetValidationError,
    validate_rasa_hindi_female_dataset,
)

DATASET = "ai4bharat/Rasa"
REVISION = "632f55c7ac590219d41cd7adffce5b440e4604f5"
LICENSE = "CC-BY-4.0"
RATE = 22_050


def write_wav(path: Path, sample_value: int = 0) -> None:
    frame = int(sample_value).to_bytes(2, byteorder="little", signed=True)
    with wave.open(str(path), "wb") as writer:
        writer.setnchannels(1)
        writer.setsampwidth(2)
        writer.setframerate(RATE)
        writer.writeframes(frame * RATE)


def sample(sample_id: str, split: str, source_split: str, source_name: str) -> dict:
    return {
        "id": sample_id,
        "text": "नमस्ते।",
        "audio_path": f"wavs/{sample_id}.wav",
        "audio_sha256": "",
        "split": split,
        "source_split": source_split,
        "source_filename": source_name,
        "speaker_gender": "female",
        "language": "Hindi",
        "style": "neutral",
        "sample_rate": RATE,
        "dataset": DATASET,
        "revision": REVISION,
        "license": LICENSE,
    }


class RasaDatasetIntegrityTests(unittest.TestCase):
    def create_dataset(self, root: Path) -> list[dict]:
        (root / "wavs").mkdir()
        rows = [
            sample("rasa_train_001", "train", "train", "train-001.wav"),
            sample("rasa_val_001", "validation", "train", "train-002.wav"),
            sample("rasa_test_001", "test", "test", "test-001.wav"),
        ]
        for index, row in enumerate(rows, start=1):
            wav_path = root / row["audio_path"]
            write_wav(wav_path, sample_value=index * 512)
            row["audio_sha256"] = hashlib.sha256(wav_path.read_bytes()).hexdigest()
        (root / "manifest.jsonl").write_text(
            "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows),
            encoding="utf-8",
        )
        for split in ("train", "validation", "test"):
            split_rows = [row for row in rows if row["split"] == split]
            (root / f"metadata_{split}.csv").write_text(
                "".join(f'{row["id"]}|{row["text"]}|{row["text"]}\n' for row in split_rows),
                encoding="utf-8",
            )
        summary = {
            "dataset": DATASET,
            "config": "Hindi",
            "revision": REVISION,
            "license": LICENSE,
            "language_filter": "Hindi",
            "speaker_gender_filter": "female",
            "style_filter": "neutral",
            "sample_rate": RATE,
            "audio_format": "mono PCM-16 WAV",
            "counts": {"train": 1, "validation": 1, "test": 1},
            "metadata_rows": {"train": 1, "validation": 1, "test": 1},
            "complete_import": True,
            "test_split_used_for_training": False,
        }
        (root / "import_summary.json").write_text(
            json.dumps(summary), encoding="utf-8"
        )
        return rows

    def test_valid_dataset_passes_all_integrity_gates(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self.create_dataset(root)
            result = validate_rasa_hindi_female_dataset(root)
            self.assertEqual(result["counts"], {"train": 1, "validation": 1, "test": 1})
            self.assertTrue(result["sha256_verified"])
            self.assertTrue(result["held_out_test_preserved"])
            self.assertEqual(result["total_samples"], 3)

    def test_audio_checksum_mismatch_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self.create_dataset(root)
            with (root / "wavs/rasa_train_001.wav").open("ab") as stream:
                stream.write(b"tampered")
            with self.assertRaisesRegex(RasaDatasetValidationError, "SHA-256"):
                validate_rasa_hindi_female_dataset(root)

    def test_metadata_manifest_text_mismatch_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self.create_dataset(root)
            (root / "metadata_train.csv").write_text(
                "rasa_train_001|गलत पाठ।|गलत पाठ।\n", encoding="utf-8"
            )
            with self.assertRaisesRegex(RasaDatasetValidationError, "mismatch"):
                validate_rasa_hindi_female_dataset(root)

    def test_latin_or_hinglish_training_text_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            rows = self.create_dataset(root)
            rows[0]["text"] = "मेरा phone खो गया।"
            rows[0]["audio_sha256"] = hashlib.sha256(
                (root / rows[0]["audio_path"]).read_bytes()
            ).hexdigest()
            (root / "manifest.jsonl").write_text(
                "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows),
                encoding="utf-8",
            )
            (root / "metadata_train.csv").write_text(
                f'{rows[0]["id"]}|{rows[0]["text"]}|{rows[0]["text"]}\n',
                encoding="utf-8",
            )
            with self.assertRaisesRegex(RasaDatasetValidationError, "Latin/English"):
                validate_rasa_hindi_female_dataset(root)

    def test_numeric_transcripts_must_be_normalized_to_spoken_hindi(self) -> None:
        for text in ("मेरे पास २५ किताबें हैं।", "मेरे पास 25 किताबें हैं।"):
            with self.subTest(text=text), tempfile.TemporaryDirectory() as folder:
                root = Path(folder)
                rows = self.create_dataset(root)
                rows[0]["text"] = text
                (root / "manifest.jsonl").write_text(
                    "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows),
                    encoding="utf-8",
                )
                (root / "metadata_train.csv").write_text(
                    f'{rows[0]["id"]}|{text}|{text}\n', encoding="utf-8"
                )
                with self.assertRaisesRegex(
                    RasaDatasetValidationError, "(?i)spoken Hindi|unsupported Hindi graphemes"
                ):
                    validate_rasa_hindi_female_dataset(root)

    def test_byte_identical_audio_across_splits_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            rows = self.create_dataset(root)
            first_audio = root / rows[0]["audio_path"]
            test_audio = root / rows[2]["audio_path"]
            test_audio.write_bytes(first_audio.read_bytes())
            rows[2]["audio_sha256"] = hashlib.sha256(test_audio.read_bytes()).hexdigest()
            (root / "manifest.jsonl").write_text(
                "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(RasaDatasetValidationError, "byte-identical audio content"):
                validate_rasa_hindi_female_dataset(root)

    def test_duplicate_source_audio_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            rows = self.create_dataset(root)
            rows[1]["source_filename"] = rows[0]["source_filename"]
            (root / "manifest.jsonl").write_text(
                "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(RasaDatasetValidationError, "source audio duplicate"):
                validate_rasa_hindi_female_dataset(root)

    def test_summary_counts_require_exact_non_negative_json_integers(self) -> None:
        invalid_values = (True, 1.0, 1.5, "1", -1)
        for field in ("counts", "metadata_rows"):
            for invalid_value in invalid_values:
                with self.subTest(field=field, value=invalid_value), tempfile.TemporaryDirectory() as folder:
                    root = Path(folder)
                    self.create_dataset(root)
                    summary_path = root / "import_summary.json"
                    summary = json.loads(summary_path.read_text(encoding="utf-8"))
                    summary[field]["train"] = invalid_value
                    summary_path.write_text(json.dumps(summary), encoding="utf-8")

                    if type(invalid_value) is int and invalid_value < 0:
                        with self.assertRaises(RasaDatasetValidationError):
                            validate_rasa_hindi_female_dataset(root)
                    else:
                        with self.assertRaisesRegex(
                            RasaDatasetValidationError,
                            rf"(?i){field}\\.train.*non-negative JSON integer",
                        ):
                            validate_rasa_hindi_female_dataset(root)

    def test_held_out_test_cannot_be_marked_as_training_data(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self.create_dataset(root)
            summary = json.loads((root / "import_summary.json").read_text(encoding="utf-8"))
            summary["test_split_used_for_training"] = True
            (root / "import_summary.json").write_text(json.dumps(summary), encoding="utf-8")
            with self.assertRaisesRegex(RasaDatasetValidationError, "(?i)held-out test") as caught:
                validate_rasa_hindi_female_dataset(root)
            self.assertIn("test", str(caught.exception).casefold())

    def test_path_traversal_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            rows = self.create_dataset(root)
            rows[0]["audio_path"] = "../outside.wav"
            (root / "manifest.jsonl").write_text(
                "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(RasaDatasetValidationError, "safe wavs"):
                validate_rasa_hindi_female_dataset(root)


if __name__ == "__main__":
    unittest.main()
