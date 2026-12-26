from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))

from create_local_vits_model_pack import main, safe_file  # noqa: E402


def create_pack_inputs(root: Path, *, sample_rate: int = 22_050, permission_ok: bool = True) -> None:
    (root / "config.json").write_text(json.dumps({
        "model": "vits", "use_phonemes": False, "audio": {"sample_rate": sample_rate},
    }), encoding="utf-8")
    (root / "best_model.pth").write_bytes(b"test-only-checkpoint-placeholder")
    (root / "voice-permission.json").write_text(json.dumps({
        "schema_version": 1, "voice_asset_id": "ASSET-007",
        "owner_attested": permission_ok, "training_use_authorized": permission_ok,
        "inference_use_authorized": permission_ok,
        "evidence_sha256": "a" * 64 if permission_ok else "",
    }), encoding="utf-8")


class LocalVitsModelPackTests(unittest.TestCase):
    def test_safe_file_rejects_traversal_and_windows_separator(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            with self.assertRaises(SystemExit):
                safe_file(root, "../outside")
            with self.assertRaises(SystemExit):
                safe_file(root, "folder" + chr(92) + "file.bin")

    def test_model_pack_manifest_is_created_with_file_hashes(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            create_pack_inputs(root)
            with mock.patch.object(sys, "argv", [
                "create_local_vits_model_pack.py", "--model-dir", str(root),
                "--revision", "asset007-vits-r1",
            ]), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(), 0)
            metadata = json.loads((root / "model-metadata.json").read_text(encoding="utf-8"))
            manifest = json.loads((root / "model-manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(metadata["voice_asset_id"], "ASSET-007")
            self.assertEqual(metadata["revision"], "asset007-vits-r1")
            self.assertEqual(manifest["revision"], metadata["revision"])
            self.assertEqual(len(manifest["artifacts"]), 4)
            self.assertTrue(all(len(item["sha256"]) == 64 for item in manifest["artifacts"]))

    def test_missing_permission_does_not_create_a_manifest(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            create_pack_inputs(root, permission_ok=False)
            with mock.patch.object(sys, "argv", [
                "create_local_vits_model_pack.py", "--model-dir", str(root),
                "--revision", "asset007-vits-r1",
            ]), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit):
                    main()
            self.assertFalse((root / "model-manifest.json").exists())

    def test_out_of_range_sample_rate_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            create_pack_inputs(root, sample_rate=1_000)
            with mock.patch.object(sys, "argv", [
                "create_local_vits_model_pack.py", "--model-dir", str(root),
                "--revision", "asset007-vits-r1",
            ]), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit):
                    main()
            self.assertFalse((root / "model-metadata.json").exists())

    @unittest.skipUnless(hasattr(os, "symlink"), "symbolic links are unavailable")
    def test_preexisting_temp_symlink_is_not_followed(self) -> None:
        with tempfile.TemporaryDirectory() as folder, tempfile.TemporaryDirectory() as outside:
            root = Path(folder)
            outside_file = Path(outside) / "outside.txt"
            outside_file.write_text("must stay unchanged", encoding="utf-8")
            create_pack_inputs(root)
            try:
                (root / "model-metadata.json.tmp").symlink_to(outside_file)
            except OSError as exc:
                self.skipTest(f"symlink creation is unavailable: {exc}")
            with mock.patch.object(sys, "argv", [
                "create_local_vits_model_pack.py", "--model-dir", str(root),
                "--revision", "asset007-vits-r1",
            ]), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(), 0)
            self.assertEqual(outside_file.read_text(encoding="utf-8"), "must stay unchanged")
            self.assertTrue((root / "model-metadata.json").is_file())


if __name__ == "__main__":
    unittest.main()
