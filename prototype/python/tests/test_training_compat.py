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



class CpuTrainingSampleLimitTests(unittest.TestCase):
    def test_cpu_smoke_uses_at_most_eight_train_and_two_validation_samples(self):
        from chitra_tts.training_compat import limit_cpu_smoke_samples

        train_samples = [f"train-{index}" for index in range(20)]
        eval_samples = [f"eval-{index}" for index in range(10)]

        selected_train, selected_eval = limit_cpu_smoke_samples(
            train_samples, eval_samples, cuda_available=False
        )

        self.assertEqual(selected_train, train_samples[:8])
        self.assertEqual(selected_eval, eval_samples[:2])
        self.assertLessEqual(len(selected_train), 8)
        self.assertLessEqual(len(selected_eval), 2)

    def test_cpu_smoke_sample_selection_is_deterministic(self):
        from chitra_tts.training_compat import limit_cpu_smoke_samples

        train_samples = [f"train-{index}" for index in range(12)]
        eval_samples = [f"eval-{index}" for index in range(4)]

        first = limit_cpu_smoke_samples(train_samples, eval_samples, cuda_available=False)
        second = limit_cpu_smoke_samples(train_samples, eval_samples, cuda_available=False)

        self.assertEqual(first, second)

    def test_cuda_training_keeps_every_train_and_validation_sample(self):
        from chitra_tts.training_compat import limit_cpu_smoke_samples

        train_samples = [f"train-{index}" for index in range(20)]
        eval_samples = [f"eval-{index}" for index in range(10)]

        selected_train, selected_eval = limit_cpu_smoke_samples(
            train_samples, eval_samples, cuda_available=True
        )

        self.assertEqual(selected_train, train_samples)
        self.assertEqual(selected_eval, eval_samples)

    def test_cpu_smoke_limit_accepts_empty_sequences_without_inventing_samples(self):
        from chitra_tts.training_compat import limit_cpu_smoke_samples

        selected_train, selected_eval = limit_cpu_smoke_samples(
            [], [], cuda_available=False
        )

        self.assertEqual(selected_train, [])
        self.assertEqual(selected_eval, [])


if __name__ == "__main__":
    unittest.main()
