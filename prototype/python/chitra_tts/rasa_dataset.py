"""Fail-closed, dependency-free integrity validation for the pinned Rasa corpus."""
from __future__ import annotations

import csv
import hashlib
import json
import re
import wave
from pathlib import Path, PurePosixPath
from typing import Any

from .language.hindi_inventory import missing_training_characters
from .training_text import normalize_hindi_training_text

DATASET = "ai4bharat/Rasa"
REVISION = "632f55c7ac590219d41cd7adffce5b440e4604f5"
LICENSE = "CC-BY-4.0"
SAMPLE_RATE_HZ = 22_050
SPLITS = ("train", "validation", "test")
_SHA256 = re.compile(r"[0-9a-f]{64}")


class RasaDatasetValidationError(ValueError):
    """The local Rasa package is incomplete or failed an integrity check."""


def _json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise RasaDatasetValidationError(f"{path.name} पढ़ी नहीं जा सकी: {exc}") from exc


def _digest(path: Path) -> str:
    value = hashlib.sha256()
    try:
        with path.open("rb") as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                value.update(block)
    except OSError as exc:
        raise RasaDatasetValidationError(f"Audio file पढ़ी नहीं जा सकी: {path.name}") from exc
    return value.hexdigest()


def _hindi_text(value: Any, sample_id: str) -> str:
    if not isinstance(value, str) or not value.strip() or "|" in value or "\n" in value or "\r" in value:
        raise RasaDatasetValidationError(f"{sample_id}: transcript खाली या गलत format में है.")
    if not any(0x0900 <= ord(char) <= 0x097F for char in value):
        raise RasaDatasetValidationError(f"{sample_id}: देवनागरी हिन्दी transcript नहीं है.")
    if any(("A" <= char <= "Z") or ("a" <= char <= "z") for char in value):
        raise RasaDatasetValidationError(f"{sample_id}: Hindi-only dataset में Latin/English अक्षर नहीं चलेंगे.")
    missing = missing_training_characters(value)
    if missing:
        raise RasaDatasetValidationError(f"{sample_id}: unsupported Hindi graphemes {missing!r}")
    try:
        spoken_form = normalize_hindi_training_text(value)
    except ValueError as exc:
        raise RasaDatasetValidationError(
            f"{sample_id}: transcript is not valid normalized Hindi training text: {exc}"
        ) from exc
    if spoken_form != value:
        raise RasaDatasetValidationError(
            f"{sample_id}: transcript must be normalized to spoken Hindi before training."
        )
    return value


def _audio_file(root: Path, value: Any, sample_id: str) -> Path:
    if not isinstance(value, str) or not value:
        raise RasaDatasetValidationError(f"{sample_id}: audio_path गायब है.")
    relative = PurePosixPath(value)
    if (
        relative.is_absolute() or "\\" in value or ":" in value or ".." in relative.parts
        or len(relative.parts) != 2 or relative.parts[0] != "wavs"
        or relative.suffix.lower() != ".wav"
    ):
        raise RasaDatasetValidationError(f"{sample_id}: safe wavs/*.wav path अपेक्षित है; unsafe path स्वीकार नहीं है.")
    path = root.joinpath(*relative.parts)
    if (root / "wavs").is_symlink() or path.is_symlink():
        raise RasaDatasetValidationError(f"{sample_id}: symlink audio path स्वीकार नहीं है.")
    try:
        resolved = path.resolve(strict=True)
    except (OSError, RuntimeError) as exc:
        raise RasaDatasetValidationError(f"{sample_id}: audio file नहीं मिली.") from exc
    if root not in resolved.parents or not resolved.is_file():
        raise RasaDatasetValidationError(f"{sample_id}: audio path dataset folder से बाहर है.")
    return resolved


