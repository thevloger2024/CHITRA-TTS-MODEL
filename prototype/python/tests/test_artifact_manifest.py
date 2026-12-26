from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from chitra_tts.artifact_manifest import ArtifactManifestError, verify_artifact_manifest


class ArtifactManifestTests(unittest.TestCase):
    def build_manifest(self, root: Path) -> tuple[Path, str]:
        weights = b"local-test-weights"
        config = b'{"sample_rate":24000}'
        (root / "weights.bin").write_bytes(weights)
        (root / "config.json").write_bytes(config)
        payload = {
            "schema_version": 1,
            "model_id": "publisher/hindi-test-model",
            "revision": "0123456789abcdef",
            "artifacts": [
                {"path": "weights.bin", "size_bytes": len(weights),
                 "sha256": hashlib.sha256(weights).hexdigest()},
                {"path": "config.json", "size_bytes": len(config),
                 "sha256": hashlib.sha256(config).hexdigest()},
            ],
        }
        raw = json.dumps(payload, sort_keys=True).encode("utf-8")
        (root / "model-manifest.json").write_bytes(raw)
        return root / "model-manifest.json", hashlib.sha256(raw).hexdigest()

    def test_verifies_each_local_file_and_manifest_digest(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            _, expected_manifest_hash = self.build_manifest(root)
            result = verify_artifact_manifest(root)
            self.assertEqual(result.model_id, "publisher/hindi-test-model")
            self.assertEqual(result.revision, "0123456789abcdef")
            self.assertEqual(result.verified_files, 2)
            self.assertEqual(result.total_bytes, len(b"local-test-weights") + len(b'{"sample_rate":24000}'))
            self.assertEqual(result.manifest_sha256, expected_manifest_hash)

    def test_rejects_modified_weight_bytes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.build_manifest(root)
            (root / "weights.bin").write_bytes(b"tampered")
            with self.assertRaisesRegex(ArtifactManifestError, "size mismatch|SHA-256 mismatch"):
                verify_artifact_manifest(root)

    def test_rejects_unsafe_relative_paths(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            payload = {
                "schema_version": 1, "model_id": "x/y", "revision": "rev",
                "artifacts": [{"path": "../secret", "size_bytes": 0, "sha256": "0" * 64}],
            }
            (root / "model-manifest.json").write_text(json.dumps(payload), encoding="utf-8")
            with self.assertRaisesRegex(ArtifactManifestError, "unsafe artifact path"):
                verify_artifact_manifest(root)

    def test_rejects_missing_artifacts(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            payload = {
                "schema_version": 1, "model_id": "x/y", "revision": "rev",
                "artifacts": [{"path": "missing.bin", "size_bytes": 1, "sha256": "0" * 64}],
            }
            (root / "model-manifest.json").write_text(json.dumps(payload), encoding="utf-8")
            with self.assertRaisesRegex(ArtifactManifestError, "missing or escapes"):
                verify_artifact_manifest(root)

    def test_rejects_duplicate_entries_and_invalid_manifest_shape(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            data = b"x"
            (root / "x.bin").write_bytes(data)
            entry = {"path": "x.bin", "size_bytes": 1, "sha256": hashlib.sha256(data).hexdigest()}
            payload = {"schema_version": 1, "model_id": "x/y", "revision": "rev",
                       "artifacts": [entry, entry]}
            (root / "model-manifest.json").write_text(json.dumps(payload), encoding="utf-8")
            with self.assertRaisesRegex(ArtifactManifestError, "duplicate"):
                verify_artifact_manifest(root)
            payload["unexpected"] = True
            (root / "model-manifest.json").write_text(json.dumps(payload), encoding="utf-8")
            with self.assertRaisesRegex(ArtifactManifestError, "contain only"):
                verify_artifact_manifest(root)


if __name__ == "__main__":
    unittest.main()
