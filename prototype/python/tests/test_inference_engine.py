"""Inference orchestration tests use explicit test doubles, never a real model."""
from __future__ import annotations

import io
import unittest
import wave
from array import array

from chitra_tts.contracts import (
    VoiceAudio, VoiceStatus, VoiceUnavailableError,
)
from chitra_tts.inference import (
    InferenceEngine, InferenceMode, InferenceRequest, LocalRuntimeInfo,
    VoiceAudioChunk,
)


def make_wav(sample_rate: int = 24_000, frames: int = 12_000) -> bytes:
    buf = io.BytesIO()
    samples = array("h", [700, -700] * (frames // 2))
    with wave.open(buf, "wb") as writer:
        writer.setnchannels(1)
        writer.setsampwidth(2)
        writer.setframerate(sample_rate)
        writer.writeframes(samples.tobytes())
    return buf.getvalue()


RUNTIME = LocalRuntimeInfo(
    model_id="test-double-only",
    model_revision="test-revision",
    runtime_name="python-test-double",
    device="cpu-test-double",
    model_loaded=True,
    artifacts_verified=True,
    network_required=False,
    artifact_manifest_sha256="0" * 64,
)


class FakeBackend:
    """Test-only provider. Does not synthesize speech or execute a model."""
    def __init__(self, *, runtime=RUNTIME, stream_enabled=True, chunks=None, audio=None):
        self._runtime = runtime
        self.stream_enabled = stream_enabled
        self.chunks = chunks if chunks is not None else [
            VoiceAudioChunk(0, b"\x01\x00" * 120),
            VoiceAudioChunk(1, b"\x02\x00" * 120),
        ]
        self.audio = audio if audio is not None else make_wav()
        self.synthesis_calls = 0
        self.stream_calls = 0
        self.stop_calls = 0
        self.close_calls = 0
        self.load_calls = 0
        self.unload_calls = 0

    def status(self):
        return VoiceStatus(True, "ASSET-007", True, True, "test double only")

    def runtime_info(self):
        return self._runtime

    def synthesize(self, request):
        self.synthesis_calls += 1
        return VoiceAudio(self.audio, "audio/wav", 24_000, 1)

    def stream(self, request):
        if not self.stream_enabled:
            raise AssertionError("stream called on non-streaming test backend")
        self.stream_calls += 1
        yield from self.chunks

    def load(self):
        self.load_calls += 1
        return self._runtime

    def unload(self):
        self.unload_calls += 1

    def stop(self):
        self.stop_calls += 1

    def close(self):
        self.close_calls += 1


class CompleteOnlyBackend(FakeBackend):
    stream = None


class InferenceEngineTests(unittest.TestCase):
    def test_missing_backend_fails_closed(self):
        engine = InferenceEngine()
        self.assertFalse(engine.status().ready)
        with self.assertRaises(VoiceUnavailableError):
            engine.generate(InferenceRequest("नमस्ते"))

    def test_missing_runtime_attestation_blocks_generation(self):
        backend = FakeBackend()
        backend.runtime_info = None
        engine = InferenceEngine(backend)
        self.assertFalse(engine.status().ready)
        with self.assertRaises(VoiceUnavailableError):
            engine.generate(InferenceRequest("नमस्ते"))
        self.assertEqual(backend.synthesis_calls, 0)

    def test_network_or_unverified_runtime_is_rejected(self):
        for changes in (
            {"network_required": True},
            {"artifacts_verified": False},
            {"model_loaded": False},
            {"artifact_manifest_sha256": "not-a-sha256"},
        ):
            values = {
                "model_id": "test-double-only", "model_revision": "rev",
                "runtime_name": "test-runtime", "device": "cpu",
                "model_loaded": True, "artifacts_verified": True,
                "network_required": False, "artifact_manifest_sha256": "0" * 64,
            }
            values.update(changes)
            engine = InferenceEngine(FakeBackend(runtime=LocalRuntimeInfo(**values)))
            self.assertFalse(engine.status().ready)
            with self.assertRaises(VoiceUnavailableError):
                engine.generate(InferenceRequest("नमस्ते"))

    def test_complete_generation_checks_wav_and_reports_metrics(self):
        engine = InferenceEngine(FakeBackend())
        result = engine.generate(InferenceRequest("नमस्ते", "hi-IN", request_id="req-1"))
        self.assertEqual(result.request_id, "req-1")
        self.assertEqual(result.audio.data[:4], b"RIFF")
        self.assertAlmostEqual(result.metrics.audio_duration_ms, 500.0)
        self.assertGreaterEqual(result.metrics.synthesis_ms, 0.0)
        self.assertGreaterEqual(result.metrics.real_time_factor, 0.0)

    def test_corrupt_wav_is_rejected(self):
        engine = InferenceEngine(FakeBackend(audio=b"not-a-wav"))
        with self.assertRaises(VoiceUnavailableError):
            engine.generate(InferenceRequest("नमस्ते"))

    def test_truncated_wav_payload_is_rejected(self):
        truncated = make_wav()[:-20]
        engine = InferenceEngine(FakeBackend(audio=truncated))
        with self.assertRaisesRegex(VoiceUnavailableError, "truncated"):
            engine.generate(InferenceRequest("नमस्ते"))

    def test_header_metadata_mismatch_is_rejected(self):
        engine = InferenceEngine(FakeBackend(audio=make_wav(sample_rate=16_000)))
        with self.assertRaisesRegex(VoiceUnavailableError, "metadata"):
            engine.generate(InferenceRequest("नमस्ते"))

    def test_low_latency_stream_yields_ordered_chunks_and_first_audio_time(self):
        backend = FakeBackend()
        engine = InferenceEngine(backend)
        request = InferenceRequest(
            "नमस्ते", "hi-IN", mode=InferenceMode.LOW_LATENCY_STREAM,
            request_id="stream-1",
        )
        chunks = list(engine.stream(request))
        self.assertEqual([c.sequence_index for c in chunks], [0, 1])
        self.assertTrue(all(c.request_id == "stream-1" for c in chunks))
        self.assertTrue(all(c.pcm_s16le for c in chunks))
        self.assertGreaterEqual(chunks[0].elapsed_ms, 0.0)
        self.assertEqual(backend.stream_calls, 1)
        self.assertEqual(backend.synthesis_calls, 0)

    def test_stream_does_not_fallback_to_complete_generation(self):
        backend = CompleteOnlyBackend(stream_enabled=False)
        engine = InferenceEngine(backend)
        request = InferenceRequest("नमस्ते", mode=InferenceMode.LOW_LATENCY_STREAM)
        with self.assertRaisesRegex(VoiceUnavailableError, "no fallback"):
            list(engine.stream(request))
        self.assertEqual(backend.synthesis_calls, 0)

    def test_out_of_order_chunk_is_rejected_and_stopped(self):
        backend = FakeBackend(chunks=[VoiceAudioChunk(1, b"\x01\x00" * 20)])
        engine = InferenceEngine(backend)
        request = InferenceRequest("नमस्ते", mode=InferenceMode.LOW_LATENCY_STREAM)
        with self.assertRaisesRegex(VoiceUnavailableError, "Out-of-order"):
            list(engine.stream(request))
        self.assertEqual(backend.stop_calls, 1)

    def test_partial_pcm_frame_is_rejected(self):
        backend = FakeBackend(chunks=[VoiceAudioChunk(0, b"\x01")])
        engine = InferenceEngine(backend)
        request = InferenceRequest("नमस्ते", mode=InferenceMode.LOW_LATENCY_STREAM)
        with self.assertRaisesRegex(VoiceUnavailableError, "partial audio frame"):
            list(engine.stream(request))
        self.assertEqual(backend.stop_calls, 1)

    def test_load_and_unload_are_delegated(self):
        backend = FakeBackend()
        engine = InferenceEngine(backend)
        self.assertTrue(engine.load().verified_local)
        engine.unload()
        self.assertEqual(backend.load_calls, 1)
        self.assertEqual(backend.unload_calls, 1)

    def test_stream_requires_explicit_mode(self):
        engine = InferenceEngine(FakeBackend())
        with self.assertRaisesRegex(ValueError, "requires mode"):
            list(engine.stream(InferenceRequest("नमस्ते")))


    def test_stream_validates_text_locale_and_numeric_controls(self):
        backend = FakeBackend()
        engine = InferenceEngine(backend)
        invalid = (
            InferenceRequest("   ", mode=InferenceMode.LOW_LATENCY_STREAM),
            InferenceRequest("hello", language="xx", mode=InferenceMode.LOW_LATENCY_STREAM),
            InferenceRequest("hello", rate=2.0, mode=InferenceMode.LOW_LATENCY_STREAM),
            InferenceRequest("hello", pitch=float("nan"), mode=InferenceMode.LOW_LATENCY_STREAM),
            InferenceRequest("hello", output_format="mp3", mode=InferenceMode.LOW_LATENCY_STREAM),
        )
        for request in invalid:
            with self.subTest(request=request):
                with self.assertRaises(ValueError):
                    list(engine.stream(request))
        self.assertEqual(backend.stream_calls, 0)

    def test_empty_stream_is_not_reported_as_success(self):
        backend = FakeBackend(chunks=[])
        engine = InferenceEngine(backend)
        request = InferenceRequest("नमस्ते", mode=InferenceMode.LOW_LATENCY_STREAM)
        with self.assertRaisesRegex(VoiceUnavailableError, "without producing audio"):
            list(engine.stream(request))


if __name__ == "__main__":
    unittest.main()
