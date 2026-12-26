import math
import tempfile
import unittest
import wave
from pathlib import Path

from chitra_tts.audio_diagnostics import AudioDiagnosticsError, analyze_wav


def write_wav(path: Path, samples: list[int], *, rate: int = 24_000, channels: int = 1) -> None:
    interleaved = samples * channels
    with wave.open(str(path), "wb") as writer:
        writer.setnchannels(channels)
        writer.setsampwidth(2)
        writer.setframerate(rate)
        import array
        payload = array.array("h", interleaved)
        writer.writeframes(payload.tobytes())


class AudioDiagnosticsTests(unittest.TestCase):
    def test_reports_valid_pcm16_mono_24khz_wav(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "voice.wav"
            # A deterministic, non-clipped test signal; no real voice data.
            write_wav(path, [0, 1000, -1000, 2000, -2000] * 2400)
            report = analyze_wav(path)
            self.assertEqual(report.sample_rate_hz, 24_000)
            self.assertEqual(report.channels, 1)
            self.assertEqual(report.sample_width_bytes, 2)
            self.assertEqual(report.frame_count, 12_000)
            self.assertAlmostEqual(report.duration_seconds, 0.5)
            self.assertGreater(report.peak_dbfs, -30)
            self.assertEqual(report.clipping_fraction, 0.0)

    def test_rejects_empty_audio(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "empty.wav"
            write_wav(path, [])
            with self.assertRaises(AudioDiagnosticsError):
                analyze_wav(path)

    def test_rejects_wrong_sample_rate(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "wrong-rate.wav"
            write_wav(path, [100, -100] * 100, rate=16_000)
            with self.assertRaisesRegex(AudioDiagnosticsError, "Expected 24000 Hz"):
                analyze_wav(path)

    def test_rejects_stereo_audio(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "stereo.wav"
            write_wav(path, [100, -100] * 100, channels=2)
            with self.assertRaisesRegex(AudioDiagnosticsError, "Expected 1 channel"):
                analyze_wav(path)

    def test_detects_clipping_and_silence_without_claiming_quality(self):
        with tempfile.TemporaryDirectory() as directory:
            clipped = Path(directory) / "clipped.wav"
            write_wav(clipped, [32767, -32768, 0, 0] * 3000)
            report = analyze_wav(clipped)
            self.assertGreater(report.clipping_fraction, 0.001)
            self.assertTrue(any("clipping" in warning.lower() for warning in report.warnings))
            payload = report.to_dict()
            self.assertIsInstance(payload["warnings"], list)
            self.assertNotIn("speaker_similarity", payload)
            self.assertNotIn("naturalness_score", payload)

    def test_silent_wav_uses_json_null_for_negative_infinity(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "silence.wav"
            write_wav(path, [0] * 12_000)
            report = analyze_wav(path)
            self.assertTrue(math.isinf(report.rms_dbfs))
            self.assertEqual(report.rms_dbfs, float("-inf"))
            self.assertIsNone(report.to_dict()["rms_dbfs"])
            self.assertIn("More than half", " ".join(report.warnings))


if __name__ == "__main__":
    unittest.main()
