import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from reference_audio import (
    ReferenceAudioError,
    prepare_reference_clip,
    probe_duration,
    reference_selection_signature,
)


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

    def test_reference_signature_changes_when_crop_changes(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "voice.ogg"
            source.write_bytes(b"private source")
            first = reference_selection_signature(source, start_seconds=0, clip_seconds=10)
            second = reference_selection_signature(source, start_seconds=2, clip_seconds=10)
            third = reference_selection_signature(source, start_seconds=0, clip_seconds=9)
            self.assertNotEqual(first, second)
            self.assertNotEqual(first, third)

    def test_reference_signature_changes_when_source_file_changes(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "voice.ogg"
            source.write_bytes(b"first private source")
            first = reference_selection_signature(source, start_seconds=0, clip_seconds=10)
            source.write_bytes(b"second private source with new content")
            second = reference_selection_signature(source, start_seconds=0, clip_seconds=10)
            self.assertNotEqual(first, second)

    def test_reference_signature_detects_same_size_content_change(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "voice.ogg"
            source.write_bytes(b"first-content")
            before_stat = source.stat()
            first = reference_selection_signature(source, start_seconds=0, clip_seconds=10)
            source.write_bytes(b"other-content")
            import os
            os.utime(source, ns=(before_stat.st_atime_ns, before_stat.st_mtime_ns))
            second = reference_selection_signature(source, start_seconds=0, clip_seconds=10)
            self.assertEqual(first[1], second[1])
            self.assertEqual(first[2], second[2])
            self.assertNotEqual(first[3], second[3])

    def test_reference_signature_rejects_missing_or_non_finite_selection(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "missing.ogg"
            with self.assertRaises(ReferenceAudioError):
                reference_selection_signature(source, start_seconds=0, clip_seconds=10)
            source.write_bytes(b"private source")
            with self.assertRaises(ReferenceAudioError):
                reference_selection_signature(source, start_seconds=float("nan"), clip_seconds=10)

    def test_failed_ffmpeg_run_removes_partial_reference_wav(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "voice.ogg"
            output = Path(directory) / "clip.wav"
            source.write_bytes(b"source")

            def fake_run(command):
                if command[0] == "ffprobe":
                    return json.dumps({"format": {"duration": "30"}})
                Path(command[-1]).write_bytes(b"partial wav")
                raise ReferenceAudioError("synthetic ffmpeg failure")

            with patch("reference_audio._run", side_effect=fake_run):
                with self.assertRaisesRegex(ReferenceAudioError, "synthetic ffmpeg failure"):
                    prepare_reference_clip(source, output)
            self.assertFalse(output.exists())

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
