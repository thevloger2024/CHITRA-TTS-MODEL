import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from reference_audio import ReferenceAudioError, prepare_reference_clip, probe_duration


class ReferenceAudioTests(unittest.TestCase):
    def test_duration_probe_reads_ffprobe_json(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "voice.ogg"
            source.write_bytes(b"source")
            with patch("reference_audio._run", return_value=json.dumps({"format": {"duration": "36.62"}})):
                self.assertAlmostEqual(probe_duration(source), 36.62)

    def test_clip_length_over_model_prompt_limit_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "voice.ogg"
            source.write_bytes(b"source")
            with patch("reference_audio._run") as run:
                with self.assertRaises(ReferenceAudioError):
                    prepare_reference_clip(source, Path(directory) / "clip.wav", clip_seconds=15)
                run.assert_not_called()

    def test_clip_before_zero_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "voice.ogg"
            source.write_bytes(b"source")
            with patch("reference_audio._run") as run:
                with self.assertRaises(ReferenceAudioError):
                    prepare_reference_clip(source, Path(directory) / "clip.wav", start_seconds=-0.1)
                run.assert_not_called()

    def test_source_duration_boundary_is_checked(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "voice.ogg"
            source.write_bytes(b"source")
            with patch("reference_audio._run", return_value=json.dumps({"format": {"duration": "10"}})):
                with self.assertRaises(ReferenceAudioError):
                    prepare_reference_clip(source, Path(directory) / "clip.wav", start_seconds=2, clip_seconds=10)

    def test_existing_output_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "voice.ogg"
            output = Path(directory) / "clip.wav"
            source.write_bytes(b"source")
            output.write_bytes(b"existing")
            with patch("reference_audio._run", return_value=json.dumps({"format": {"duration": "30"}})):
                with self.assertRaises(ReferenceAudioError):
                    prepare_reference_clip(source, output)
            self.assertEqual(output.read_bytes(), b"existing")

    def test_same_source_and_output_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "voice.ogg"
            source.write_bytes(b"source")
            with patch("reference_audio._run") as run:
                with self.assertRaises(ReferenceAudioError):
                    prepare_reference_clip(source, source)
                run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
