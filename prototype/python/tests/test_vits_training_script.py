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
