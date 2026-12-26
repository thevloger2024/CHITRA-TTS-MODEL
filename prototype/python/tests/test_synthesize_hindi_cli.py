from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from create_local_vits_model_pack import safe_file
from synthesize_hindi import read_input_text, save_wav_exclusive


class HindiSynthesisCliTests(unittest.TestCase):
    def test_reads_utf8_text_file(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "input.txt"
            source.write_text("नमस्ते।\nआज हिन्दी बोलिए।", encoding="utf-8")
            self.assertEqual(read_input_text(None, source), "नमस्ते।\nआज हिन्दी बोलिए।")

    def test_requires_exactly_one_input_source(self):
        with self.assertRaises(ValueError):
            read_input_text(None, None)
        with self.assertRaises(ValueError):
            read_input_text("नमस्ते", Path("input.txt"))

    def test_writes_wav_without_overwriting(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "speech.wav"
            self.assertEqual(save_wav_exclusive(b"RIFF-test", output), output.resolve())
            self.assertEqual(output.read_bytes(), b"RIFF-test")
            with self.assertRaisesRegex(ValueError, "already exists"):
                save_wav_exclusive(b"new", output)
            self.assertEqual(output.read_bytes(), b"RIFF-test")

    def test_model_pack_rejects_windows_path_separator(self):
        with tempfile.TemporaryDirectory() as folder:
            unsafe_path = "subfolder" + chr(92) + "checkpoint.pth"
            with self.assertRaises(SystemExit):
                safe_file(Path(folder), unsafe_path)

    def test_model_pack_rejects_parent_traversal(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(SystemExit):
                safe_file(Path(folder), "../outside.pth")

    def test_rejects_non_wav_output(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaisesRegex(ValueError, "end in .wav"):
                save_wav_exclusive(b"audio", Path(folder) / "speech.mp3")


if __name__ == "__main__":
    unittest.main()
