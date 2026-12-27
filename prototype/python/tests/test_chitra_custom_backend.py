"""Tests for ChitraCustomVitsBackend (dependency-free gates + PyTorch VoiceKit/evaluation)."""
from __future__ import annotations

import hashlib
import io
import json
import tempfile
import unittest
import wave
from pathlib import Path

try:
    import torch
except ModuleNotFoundError:  # pragma: no cover - optional neural profile
    torch = None

from chitra_tts.backends.chitra_custom import (
    MANIFEST_FILE,
    MODEL_ID,
    MODEL_METADATA_FILE,
    PERMISSION_FILE,
    RUNTIME_NAME,
    RUNTIME_VERSION,
    ChitraCustomVitsBackend,
)
from chitra_tts.contracts import (
    DEFAULT_VOICE_ASSET_ID,
    VoiceRequest,
    VoiceUnavailableError,
)
from chitra_tts.evaluation import run_hindi_evaluation
from chitra_tts.kit import VoiceKit
from chitra_tts.prosody import ProsodySettings


def _write_manifest(root: Path, paths: list[str], *, model_id: str = MODEL_ID, revision: str = "rev-1") -> None:
    artifacts = []
    for rel in paths:
        data = (root / rel).read_bytes()
        artifacts.append(
            {
                "path": rel,
                "size_bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
            }
        )
    (root / MANIFEST_FILE).write_text(
        json.dumps(
            {
                "schema_version": 1,
                "model_id": model_id,
                "revision": revision,
                "artifacts": artifacts,
            },
            indent=2,
        ),
        encoding="utf-8",
    )