def _wav_duration(path: Path, sample_id: str) -> float:
    try:
        with wave.open(str(path), "rb") as reader:
            rate, channels, width = reader.getframerate(), reader.getnchannels(), reader.getsampwidth()
            frames, compression = reader.getnframes(), reader.getcomptype()
            payload = reader.readframes(frames)
    except (wave.Error, EOFError, OSError) as exc:
        raise RasaDatasetValidationError(f"{sample_id}: WAV corrupt है: {exc}") from exc
    if compression != "NONE" or rate != SAMPLE_RATE_HZ or channels != 1 or width != 2:
        raise RasaDatasetValidationError(f"{sample_id}: 22,050 Hz mono PCM-16 WAV अपेक्षित है.")
    if frames <= 0 or len(payload) != frames * channels * width:
        raise RasaDatasetValidationError(f"{sample_id}: WAV payload अधूरा या खाली है.")
    duration = frames / rate
    if duration < 0.35:
        raise RasaDatasetValidationError(f"{sample_id}: WAV 350 ms से छोटा है.")
    return duration


def _metadata(path: Path, split: str) -> dict[str, tuple[str, str]]:
    if not path.is_file():
        raise RasaDatasetValidationError(f"metadata_{split}.csv नहीं मिली.")
    result: dict[str, tuple[str, str]] = {}
    try:
        with path.open("r", encoding="utf-8", newline="") as stream:
            for number, row in enumerate(csv.reader(stream, delimiter="|"), 1):
                if len(row) != 3:
                    raise RasaDatasetValidationError(f"{path.name}:{number}: तीन metadata columns चाहिए.")
                sample_id, text, normalized = row
                if not sample_id or sample_id in result:
                    raise RasaDatasetValidationError(f"{path.name}:{number}: duplicate/empty sample ID.")
                _hindi_text(text, sample_id)
                _hindi_text(normalized, sample_id)
                if text != normalized:
                    raise RasaDatasetValidationError(f"{path.name}:{number}: text normalization mismatch.")
                result[sample_id] = (text, normalized)
    except (OSError, UnicodeError, csv.Error) as exc:
        raise RasaDatasetValidationError(f"{path.name} पढ़ते समय गलती: {exc}") from exc
    if not result:
        raise RasaDatasetValidationError(f"{split} metadata खाली है.")
    return result


def _require_summary_count(value: Any, field: str, split: str) -> int:
    """Accept only non-negative JSON integers; bool is not a valid count."""
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise RasaDatasetValidationError(
            f"Import summary {field}.{split} must be a non-negative JSON integer."
        )
    return value


