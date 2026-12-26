"""Compatibility tests for the pinned Coqui TTS 0.22.0 recipe."""
import unittest

from chitra_tts.training_compat import require_cpu_smoke_settings, require_tts_022_python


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



class TrainingDevicePolicyTests(unittest.TestCase):
    def test_cuda_device_allows_full_training_without_cpu_flag(self):
        require_cpu_smoke_settings(
            cuda_available=True, allow_cpu=False, epochs=1000, batch_size=12
        )

    def test_cpu_without_explicit_opt_in_is_rejected(self):
        with self.assertRaisesRegex(RuntimeError, "CUDA GPU not found"):
            require_cpu_smoke_settings(
                cuda_available=False, allow_cpu=False, epochs=1, batch_size=1
            )

    def test_cpu_opt_in_rejects_default_full_training_settings(self):
        with self.assertRaisesRegex(RuntimeError, "one-epoch, batch-size-one"):
            require_cpu_smoke_settings(
                cuda_available=False, allow_cpu=True, epochs=1000, batch_size=12
            )

    def test_cpu_opt_in_rejects_multiple_epochs(self):
        with self.assertRaisesRegex(RuntimeError, "one-epoch, batch-size-one"):
            require_cpu_smoke_settings(
                cuda_available=False, allow_cpu=True, epochs=2, batch_size=1
            )

    def test_cpu_opt_in_rejects_batch_size_above_one(self):
        with self.assertRaisesRegex(RuntimeError, "one-epoch, batch-size-one"):
            require_cpu_smoke_settings(
                cuda_available=False, allow_cpu=True, epochs=1, batch_size=2
            )

    def test_cpu_opt_in_allows_exactly_one_epoch_and_one_sample_batch(self):
        require_cpu_smoke_settings(
            cuda_available=False, allow_cpu=True, epochs=1, batch_size=1
        )


if __name__ == "__main__":
    unittest.main()