def _write_metadata_and_permission(
    root: Path,
    *,
    sample_rate_hz: int = 16_000,
    checkpoint_stem: str = "step-0000002-final",
    vocabulary_file: str = "vocabulary.json",
    model_id: str = MODEL_ID,
    revision: str = "rev-1",
    explicit_permission: bool = True,
) -> None:
    (root / MODEL_METADATA_FILE).write_text(
        json.dumps(
            {
                "schema_version": 1,
                "model_id": model_id,
                "revision": revision,
                "voice_asset_id": DEFAULT_VOICE_ASSET_ID,
                "language": "hi-IN",
                "runtime": RUNTIME_NAME,
                "runtime_version": RUNTIME_VERSION,
                "sample_rate_hz": sample_rate_hz,
                "checkpoint_stem": checkpoint_stem,
                "checkpoint_file": f"checkpoints/{checkpoint_stem}.pt",
                "checkpoint_meta_file": f"checkpoints/{checkpoint_stem}.meta.json",
                "vocabulary_file": vocabulary_file,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    (root / PERMISSION_FILE).write_text(
        json.dumps(
            {
                "schema_version": 1,
                "voice_asset_id": DEFAULT_VOICE_ASSET_ID,
                "model_id": model_id,
                "revision": revision,
                "explicit_owner_permission": explicit_permission,
                "model_terms_accepted": True,
                "allowed_use": "local_offline_synthesis",
                "evidence_sha256": "a" * 64,
            },
            indent=2,
        ),
        encoding="utf-8",
    )


class ChitraCustomBackendContractTests(unittest.TestCase):
    """Dependency-free fail-closed pack, permission, and manifest tests."""

    def test_rejects_non_asset007_and_invalid_device(self):
        with self.assertRaises(ValueError):
            ChitraCustomVitsBackend(".", voice_asset_id="rasa-female-neutral")
        with self.assertRaises(ValueError):
            ChitraCustomVitsBackend(".", device="tpu")

    def test_status_and_load_fail_closed_when_files_missing_or_tampered(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            backend = ChitraCustomVitsBackend(root)
            self.assertFalse(backend.status().ready)

            _write_metadata_and_permission(root, explicit_permission=False)
            _write_manifest(root, [MODEL_METADATA_FILE, PERMISSION_FILE])
            self.assertFalse(backend.status().ready)

            _write_metadata_and_permission(root, explicit_permission=True)
            (root / "vocabulary.json").write_text("{}", encoding="utf-8")
            ckpt_dir = root / "checkpoints"
            ckpt_dir.mkdir()
            (ckpt_dir / "step-0000002-final.pt").write_bytes(b"fake")
            (ckpt_dir / "step-0000002-final.meta.json").write_text("{}", encoding="utf-8")
            _write_manifest(
                root,
                [
                    MODEL_METADATA_FILE,
                    PERMISSION_FILE,
                    "vocabulary.json",
                    "checkpoints/step-0000002-final.pt",
                    "checkpoints/step-0000002-final.meta.json",
                ],
            )
            self.assertTrue(backend.status().ready)

            # Tamper with checkpoint bytes -> manifest verification must reject load().
            (ckpt_dir / "step-0000002-final.pt").write_bytes(b"tampered")
            with self.assertRaises(VoiceUnavailableError):
                backend.load()

    def test_synthesize_rejects_unloaded_backend(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            voice = VoiceKit(ChitraCustomVitsBackend(tmpdir))
            with self.assertRaises(VoiceUnavailableError):
                voice.synthesize(VoiceRequest("नमस्ते", language="hi-IN"))


@unittest.skipIf(torch is None, "Optional PyTorch neural test profile is not installed.")
class ChitraCustomBackendPyTorchTests(unittest.TestCase):
    """End-to-end VoiceKit and 12-case Hindi evaluation tests with a synthetic DEC-022 pack."""

    def _build_synthetic_pack(self, root: Path) -> None:
        from chitra_tts.language.text_tokenizer import HindiTextTokenizer
        from chitra_tts.neural.batch_collator import (
            ChitraUtteranceSample,
            build_default_hindi_vocabulary,
            save_vocabulary_json,
        )
        from chitra_tts.neural.trainer import ChitraTrainConfig, ChitraTrainer
        from chitra_tts.neural.vits_model import ChitraFullModel, ChitraFullModelConfig

        torch.manual_seed(20261227)
        vocab = build_default_hindi_vocabulary()
        save_vocabulary_json(vocab, root / "vocabulary.json")
        tokenizer = HindiTextTokenizer(vocab)

        cfg = ChitraFullModelConfig(
            vocab_size=len(vocab.ordered_symbols),
            pad_token_id=vocab.pad_id,
            hidden_channels=32,
            latent_channels=16,
            text_layers=1,
            text_heads=4,
            posterior_layers=1,
            flow_layers=2,
            flow_hidden_channels=16,
            duration_layers=1,
            vocoder_initial_channels=16,
            upsample_rates=(4, 4),
            discriminator_scales=(1, 2),
            discriminator_channels=(8, 16),
            sample_rate_hz=24_000,
            n_fft=64,
            hop_length=16,
            win_length=64,
            n_mels=12,
            f_min_hz=0.0,
            f_max_hz=12_000.0,
            dropout=0.0,
        )
        model = ChitraFullModel(cfg)
        samples = [
            ChitraUtteranceSample("s1", tokenizer.tokenize("नमस्ते", "hi-IN").token_ids, torch.randn((320,)) * 0.05),
            ChitraUtteranceSample("s2", tokenizer.tokenize("भारत", "hi-IN").token_ids, torch.randn((320,)) * 0.05),
        ]
        trainer = ChitraTrainer(
            model,
            ChitraTrainConfig(
                output_dir=str(root),
                epochs=2,
                batch_size=2,
                max_steps=2,
                checkpoint_every_steps=0,
                log_every_steps=2,
                seed=20261227,
                device="cpu",
            ),
        )
        trainer.fit(samples, save_final_checkpoint=True)
        _write_metadata_and_permission(root, sample_rate_hz=24_000, checkpoint_stem="step-0000002-final")
        _write_manifest(
            root,
            [
                MODEL_METADATA_FILE,
                PERMISSION_FILE,
                "vocabulary.json",
                "checkpoints/step-0000002-final.pt",
                "checkpoints/step-0000002-final.meta.json",
            ],
        )

    def test_voicekit_synthesis_and_12_case_evaluation_with_synthetic_pack(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir) / "pack"
            root.mkdir()
            self._build_synthetic_pack(root)

            backend = ChitraCustomVitsBackend(root, device="cpu")
            info = backend.load()
            self.assertTrue(info.verified_local)
            self.assertTrue(info.model_loaded)
            self.assertFalse(info.network_required)

            voice = VoiceKit(backend)
            audio = voice.synthesize(VoiceRequest("नमस्ते भारत।", language="hi-IN"))
            self.assertEqual(audio.mime_type, "audio/wav")
            self.assertEqual(audio.sample_rate_hz, 24_000)
            with wave.open(io.BytesIO(audio.data), "rb") as reader:
                self.assertEqual(reader.getnchannels(), 1)
                self.assertEqual(reader.getsampwidth(), 2)
                self.assertEqual(reader.getframerate(), 24_000)
                self.assertGreater(reader.getnframes(), 0)

            # Unsupported controls must fail closed.
            with self.assertRaises(VoiceUnavailableError):
                voice.synthesize(VoiceRequest("नमस्ते", language="hi-IN", rate=1.2))
            with self.assertRaises(VoiceUnavailableError):
                voice.synthesize(VoiceRequest("नमस्ते", language="hi-IN", pitch=1.1))
            with self.assertRaises(VoiceUnavailableError):
                voice.synthesize(
                    VoiceRequest(
                        "नमस्ते",
                        language="hi-IN",
                        prosody=ProsodySettings(emotion="happy"),
                    )
                )

            # Run full 12-case frozen Hindi evaluation corpus against the loaded custom backend.
            eval_out = Path(tmpdir) / "eval-out"
            summary = run_hindi_evaluation(voice, output_root=eval_out)
            self.assertEqual(summary["case_count"], 12)
            self.assertEqual(summary["file_check_passed"], 12)
            self.assertEqual(summary["failed"], 0)
            self.assertEqual(len(list(eval_out.rglob("*.wav"))), 12)

            backend.close()
            self.assertFalse(backend.runtime_info().model_loaded)


if __name__ == "__main__":
    unittest.main()
