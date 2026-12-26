"""Compatibility checks for the pinned Hindi-female VITS training entrypoint."""
import unittest

from scripts.train_hindi_female_vits import require_supported_python


class VitsTrainingPythonCompatibilityTests(unittest.TestCase):
    def test_supported_recipe_interpreters(self):
        require_supported_python((3, 10, 14))
        require_supported_python((3, 11, 9))

    def test_rejects_contract_venv_python_312_before_dataset_or_runtime_access(self):
        with self.assertRaisesRegex(SystemExit, "Python 3.10 or 3.11"):
            require_supported_python((3, 12, 10))


if __name__ == "__main__":
    unittest.main()

class VitsTrainingResumeTests(unittest.TestCase):
    def _make_dataset(self, root):
        for name in (
            "import_summary.json", "manifest.jsonl", "metadata_train.csv",
            "metadata_validation.csv", "metadata_test.csv",
        ):
            (root / name).write_text(name + "\\n", encoding="utf-8")

    def _make_run(self, root, fingerprint):
        (root / "config.json").write_text(
            __import__("json").dumps({
                "epochs": 1000,
                "batch_size": 12,
                "training_seed": 20261226,
            }), encoding="utf-8",
        )
        (root / "checkpoint_100.pth").write_bytes(b"fake-checkpoint")
        (root / "chitra_training_state.json").write_text(
            __import__("json").dumps({
                "schema_version": 1,
                "dataset_fingerprint": fingerprint,
                "training_settings": {"epochs": 1000, "batch_size": 12, "seed": 20261226},
            }),
            encoding="utf-8",
        )

    def test_dataset_fingerprint_is_deterministic_and_changes_with_metadata(self):
        import tempfile
        from pathlib import Path
        from scripts.train_hindi_female_vits import dataset_fingerprint

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self._make_dataset(root)
            first = dataset_fingerprint(root)
            self.assertEqual(first, dataset_fingerprint(root))
            (root / "metadata_train.csv").write_text("changed\\n", encoding="utf-8")
            self.assertNotEqual(first, dataset_fingerprint(root))

    def test_valid_run_can_be_resumed_with_matching_dataset(self):
        import tempfile
        from pathlib import Path
        from scripts.train_hindi_female_vits import validate_resume_run

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            fingerprint = "a" * 64
            self._make_run(root, fingerprint)
            state = validate_resume_run(root, fingerprint)
            self.assertEqual(state["training_settings"]["epochs"], 1000)

    def test_resume_rejects_changed_dataset(self):
        import tempfile
        from pathlib import Path
        from scripts.train_hindi_female_vits import validate_resume_run

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self._make_run(root, "a" * 64)
            with self.assertRaisesRegex(SystemExit, "fingerprint mismatch"):
                validate_resume_run(root, "b" * 64)

    def test_resume_rejects_missing_checkpoint_or_finalized_run(self):
        import tempfile
        from pathlib import Path
        from scripts.train_hindi_female_vits import validate_resume_run

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self._make_run(root, "a" * 64)
            (root / "checkpoint_100.pth").unlink()
            with self.assertRaisesRegex(SystemExit, "no saved .pth checkpoint"):
                validate_resume_run(root, "a" * 64)
            (root / "checkpoint_100.pth").write_bytes(b"fake-checkpoint")
            (root / "training_result.json").write_text("{}", encoding="utf-8")
            with self.assertRaisesRegex(SystemExit, "already finalized"):
                validate_resume_run(root, "a" * 64)

    def test_resume_rejects_training_setting_changes(self):
        import tempfile
        from pathlib import Path
        from scripts.train_hindi_female_vits import validate_resume_run

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self._make_run(root, "a" * 64)
            with self.assertRaisesRegex(SystemExit, "batch_size must match"):
                validate_resume_run(root, "a" * 64, {"batch_size": 4})
