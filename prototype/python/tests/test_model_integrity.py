import json
import tempfile
import unittest
from pathlib import Path

from chitra_tts.model_integrity import (
    MANIFEST_NAME,
    MODEL_REVISION,
    create_model_manifest,
    verify_model_manifest,
)


class ModelIntegrityTests(unittest.TestCase):
    def make_model(self, root: Path) -> Path:
        model = root / "IndicF5"
        model.mkdir()
        (model / "config.json").write_text('{"model_type":"inf5"}', encoding="utf-8")
        (model / "model.py").write_text("# pinned custom model code", encoding="utf-8")
        (model / "model.safetensors").write_bytes(b"deterministic fake weights")
        create_model_manifest(model)
        return model

    def test_manifest_records_pinned_identity_and_verifies_hashes(self):
        with tempfile.TemporaryDirectory() as directory:
            model = self.make_model(Path(directory))
            manifest = json.loads((model / MANIFEST_NAME).read_text(encoding="utf-8"))
            self.assertEqual(manifest["model_id"], "ai4bharat/IndicF5")
            self.assertEqual(manifest["revision"], MODEL_REVISION)
            self.assertIn("model.safetensors", manifest["files"])
            valid, message = verify_model_manifest(model, verify_hashes=True)
            self.assertTrue(valid, message)

    def test_detects_same_size_model_file_modification(self):
        with tempfile.TemporaryDirectory() as directory:
            model = self.make_model(Path(directory))
            weights = model / "model.safetensors"
            original = weights.read_bytes()
            weights.write_bytes(b"X" + original[1:])
            valid, message = verify_model_manifest(model, verify_hashes=True)
            self.assertFalse(valid)
            self.assertIn("SHA-256", message)

    def test_detects_model_file_size_change_without_full_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            model = self.make_model(Path(directory))
            weights = model / "model.safetensors"
            weights.write_bytes(weights.read_bytes() + b"changed")
            valid, message = verify_model_manifest(model, verify_hashes=False)
            self.assertFalse(valid)
            self.assertIn("size", message.lower())

    def test_rejects_wrong_pinned_revision(self):
        with tempfile.TemporaryDirectory() as directory:
            model = self.make_model(Path(directory))
            path = model / MANIFEST_NAME
            manifest = json.loads(path.read_text(encoding="utf-8"))
            manifest["revision"] = "0" * 40
            path.write_text(json.dumps(manifest), encoding="utf-8")
            valid, message = verify_model_manifest(model)
            self.assertFalse(valid)
            self.assertIn("revision", message.lower())

    def test_requires_all_custom_model_files(self):
        with tempfile.TemporaryDirectory() as directory:
            model = Path(directory) / "IndicF5"
            model.mkdir()
            (model / "config.json").write_text("{}", encoding="utf-8")
            (model / "model.safetensors").write_bytes(b"fake weights")
            with self.assertRaisesRegex(RuntimeError, "model.py"):
                create_model_manifest(model)

    def test_missing_manifest_fails_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            model = self.make_model(Path(directory))
            (model / MANIFEST_NAME).unlink()
            valid, message = verify_model_manifest(model)
            self.assertFalse(valid)
            self.assertIn("missing", message.lower())


if __name__ == "__main__":
    unittest.main()
