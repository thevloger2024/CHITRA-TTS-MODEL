import tempfile
import unittest
from pathlib import Path

from chitra_tts.local_io import read_reference_transcript, write_file_exclusively, write_wav_atomically


def fake_wav() -> bytes:
    return b"RIFF" + (36).to_bytes(4, "little") + b"WAVE" + b"fmt " + b"\x00" * 32


class LocalIOHelperTests(unittest.TestCase):
    def test_inline_reference_transcript_is_trimmed(self):
        self.assertEqual(read_reference_transcript("  नमस्ते दुनिया।  "), "नमस्ते दुनिया।")

    def test_reference_transcript_file_reads_utf8(self):
        with tempfile.TemporaryDirectory() as directory:
            transcript = Path(directory) / "reference.txt"
            transcript.write_text("मैं जार्विस हूँ।\n", encoding="utf-8")
            self.assertEqual(read_reference_transcript(transcript_file=transcript), "मैं जार्विस हूँ।")

    def test_missing_transcript_uses_interactive_prompt(self):
        self.assertEqual(read_reference_transcript(input_fn=lambda _prompt: "मेरे शब्द।"), "मेरे शब्द।")

    def test_empty_transcript_is_rejected(self):
        with self.assertRaises(ValueError):
            read_reference_transcript("   ")

    def test_transcript_source_conflict_is_rejected(self):
        with self.assertRaises(ValueError):
            read_reference_transcript("text", "unused.txt")

    def test_wav_is_written_atomically(self):
        with tempfile.TemporaryDirectory() as directory:
            output = write_wav_atomically(Path(directory) / "nested" / "test.wav", fake_wav())
            self.assertTrue(output.is_file())
            self.assertEqual(output.read_bytes(), fake_wav())

    def test_non_wav_payload_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                write_wav_atomically(Path(directory) / "bad.wav", b"not-a-wav-file" * 6)

    def test_wav_size_limit_is_enforced(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                write_wav_atomically(Path(directory) / "large.wav", fake_wav(), max_audio_bytes=45)

    def test_output_must_use_wav_extension(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                write_wav_atomically(Path(directory) / "output.mp3", fake_wav())

    def test_exclusive_writer_preserves_existing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "existing.wav"
            output.write_bytes(b"original-private-audio")
            called = False

            def writer(stream):
                nonlocal called
                called = True
                stream.write(b"replacement")

            with self.assertRaises(FileExistsError):
                write_file_exclusively(output, writer)
            self.assertFalse(called)
            self.assertEqual(output.read_bytes(), b"original-private-audio")

    def test_exclusive_writer_removes_its_own_partial_file_on_error(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "new.wav"

            def failing_writer(stream):
                stream.write(b"partial")
                raise RuntimeError("simulated write failure")

            with self.assertRaisesRegex(RuntimeError, "simulated"):
                write_file_exclusively(output, failing_writer)
            self.assertFalse(output.exists())

    def test_exclusive_writer_creates_new_file(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "new.wav"
            result = write_file_exclusively(output, lambda stream: stream.write(b"new-audio"))
            self.assertEqual(result, output)
            self.assertEqual(output.read_bytes(), b"new-audio")


if __name__ == "__main__":
    unittest.main()
