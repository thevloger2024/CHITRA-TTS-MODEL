"""Backend contract tests use an injected test synthesizer, never real model weights."""
from __future__ import annotations

import hashlib
import io
import json
import tempfile
import unittest
import wave
from array import array
from pathlib import Path
from types import SimpleNamespace

from chitra_tts import InferenceEngine, InferenceMode, InferenceRequest, ProsodySettings, VoiceUnavailableError
from chitra_tts.backends.coqui_vits import CoquiVitsBackend, MODEL_ID, _safe_relative_path


class FakeSynthesizer:
    def __init__(self, **kwargs):
        self.kwargs = kwargs
        self.output_sample_rate = 22_050
        self.tts_model = SimpleNamespace(length_scale=1.0)
        self.calls = []

    def tts(self, *, text, split_sentences):
        self.calls.append((text, split_sentences, self.tts_model.length_scale))
        return [0.12, -0.12] * 2_000 + [0.0] * 10_000


def make_pack(root: Path, *, permission_ok: bool = True) -> None:
    (root / "config.json").write_text(json.dumps({
        "model": "vits", "use_phonemes": False, "audio": {"sample_rate": 22_050},
    }), encoding="utf-8")
    (root / "best_model.pth").write_bytes(b"test-only-checkpoint-bytes")
    permission = {
        "schema_version": 1, "voice_asset_id": "ASSET-007",
        "owner_attested": permission_ok, "training_use_authorized": permission_ok,
        "inference_use_authorized": permission_ok,
        "evidence_sha256": "a" * 64 if permission_ok else "",
    }
    (root / "voice-permission.json").write_text(json.dumps(permission), encoding="utf-8")
    metadata = {
        "schema_version": 1, "model_id": MODEL_ID, "revision": "test-revision-1",
        "model_family": "vits", "language": "hi-IN", "voice_asset_id": "ASSET-007",
        "runtime_name": "coqui-tts", "runtime_version": "0.22.0",
        "sample_rate_hz": 22_050, "text_input": "devanagari_grapheme",
        "phoneme_conditioning": False, "config_file": "config.json",
        "checkpoint_file": "best_model.pth", "permission_file": "voice-permission.json",
    }
    (root / "model-metadata.json").write_text(json.dumps(metadata), encoding="utf-8")
    paths = ["config.json", "best_model.pth", "voice-permission.json", "model-metadata.json"]
    manifest = {
        "schema_version": 1, "model_id": MODEL_ID, "revision": "test-revision-1",
        "artifacts": [{
            "path": name, "size_bytes": (root / name).stat().st_size,
            "sha256": hashlib.sha256((root / name).read_bytes()).hexdigest(),
        } for name in paths],
    }
    (root / "model-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")


class CoquiVitsBackendTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        make_pack(self.root)
        self.factory_calls = []
        self.synth = FakeSynthesizer()

        def factory(**kwargs):
            self.factory_calls.append(kwargs)
            return self.synth

        self.backend = CoquiVitsBackend(self.root, device="cpu", synthesizer_factory=factory)

    def tearDown(self):
        self.backend.close()
        self.temp.cleanup()

    def test_status_reports_pack_preflight_not_loaded_model(self):
        status = self.backend.status()
        self.assertTrue(status.ready)
        self.assertEqual(status.voice_asset_id, "ASSET-007")
        self.assertTrue(status.offline_only)
        self.assertTrue(status.rights_verified)
        self.assertIsNone(self.backend._synthesizer)

    def test_engine_verifies_pack_and_loads_local_synthesizer(self):
        engine = InferenceEngine(self.backend)
        runtime = engine.load()
        self.assertTrue(runtime.verified_local)
        self.assertEqual(runtime.model_id, MODEL_ID)
        self.assertEqual(len(self.factory_calls), 1)
        self.assertEqual(self.factory_calls[0]["tts_checkpoint"], str(self.root / "best_model.pth"))
        self.assertEqual(self.factory_calls[0]["tts_config_path"], str(self.root / "config.json"))
        self.assertFalse(self.factory_calls[0]["use_cuda"])

    def test_local_adapter_emits_mono_pcm16_wav_from_test_waveform(self):
        engine = InferenceEngine(self.backend)
        engine.load()
        result = engine.generate(InferenceRequest("नमस्ते।"))
        self.assertEqual(result.audio.data[:4], b"RIFF")
        with wave.open(io.BytesIO(result.audio.data), "rb") as reader:
            self.assertEqual(reader.getframerate(), 22_050)
            self.assertEqual(reader.getnchannels(), 1)
            self.assertEqual(reader.getsampwidth(), 2)
            self.assertGreater(reader.getnframes(), 0)
            pcm = array("h")
            pcm.frombytes(reader.readframes(reader.getnframes()))
            self.assertGreater(max(abs(value) for value in pcm), 0)
        self.assertTrue(self.synth.calls)
        self.assertTrue(all(call[1] is False for call in self.synth.calls))

    def test_rate_uses_vits_length_scale_and_restores_original_value(self):
        engine = InferenceEngine(self.backend)
        engine.load()
        engine.generate(InferenceRequest("नमस्ते।", rate=1.25))
        self.assertTrue(any(abs(call[2] - 0.8) < 1e-6 for call in self.synth.calls))
        self.assertAlmostEqual(self.synth.tts_model.length_scale, 1.0)

    def test_coqui_adapter_does_not_advertise_or_fake_streaming(self):
        engine = InferenceEngine(self.backend)
        engine.load()
        self.assertFalse(engine.status().supports_streaming)
        self.assertFalse(engine.status().supports_async_streaming)
        request = InferenceRequest("नमस्ते।", mode=InferenceMode.LOW_LATENCY_STREAM)
        with self.assertRaisesRegex(VoiceUnavailableError, "No synchronous streaming method"):
            list(engine.stream(request))
        self.assertEqual(self.synth.calls, [])

    def test_pitch_emotion_and_breathing_fail_explicitly(self):
        self.backend.load()
        from chitra_tts import VoiceKit, VoiceRequest
        kit = VoiceKit(self.backend)
        with self.assertRaisesRegex(VoiceUnavailableError, "Pitch control"):
            kit.synthesize(VoiceRequest("नमस्ते", pitch=1.1))
        with self.assertRaisesRegex(VoiceUnavailableError, "emotion-conditioned"):
            kit.synthesize(VoiceRequest("नमस्ते", prosody=ProsodySettings(emotion="happy")))
        with self.assertRaisesRegex(VoiceUnavailableError, "Breathing audio"):
            kit.synthesize(VoiceRequest("नमस्ते", prosody=ProsodySettings(breathing_markers=True)))

    def test_missing_permission_gate_blocks_backend(self):
        make_pack(self.root, permission_ok=False)
        backend = CoquiVitsBackend(self.root, synthesizer_factory=lambda **kw: FakeSynthesizer())
        self.assertFalse(backend.status().ready)
        with self.assertRaises(VoiceUnavailableError):
            backend.load()

    def test_modified_checkpoint_is_blocked_before_factory_load(self):
        (self.root / "best_model.pth").write_bytes(b"changed-after-manifest")
        backend = CoquiVitsBackend(self.root, synthesizer_factory=lambda **kw: FakeSynthesizer())
        with self.assertRaisesRegex(VoiceUnavailableError, "checksum verification"):
            backend.load()
        self.assertFalse(self.factory_calls)

    def test_manifest_revision_must_match_model_metadata(self):
        manifest_path = self.root / "model-manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["revision"] = "different-revision"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        backend = CoquiVitsBackend(self.root, synthesizer_factory=lambda **kw: FakeSynthesizer())
        with self.assertRaisesRegex(VoiceUnavailableError, "identity/revision"):
            backend.load()

    def test_mismatched_voice_identity_is_blocked(self):
        metadata_path = self.root / "model-metadata.json"
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        metadata["voice_asset_id"] = "RASA-FEMALE"
        metadata_path.write_text(json.dumps(metadata), encoding="utf-8")
        backend = CoquiVitsBackend(self.root, synthesizer_factory=lambda **kw: FakeSynthesizer())
        self.assertFalse(backend.status().ready)

    def test_phoneme_conditioning_is_blocked(self):
        config_path = self.root / "config.json"
        config = json.loads(config_path.read_text(encoding="utf-8"))
        config["use_phonemes"] = True
        config_path.write_text(json.dumps(config), encoding="utf-8")
        backend = CoquiVitsBackend(self.root, synthesizer_factory=lambda **kw: FakeSynthesizer())
        with self.assertRaises(VoiceUnavailableError):
            backend.load()

    def test_device_is_explicit_and_runtime_is_local(self):
        self.backend.load()
        runtime = self.backend.runtime_info()
        self.assertFalse(runtime.network_required)
        self.assertEqual(runtime.device, "cpu")

    def test_single_windows_separator_is_rejected(self):
        windows_path = "folder" + chr(92) + "checkpoint.pth"
        with self.assertRaises(VoiceUnavailableError):
            _safe_relative_path(windows_path, "checkpoint_file")


if __name__ == "__main__":
    unittest.main()
