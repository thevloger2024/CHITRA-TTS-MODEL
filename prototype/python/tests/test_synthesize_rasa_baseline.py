from __future__ import annotations

import json
import tempfile
import unittest
import wave
from pathlib import Path

from scripts.synthesize_rasa_baseline import (
    BaselineRunError,
    synthesize_rasa_baseline,
    validate_rasa_baseline_run,
)


class FakeSynthesizer:
    def __init__(self, **kwargs):
        self.kwargs = kwargs
        self.output_sample_rate = 22_050
        self.text = None

    def tts(self, *, text, split_sentences):
        self.text = text
        return [0.05, -0.05, 0.1, -0.1]


class RasaBaselineSynthesisTests(unittest.TestCase):
    def _make_run(self, root: Path):
        (root / "config.json").write_text(
            json.dumps({"model": "vits", "use_phonemes": False, "audio": {"sample_rate": 22050}}),
            encoding="utf-8",
        )
        (root / "checkpoint_100.pth").write_bytes(b"fake")
        (root / "chitra_training_state.json").write_text(
            json.dumps({
                "schema_version": 1,
                "dataset": "ai4bharat/Rasa",
                "dataset_revision": "632f55c7ac590219d41cd7adffce5b440e4604f5",
                "dataset_license": "CC-BY-4.0",
                "voice_identity": "Rasa Hindi female-neutral baseline; not ASSET-007",
            }),
            encoding="utf-8",
        )
        (root / "training_result.json").write_text(
            json.dumps({
                "training": "from_random_initialization",
                "dataset": "ai4bharat/Rasa",
                "dataset_revision": "632f55c7ac590219d41cd7adffce5b440e4604f5",
                "dataset_license": "CC-BY-4.0",
                "voice_identity_note": "Rasa source voice, not ASSET-007",
            }),
            encoding="utf-8",
        )

    def test_local_synthesis_creates_valid_wav_and_marks_baseline_separate(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / "run"
            root.mkdir()
            self._make_run(root)
            output = Path(folder) / "baseline.wav"
            result = synthesize_rasa_baseline(
                root, "नमस्ते", output, synthesizer_factory=FakeSynthesizer
            )
            self.assertEqual(result["voice_identity"], "Rasa baseline (not ASSET-007)")
            self.assertFalse(result["production_voice_provider"])
            self.assertTrue(output.is_file())
            with wave.open(str(output), "rb") as reader:
                self.assertEqual(reader.getnchannels(), 1)
                self.assertEqual(reader.getsampwidth(), 2)
                self.assertEqual(reader.getframerate(), 22_050)
                self.assertEqual(reader.getnframes(), 4)

    def test_refuses_non_rasa_or_aset007_claimed_run(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self._make_run(root)
            result = json.loads((root / "training_result.json").read_text(encoding="utf-8"))
            result["voice_identity_note"] = "ASSET-007"
            (root / "training_result.json").write_text(json.dumps(result), encoding="utf-8")
            with self.assertRaisesRegex(BaselineRunError, "non-ASSET-007"):
                validate_rasa_baseline_run(root)

    def test_refuses_unsafe_checkpoint_path(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self._make_run(root)
            with self.assertRaisesRegex(BaselineRunError, "safe relative path"):
                validate_rasa_baseline_run(root, "../outside.pth")

    def test_refuses_overwriting_existing_wav(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / "run"
            root.mkdir()
            self._make_run(root)
            output = Path(folder) / "baseline.wav"
            output.write_bytes(b"keep")
            with self.assertRaises(FileExistsError):
                synthesize_rasa_baseline(root, "नमस्ते", output, synthesizer_factory=FakeSynthesizer)
            self.assertEqual(output.read_bytes(), b"keep")

    def test_rejects_non_hindi_input(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self._make_run(root)
            with self.assertRaises(ValueError):
                synthesize_rasa_baseline(root, "Hello", root / "out.wav", synthesizer_factory=FakeSynthesizer)


    def test_synthesizer_diagnostics_do_not_print_private_text(self):
        import contextlib
        import io
        import sys

        class PrintingSynthesizer(FakeSynthesizer):
            def tts(self, *, text, split_sentences):
                print(text)
                print("model diagnostic", file=sys.stderr)
                return [0.05, -0.05, 0.1, -0.1]

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / "run"
            root.mkdir()
            self._make_run(root)
            output = Path(folder) / "baseline.wav"
            stdout, stderr = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                result = synthesize_rasa_baseline(
                    root, "निजी मूल्यांकन वाक्य", output,
                    synthesizer_factory=PrintingSynthesizer,
                )
            self.assertTrue(output.is_file())
            self.assertEqual(result["voice_identity"], "Rasa baseline (not ASSET-007)")
            self.assertNotIn("निजी मूल्यांकन वाक्य", stdout.getvalue())
            self.assertNotIn("निजी मूल्यांकन वाक्य", stderr.getvalue())
            self.assertNotIn("model diagnostic", stderr.getvalue())

if __name__ == "__main__":
    unittest.main()
