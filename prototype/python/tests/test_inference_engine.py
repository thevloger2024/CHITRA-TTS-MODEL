"""Inference orchestration tests use explicit test doubles, never a real model."""
from __future__ import annotations

import asyncio
import gc
import hashlib
import io
import json
import tempfile
import unittest
import wave
import weakref
from array import array
from dataclasses import replace
from pathlib import Path

from chitra_tts import PreparedHindiRequest, ProsodySettings
from chitra_tts.contracts import VoiceAudio, VoiceStatus, VoiceUnavailableError
from chitra_tts.inference import (
    InferenceEngine, InferenceMode, InferenceRequest, LocalRuntimeInfo,
    VoiceAudioChunk,
)


def make_wav(sample_rate: int = 24_000, frames: int = 12_000) -> bytes:
    buffer = io.BytesIO()
    samples = array("h", [700, -700] * (frames // 2))
    with wave.open(buffer, "wb") as writer:
        writer.setnchannels(1)
        writer.setsampwidth(2)
        writer.setframerate(sample_rate)
        writer.writeframes(samples.tobytes())
    return buffer.getvalue()


class FakeBackend:
    """Test-only provider; it does not synthesize speech or execute a model."""

    def __init__(self, *, stream_enabled=True, chunks=None, audio=None, network_required=False):
        self._temporary = tempfile.TemporaryDirectory()
        # Tie explicit temporary-directory cleanup to the fake backend lifetime.
        # TemporaryDirectory's own finalizer warns when cleanup is only implicit.
        # Ensure TemporaryDirectory.cleanup() runs before its own finalizer can
        # emit ResourceWarning when a test backend is garbage-collected.
        self._temporary_cleanup = weakref.finalize(self, self._temporary.cleanup)
        root = Path(self._temporary.name)
        weights = b"deterministic test-only model bytes"
        config = b'{"language":"hi-IN","test_only":true}'
        (root / "weights.bin").write_bytes(weights)
        (root / "config.json").write_bytes(config)
        manifest = {
            "schema_version": 1,
            "model_id": "test-double-only",
            "revision": "test-revision-1",
            "artifacts": [
                {"path": "config.json", "size_bytes": len(config),
                 "sha256": hashlib.sha256(config).hexdigest()},
                {"path": "weights.bin", "size_bytes": len(weights),
                 "sha256": hashlib.sha256(weights).hexdigest()},
            ],
        }
        raw_manifest = json.dumps(manifest, sort_keys=True).encode("utf-8")
        (root / "model-manifest.json").write_bytes(raw_manifest)
        self.runtime = LocalRuntimeInfo(
            model_id="test-double-only",
            model_revision="test-revision-1",
            runtime_name="python-test-double",
            device="cpu-test-double",
            model_loaded=False,
            artifacts_verified=False,
            network_required=network_required,
            artifact_manifest_sha256=hashlib.sha256(raw_manifest).hexdigest(),
            artifact_root=str(root),
            artifact_manifest_path="model-manifest.json",
        )
        self.stream_enabled = stream_enabled
        self.chunks = chunks if chunks is not None else [
            VoiceAudioChunk(0, b"\x01\x00" * 120),
            VoiceAudioChunk(1, b"\x02\x00" * 120),
        ]
        self.audio = audio if audio is not None else make_wav()
        self.synthesis_calls = 0
        self.stream_calls = 0
        self.async_stream_calls = 0
        self.stop_calls = 0
        self.close_calls = 0
        self.load_calls = 0
        self.unload_calls = 0
        self.last_synthesis_request = None
        self.last_stream_request = None
        self.last_async_stream_request = None

    def status(self):
        return VoiceStatus(True, "ASSET-007", True, True, "test double only")

    def runtime_info(self):
        return self.runtime

    def load(self):
        self.load_calls += 1
        self.runtime = replace(self.runtime, model_loaded=True)
        return self.runtime

    def unload(self):
        self.unload_calls += 1
        self.runtime = replace(self.runtime, model_loaded=False)

    def synthesize(self, request):
        self.synthesis_calls += 1
        self.last_synthesis_request = request
        return VoiceAudio(self.audio, "audio/wav", 24_000, 1)

    def stream(self, request):
        if not self.stream_enabled:
            raise AssertionError("stream called on a non-streaming test backend")
        self.stream_calls += 1
        self.last_stream_request = request
        yield from self.chunks

    def stop(self):
        self.stop_calls += 1

    def close(self):
        self.close_calls += 1
        self._temporary_cleanup()


class AsyncFakeBackend(FakeBackend):
    async def astream(self, request):
        self.async_stream_calls += 1
        self.last_async_stream_request = request
        for chunk in self.chunks:
            await asyncio.sleep(0)
            yield chunk


class NoStreamingBackend(FakeBackend):
    stream = None


def ready_engine(backend=None):
    instance = backend or FakeBackend()
    engine = InferenceEngine(instance)
    engine.load()
    return engine, instance


class InferenceEngineTests(unittest.TestCase):
    def test_missing_backend_fails_closed(self):
        engine = InferenceEngine()
        self.assertFalse(engine.status().ready)
        with self.assertRaises(VoiceUnavailableError):
            engine.generate(InferenceRequest("नमस्ते।"))

    def test_engine_requires_explicit_load_before_generation(self):
        backend = FakeBackend()
        engine = InferenceEngine(backend)
        self.assertFalse(engine.status().ready)
        with self.assertRaises(VoiceUnavailableError):
            engine.generate(InferenceRequest("नमस्ते।"))
        self.assertEqual(backend.synthesis_calls, 0)

    def test_local_manifest_is_verified_before_model_load(self):
        backend = FakeBackend()
        engine = InferenceEngine(backend)
        runtime = engine.load()
        self.assertTrue(runtime.verified_local)
        self.assertTrue(engine.status().ready)
        self.assertEqual(backend.load_calls, 1)

    def test_backend_network_requirement_blocks_model_load(self):
        backend = FakeBackend(network_required=True)
        engine = InferenceEngine(backend)
        with self.assertRaisesRegex(VoiceUnavailableError, "network requirement"):
            engine.load()
        self.assertEqual(backend.load_calls, 0)
        self.assertFalse(engine.status().ready)

    def test_runtime_manifest_sha_mismatch_blocks_model_load(self):
        backend = FakeBackend()
        backend.runtime = replace(backend.runtime, artifact_manifest_sha256="0" * 64)
        engine = InferenceEngine(backend)
        with self.assertRaisesRegex(VoiceUnavailableError, "SHA-256 does not match"):
            engine.load()
        self.assertEqual(backend.load_calls, 0)

    def test_model_id_must_match_manifest(self):
        backend = FakeBackend()
        backend.runtime = replace(backend.runtime, model_id="wrong/model")
        engine = InferenceEngine(backend)
        with self.assertRaisesRegex(VoiceUnavailableError, "model ID/revision"):
            engine.load()
        self.assertEqual(backend.load_calls, 0)

    def test_modified_local_weight_is_rejected_before_model_load(self):
        backend = FakeBackend()
        (Path(backend.runtime.artifact_root) / "weights.bin").write_bytes(b"modified")
        engine = InferenceEngine(backend)
        with self.assertRaisesRegex(VoiceUnavailableError, "artifacts failed verification"):
            engine.load()
        self.assertEqual(backend.load_calls, 0)

    def test_complete_generation_normalizes_hindi_and_reports_metrics(self):
        engine, backend = ready_engine()
        result = engine.generate(InferenceRequest("मेरे पास २५ किताबें हैं।", request_id="req-1"))
        self.assertEqual(result.request_id, "req-1")
        self.assertEqual(result.prepared_text.language, "hi-IN")
        self.assertIn("पच्चीस", result.prepared_text.normalized_text)
        self.assertNotEqual(result.prepared_text.source_sha256, result.prepared_text.normalized_sha256)
        self.assertEqual(result.audio.data[:4], b"RIFF")
        self.assertAlmostEqual(result.metrics.audio_duration_ms, 500.0)
        self.assertGreaterEqual(result.metrics.synthesis_ms, 0.0)
        self.assertGreaterEqual(result.metrics.real_time_factor, 0.0)
        self.assertEqual(backend.synthesis_calls, 1)
        self.assertIsInstance(backend.last_synthesis_request, PreparedHindiRequest)
        self.assertIn("पच्चीस", backend.last_synthesis_request.text)
        self.assertTrue(backend.last_synthesis_request.phoneme_words)

    def test_inference_runs_the_canonical_hindi_frontend_once(self):
        engine, backend = ready_engine()
        original = engine._voice._frontend.process
        calls = []

        def counted_process(text, language="hi-IN"):
            calls.append((text, language))
            return original(text, language)

        engine._voice._frontend.process = counted_process
        engine.generate(InferenceRequest("मेरे पास २५ किताबें हैं।"))
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0][1], "hi-IN")
        self.assertIsInstance(backend.last_synthesis_request, PreparedHindiRequest)

    def test_latin_and_romanized_hindi_tokens_are_rejected(self):
        engine, backend = ready_engine()
        for text in ("hello", "नमस्ते phone", "Namaste aap kaise hain"):
            with self.subTest(text=text), self.assertRaisesRegex(ValueError, "(?i)Hindi-only|देवनागरी हिन्दी"):
                engine.generate(InferenceRequest(text))
        self.assertEqual(backend.synthesis_calls, 0)

    def test_unsupported_language_tag_is_rejected(self):
        engine, backend = ready_engine()
        with self.assertRaisesRegex(ValueError, "Hindi"):
            engine.generate(InferenceRequest("नमस्ते।", language="en-IN"))
        self.assertEqual(backend.synthesis_calls, 0)

    def test_complete_generation_rejects_corrupt_wav(self):
        engine, _ = ready_engine(FakeBackend(audio=b"not-a-wav"))
        with self.assertRaises(VoiceUnavailableError):
            engine.generate(InferenceRequest("नमस्ते।"))

    def test_complete_generation_rejects_truncated_wav_payload(self):
        engine, _ = ready_engine(FakeBackend(audio=make_wav()[:-20]))
        with self.assertRaisesRegex(VoiceUnavailableError, "truncated"):
            engine.generate(InferenceRequest("नमस्ते।"))

    def test_complete_generation_rejects_header_metadata_mismatch(self):
        engine, _ = ready_engine(FakeBackend(audio=make_wav(sample_rate=16_000)))
        with self.assertRaisesRegex(VoiceUnavailableError, "metadata"):
            engine.generate(InferenceRequest("नमस्ते।"))

    def test_prosody_plan_preserves_hindi_and_sentence_emotion(self):
        engine, backend = ready_engine()
        request = InferenceRequest(
            "पहला वाक्य। दूसरा वाक्य?",
            prosody=ProsodySettings(
                emotion="soothing", sentence_emotions=("happy", "curious"),
                loudness_db=1.0, pause_scale=1.2,
            ),
        )
        result = engine.generate(request)
        self.assertEqual([x.emotion for x in result.prosody_plan.segments], ["happy", "curious"])
        self.assertEqual("".join(x.text for x in result.prosody_plan.segments), result.prepared_text.normalized_text)
        self.assertEqual(backend.synthesis_calls, 1)

    def test_invalid_prosody_is_rejected_at_request_creation(self):
        with self.assertRaises(ValueError):
            ProsodySettings(emotion="panic")

    def test_sync_stream_yields_ordered_pcm_and_first_audio_time(self):
        engine, backend = ready_engine()
        request = InferenceRequest(
            "मेरे पास २५ किताबें हैं।",
            mode=InferenceMode.LOW_LATENCY_STREAM,
            request_id="stream-1",
        )
        chunks = list(engine.stream(request))
        self.assertEqual([chunk.sequence_index for chunk in chunks], [0, 1])
        self.assertTrue(all(chunk.request_id == "stream-1" for chunk in chunks))
        self.assertTrue(all(chunk.pcm_s16le for chunk in chunks))
        self.assertGreaterEqual(chunks[0].elapsed_ms, 0.0)
        self.assertEqual(backend.stream_calls, 1)
        self.assertEqual(backend.synthesis_calls, 0)
        self.assertIsInstance(backend.last_stream_request, PreparedHindiRequest)
        self.assertIn("पच्चीस", backend.last_stream_request.text)
        self.assertTrue(backend.last_stream_request.phoneme_words)

    def test_stream_never_falls_back_to_complete_audio(self):
        backend = NoStreamingBackend()
        engine, backend = ready_engine(backend)
        request = InferenceRequest("नमस्ते।", mode=InferenceMode.LOW_LATENCY_STREAM)
        with self.assertRaisesRegex(VoiceUnavailableError, "no WAV fallback"):
            list(engine.stream(request))
        self.assertEqual(backend.synthesis_calls, 0)

    def test_out_of_order_stream_chunk_is_rejected_and_stopped(self):
        backend = FakeBackend(chunks=[VoiceAudioChunk(1, b"\x01\x00" * 20)])
        engine, backend = ready_engine(backend)
        request = InferenceRequest("नमस्ते।", mode=InferenceMode.LOW_LATENCY_STREAM)
        with self.assertRaisesRegex(VoiceUnavailableError, "Out-of-order"):
            list(engine.stream(request))
        self.assertEqual(backend.stop_calls, 1)

    def test_partial_pcm_frame_is_rejected_and_stopped(self):
        backend = FakeBackend(chunks=[VoiceAudioChunk(0, b"\x01")])
        engine, backend = ready_engine(backend)
        request = InferenceRequest("नमस्ते।", mode=InferenceMode.LOW_LATENCY_STREAM)
        with self.assertRaisesRegex(VoiceUnavailableError, "partial audio frame"):
            list(engine.stream(request))
        self.assertEqual(backend.stop_calls, 1)

    def test_empty_stream_is_not_reported_as_success(self):
        backend = FakeBackend(chunks=[])
        engine, backend = ready_engine(backend)
        request = InferenceRequest("नमस्ते।", mode=InferenceMode.LOW_LATENCY_STREAM)
        with self.assertRaisesRegex(VoiceUnavailableError, "without producing audio"):
            list(engine.stream(request))
        self.assertEqual(backend.stop_calls, 1)

    def test_async_stream_yields_ordered_pcm_and_first_audio_time(self):
        backend = AsyncFakeBackend()
        engine, backend = ready_engine(backend)
        request = InferenceRequest("नमस्ते।", mode=InferenceMode.LOW_LATENCY_STREAM)

        async def collect():
            return [chunk async for chunk in engine.astream(request)]

        chunks = asyncio.run(collect())
        self.assertEqual([chunk.sequence_index for chunk in chunks], [0, 1])
        self.assertTrue(all(chunk.pcm_s16le for chunk in chunks))
        self.assertGreaterEqual(chunks[0].elapsed_ms, 0.0)
        self.assertEqual(backend.async_stream_calls, 1)
        self.assertEqual(backend.synthesis_calls, 0)
        self.assertIsInstance(backend.last_async_stream_request, PreparedHindiRequest)
        self.assertTrue(backend.last_async_stream_request.phoneme_words)

    def test_async_stream_close_stops_provider(self):
        backend = AsyncFakeBackend()
        engine, backend = ready_engine(backend)
        request = InferenceRequest("नमस्ते।", mode=InferenceMode.LOW_LATENCY_STREAM)

        async def close_after_first_chunk():
            iterator = engine.astream(request)
            first = await iterator.__anext__()
            self.assertEqual(first.sequence_index, 0)
            await iterator.aclose()

        asyncio.run(close_after_first_chunk())
        self.assertEqual(backend.stop_calls, 1)

    def test_load_and_unload_lifecycle(self):
        backend = FakeBackend()
        engine = InferenceEngine(backend)
        self.assertTrue(engine.load().verified_local)
        self.assertTrue(engine.status().ready)
        engine.unload()
        self.assertFalse(engine.status().ready)
        self.assertEqual(backend.load_calls, 1)
        self.assertEqual(backend.unload_calls, 1)

    def test_fake_backend_close_removes_temporary_artifacts(self):
        backend = FakeBackend()
        root = Path(backend.runtime.artifact_root)
        self.assertTrue(root.is_dir())
        backend.close()
        self.assertFalse(root.exists())
        self.assertEqual(backend.close_calls, 1)

    def test_fake_backend_release_removes_temporary_artifacts(self):
        backend = FakeBackend()
        root = Path(backend.runtime.artifact_root)
        self.assertTrue(root.is_dir())
        del backend
        gc.collect()
        self.assertFalse(root.exists())

    def test_prosody_planning_does_not_require_backend_or_generate_audio(self):
        engine = InferenceEngine()
        plan = engine.plan_prosody(InferenceRequest("क्या आप तैयार हैं?"))
        self.assertEqual(plan.segments[0].intonation, "rising_question")
        self.assertFalse(engine.status().ready)

    def test_stream_requires_explicit_mode(self):
        engine, _ = ready_engine()
        with self.assertRaisesRegex(ValueError, "requires mode"):
            list(engine.stream(InferenceRequest("नमस्ते।")))


if __name__ == "__main__":
    unittest.main()