def validate_rasa_hindi_female_dataset(dataset_dir: str | Path) -> dict[str, Any]:
    """Verify provenance, split metadata, transcripts, audio properties and hashes."""
    root = Path(dataset_dir).expanduser().resolve()
    if not root.is_dir():
        raise RasaDatasetValidationError(f"Dataset folder नहीं मिला: {root}")
    summary = _json(root / "import_summary.json")
    if not isinstance(summary, dict):
        raise RasaDatasetValidationError("import_summary.json JSON object होना चाहिए.")
    expected = {
        "dataset": DATASET, "config": "Hindi", "revision": REVISION,
        "license": LICENSE, "language_filter": "Hindi",
        "speaker_gender_filter": "female", "style_filter": "neutral",
        "sample_rate": SAMPLE_RATE_HZ, "audio_format": "mono PCM-16 WAV",
    }
    for key, wanted in expected.items():
        if summary.get(key) != wanted:
            raise RasaDatasetValidationError(f"Import summary में {key} अपेक्षित {wanted!r} नहीं है.")
    if summary.get("complete_import") is not True:
        raise RasaDatasetValidationError("Dataset import partial/incomplete है; training रोक दी गई.")
    if summary.get("test_split_used_for_training") is not False:
        raise RasaDatasetValidationError("held-out test split training में उपयोग नहीं हो सकता.")

    metadata = {split: _metadata(root / f"metadata_{split}.csv", split) for split in SPLITS}
    manifest_path = root / "manifest.jsonl"
    if not manifest_path.is_file():
        raise RasaDatasetValidationError("manifest.jsonl नहीं मिली.")

    seen_ids: set[str] = set()
    seen_audio: set[Path] = set()
    seen_audio_hashes: set[str] = set()
    seen_sources: set[tuple[str, str]] = set()
    manifest_by_split = {split: set() for split in SPLITS}
    durations: list[float] = []

    try:
        stream = manifest_path.open("r", encoding="utf-8")
    except OSError as exc:
        raise RasaDatasetValidationError(f"manifest.jsonl नहीं खुली: {exc}") from exc

    with stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                raise RasaDatasetValidationError(f"manifest.jsonl:{line_number}: खाली line.")
            try:
                item = json.loads(line)
            except json.JSONDecodeError as exc:
                raise RasaDatasetValidationError(f"manifest.jsonl:{line_number}: invalid JSON.") from exc
            if not isinstance(item, dict):
                raise RasaDatasetValidationError(f"manifest.jsonl:{line_number}: object अपेक्षित है.")

            sample_id = item.get("id")
            if not isinstance(sample_id, str) or not sample_id.strip() or sample_id in seen_ids:
                raise RasaDatasetValidationError(f"manifest.jsonl:{line_number}: duplicate/empty ID.")
            seen_ids.add(sample_id)

            split, source_split = item.get("split"), item.get("source_split")
            if split not in SPLITS or source_split != ("test" if split == "test" else "train"):
                raise RasaDatasetValidationError(f"{sample_id}: invalid split/source_split mapping.")
            required = {
                "dataset": DATASET, "revision": REVISION, "license": LICENSE,
                "language": "Hindi", "speaker_gender": "female",
                "style": "neutral", "sample_rate": SAMPLE_RATE_HZ,
            }
            if any(item.get(key) != value for key, value in required.items()):
                raise RasaDatasetValidationError(f"{sample_id}: provenance/filter metadata mismatch.")

            source = item.get("source_filename")
            if not isinstance(source, str) or not source:
                raise RasaDatasetValidationError(f"{sample_id}: source_filename गायब है.")
            source_key = (source_split, source)
            if source_key in seen_sources:
                raise RasaDatasetValidationError(f"{sample_id}: source audio duplicate है.")
            seen_sources.add(source_key)

            text = _hindi_text(item.get("text"), sample_id)
            if metadata[split].get(sample_id) != (text, text):
                raise RasaDatasetValidationError(f"{sample_id}: manifest और metadata_{split}.csv mismatch.")
            digest = item.get("audio_sha256")
            if not isinstance(digest, str) or _SHA256.fullmatch(digest) is None:
                raise RasaDatasetValidationError(f"{sample_id}: invalid audio SHA-256.")
            audio = _audio_file(root, item.get("audio_path"), sample_id)
            if audio in seen_audio:
                raise RasaDatasetValidationError(f"{sample_id}: audio path duplicate है.")
            seen_audio.add(audio)
            actual_digest = _digest(audio)
            if actual_digest != digest:
                raise RasaDatasetValidationError(f"{sample_id}: WAV SHA-256 manifest से match नहीं करता.")
            if actual_digest in seen_audio_hashes:
                raise RasaDatasetValidationError(
                    f"{sample_id}: byte-identical audio content is duplicated across dataset rows/splits."
                )
            seen_audio_hashes.add(actual_digest)
            durations.append(_wav_duration(audio, sample_id))
            manifest_by_split[split].add(sample_id)

    for split in SPLITS:
        if not manifest_by_split[split]:
            raise RasaDatasetValidationError(f"{split} split में verified audio नहीं है.")
        if set(metadata[split]) != manifest_by_split[split]:
            raise RasaDatasetValidationError(f"metadata_{split}.csv और manifest sample IDs अलग हैं.")
    for field in ("counts", "metadata_rows"):
        recorded = summary.get(field)
        if not isinstance(recorded, dict):
            raise RasaDatasetValidationError(f"Import summary में {field} object नहीं है.")
        for split in SPLITS:
            count = _require_summary_count(recorded.get(split), field, split)
            if count != len(manifest_by_split[split]):
                raise RasaDatasetValidationError(
                    f"Summary {field}.{split}={count}; manifest={len(manifest_by_split[split])}."
                )

    return {
        "dataset": DATASET, "revision": REVISION, "license": LICENSE,
        "counts": {split: len(manifest_by_split[split]) for split in SPLITS},
        "total_samples": len(seen_ids),
        "total_audio_hours": round(sum(durations) / 3600.0, 3),
        "sha256_verified": True, "metadata_verified": True,
        "hindi_only_verified": True, "held_out_test_preserved": True,
    }
