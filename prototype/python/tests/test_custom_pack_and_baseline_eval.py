"""Tests for create_custom_vits_model_pack.py and evaluate_chitra_custom_baseline.py."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

try:
    import torch
except ModuleNotFoundError:  # pragma: no cover - optional neural profile
    torch = None

from chitra_tts.artifact_manifest import verify_artifact_manifest
from chitra_tts.contracts import DEFAULT_VOICE_ASSET_ID
from scripts.create_custom_vits_model_pack import (
    FULL_MODEL_ARCHITECTURE_ID,
    MODEL_ID,
    build_custom_vits_model_pack,
)

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"


def _write_fake_checkpoint(ckpt_dir: Path, stem: str, *, sample_rate_hz: int = 22_050) -> None:
    ckpt_dir.mkdir(parents=True, exist_ok=True)
    payload = b"synthetic-checkpoint-bytes"
    (ckpt_dir / f"{stem}.pt").write_bytes(payload)
    (ckpt_dir / f"{stem}.meta.json").write_text(
        json.dumps(
            {
                "architecture_id": FULL_MODEL_ARCHITECTURE_ID,
                "step": 2,
                "weights_sha256": hashlib.sha256(payload).hexdigest(),
                "config": {"model": {"sample_rate_hz": sample_rate_hz}},
            }
        ),
        encoding="utf-8",
    )


def _write_permission(path: Path, *, revision: str = "rev-1", permission: bool = True, voice: str = DEFAULT_VOICE_ASSET_ID) -> None:
    path.write_text(
        json.dumps(
            {
                "schema_version": 1,
                "voice_asset_id": voice,
                "model_id": MODEL_ID,
                "revision": revision,
                "explicit_owner_permission": permission,
                "model_terms_accepted": True,
                "allowed_use": "local_offline_synthesis",
                "evidence_sha256": "b" * 64,
            }
        ),
        encoding="utf-8",
    )


class CustomModelPackContractTests(unittest.TestCase):
    """Dependency-free fail-closed tests for create_custom_vits_model_pack.py."""

    def test_rejects_missing_permission_wrong_voice_tampered_sha_and_existing_dir(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            ckpt_dir = root / "checkpoints"
            _write_fake_checkpoint(ckpt_dir, "step-0000002")
            vocab_path = root / "vocabulary.json"
            vocab_path.write_text(json.dumps({"ordered_symbols": ["<pad>", "न"]}), encoding="utf-8")

            bad_perm = root / "bad_perm.json"
            _write_permission(bad_perm, permission=False)
            with self.assertRaises(ValueError):
                build_custom_vits_model_pack(
                    checkpoint_dir=ckpt_dir,
                    checkpoint_name="step-0000002",
                    vocabulary_json=vocab_path,
                    permission_json=bad_perm,
                    output_dir=root / "out1",
                    revision="rev-1",
                )

            wrong_voice = root / "wrong_voice.json"
            _write_permission(wrong_voice, voice="rasa-female-neutral")
            with self.assertRaises(ValueError):
                build_custom_vits_model_pack(
                    checkpoint_dir=ckpt_dir,
                    checkpoint_name="step-0000002",
                    vocabulary_json=vocab_path,
                    permission_json=wrong_voice,
                    output_dir=root / "out2",
                    revision="rev-1",
                )

            good_perm = root / "good_perm.json"
            _write_permission(good_perm)
            existing = root / "existing"
            existing.mkdir()
            with self.assertRaises(FileExistsError):
                build_custom_vits_model_pack(
                    checkpoint_dir=ckpt_dir,
                    checkpoint_name="step-0000002",
                    vocabulary_json=vocab_path,
                    permission_json=good_perm,
                    output_dir=existing,
                    revision="rev-1",
                )

            (ckpt_dir / "step-0000002.pt").write_bytes(b"corrupted")
            with self.assertRaises(ValueError):
                build_custom_vits_model_pack(
                    checkpoint_dir=ckpt_dir,
                    checkpoint_name="step-0000002",
                    vocabulary_json=vocab_path,
                    permission_json=good_perm,
                    output_dir=root / "out3",
                    revision="rev-1",
                )


@unittest.skipIf(torch is None, "Optional PyTorch neural test profile is not installed.")
class CustomPackAndBaselineEvalPyTorchTests(unittest.TestCase):
    """End-to-end CLI tests for model-pack creation + VoiceKit + 12-case baseline evaluator."""

    def test_pack_cli_and_baseline_eval_cli_end_to_end(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            train_dir = root / "train"
            train_proc = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "train_chitra_custom.py"),
                    "--output-dir",
                    str(train_dir),
                    "--synthetic-smoke",
                    "--device",
                    "cpu",
                    "--hidden-channels",
                    "32",
                    "--latent-channels",
                    "16",
                    "--n-fft",
                    "64",
                    "--hop-length",
                    "16",
                    "--upsample-rates",
                    "4,4",
                    "--win-length",
                    "64",
                    "--n-mels",
                    "12",
                    "--batch-size",
                    "2",
                    "--max-steps",
                    "2",
                    "--checkpoint-every-steps",
                    "2",
                    "--log-every-steps",
                    "2",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(train_proc.returncode, 0, msg=train_proc.stderr)

            perm_path = root / "voice-permission.json"
            _write_permission(perm_path, revision="rev-e2e")
            pack_dir = root / "pack"
            pack_proc = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "create_custom_vits_model_pack.py"),
                    "--checkpoint-dir",
                    str(train_dir / "checkpoints"),
                    "--checkpoint-name",
                    "step-0000002",
                    "--vocabulary-json",
                    str(train_dir / "vocabulary.json"),
                    "--permission-json",
                    str(perm_path),
                    "--output-dir",
                    str(pack_dir),
                    "--revision",
                    "rev-e2e",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(pack_proc.returncode, 0, msg=pack_proc.stderr)
            pack_payload = json.loads(pack_proc.stdout)
            self.assertEqual(pack_payload["status"], "ok")
            self.assertEqual(pack_payload["artifact_count"], 5)

            verified = verify_artifact_manifest(pack_dir, "model-manifest.json")
            self.assertEqual(verified.model_id, MODEL_ID)
            self.assertEqual(verified.revision, "rev-e2e")
            self.assertEqual(verified.verified_files, 5)
            synth_proc = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "synthesize_chitra_custom.py"),
                    "--checkpoint-dir",
                    str(pack_dir / "checkpoints"),
                    "--checkpoint-name",
                    "step-0000002",
                    "--vocabulary-json",
                    str(pack_dir / "vocabulary.json"),
                    "--text",
                    "नमस्ते",
                    "--output-wav",
                    str(root / "pack_out.wav"),
                    "--device",
                    "cpu",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(synth_proc.returncode, 0, msg=synth_proc.stderr)
            self.assertTrue((root / "pack_out.wav").is_file())

            eval_dir = root / "baseline_eval"
            eval_proc = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "evaluate_chitra_custom_baseline.py"),
                    "--checkpoint-dir",
                    str(train_dir / "checkpoints"),
                    "--checkpoint-name",
                    "step-0000002",
                    "--vocabulary-json",
                    str(train_dir / "vocabulary.json"),
                    "--output-dir",
                    str(eval_dir),
                    "--device",
                    "cpu",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(eval_proc.returncode, 0, msg=eval_proc.stderr)
            eval_payload = json.loads(eval_proc.stdout)
            self.assertEqual(eval_payload["status"], "ok")
            self.assertEqual(eval_payload["speaker_label"], "Rasa baseline (not ASSET-007)")
            self.assertEqual(eval_payload["case_count"], 12)
            self.assertEqual(eval_payload["file_check_passed"], 12)
            self.assertEqual(eval_payload["failed"], 0)
            self.assertTrue((eval_dir / "baseline_evaluation_report.json").is_file())
            self.assertEqual(len(list(eval_dir.glob("*.wav"))), 12)


if __name__ == "__main__":
    unittest.main()
