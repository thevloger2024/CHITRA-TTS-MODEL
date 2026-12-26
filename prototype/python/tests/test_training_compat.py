"""Compatibility tests for the pinned Coqui TTS 0.22.0 recipe."""
import unittest

from chitra_tts.training_compat import require_tts_022_python


class TTS022PythonCompatibilityTests(unittest.TestCase):
    def test_supports_python_310_and_311(self):
        require_tts_022_python((3, 10, 14))
        require_tts_022_python((3, 11, 9))

    def test_rejects_python_312_with_actionable_message(self):
        with self.assertRaisesRegex(RuntimeError, "Python 3.10 or 3.11"):
            require_tts_022_python((3, 12, 10))

    def test_rejects_incomplete_version_tuple(self):
        with self.assertRaisesRegex(RuntimeError, "Python 3.10 or 3.11"):
            require_tts_022_python((3,))


if __name__ == "__main__":
    unittest.main()
