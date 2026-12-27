"""Compatibility tests for the pinned Coqui TTS 0.22.0 recipe."""
import unittest

from chitra_tts.training_compat import (
    GPU_SMOKE_DEFAULT_BATCH_SIZE,
    GPU_SMOKE_MAX_BATCH_SIZE,
    GPU_SMOKE_MAX_EVAL_SAMPLES,
    GPU_SMOKE_MAX_TRAIN_SAMPLES,
    limit_gpu_smoke_samples,
    require_cpu_smoke_settings,
    require_gpu_smoke_settings,
    require_resume_experiment_mode,
    require_tts_022_python,
)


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


class GpuTrainingSmokePolicyTests(unittest.TestCase):
    def test_default_and_limits_are_intentionally_small(self):
        self.assertEqual(GPU_SMOKE_DEFAULT_BATCH_SIZE, 2)
        self.assertEqual(GPU_SMOKE_MAX_BATCH_SIZE, 4)
        self.assertEqual(GPU_SMOKE_MAX_TRAIN_SAMPLES, 16)
        self.assertEqual(GPU_SMOKE_MAX_EVAL_SAMPLES, 4)

    def test_requires_visible_cuda(self):
        with self.assertRaisesRegex(RuntimeError, "requires PyTorch to see"):
            require_gpu_smoke_settings(
                cuda_available=False, allow_cpu=False, epochs=1, batch_size=2
            )

    def test_gpu_smoke_rejects_cpu_override(self):
        with self.assertRaisesRegex(RuntimeError, "cannot be combined"):
            require_gpu_smoke_settings(
                cuda_available=True, allow_cpu=True, epochs=1, batch_size=2
            )

    def test_gpu_smoke_requires_one_epoch(self):
        with self.assertRaisesRegex(RuntimeError, "exactly one epoch"):
            require_gpu_smoke_settings(
                cuda_available=True, allow_cpu=False, epochs=2, batch_size=2
            )

    def test_gpu_smoke_batch_size_is_bounded(self):
        for invalid in (0, GPU_SMOKE_MAX_BATCH_SIZE + 1):
            with self.subTest(batch_size=invalid), self.assertRaises(RuntimeError):
                require_gpu_smoke_settings(
                    cuda_available=True, allow_cpu=False, epochs=1, batch_size=invalid
                )

    def test_gpu_smoke_accepts_one_epoch_and_batch_size_one_to_four(self):
        for batch_size in range(1, GPU_SMOKE_MAX_BATCH_SIZE + 1):
            with self.subTest(batch_size=batch_size):
                require_gpu_smoke_settings(
                    cuda_available=True, allow_cpu=False, epochs=1, batch_size=batch_size
                )

    def test_sample_limit_is_deterministic_and_preserves_order(self):
        train = [f"train-{index}" for index in range(30)]
        validation = [f"validation-{index}" for index in range(10)]
        selected_train, selected_validation = limit_gpu_smoke_samples(train, validation)
        self.assertEqual(selected_train, train[:GPU_SMOKE_MAX_TRAIN_SAMPLES])
        self.assertEqual(selected_validation, validation[:GPU_SMOKE_MAX_EVAL_SAMPLES])

    def test_sample_limit_does_not_mutate_inputs_or_invent_examples(self):
        train = ["train-a", "train-b"]
        validation = ["validation-a"]
        selected_train, selected_validation = limit_gpu_smoke_samples(train, validation)
        self.assertEqual(selected_train, train)
        self.assertEqual(selected_validation, validation)
        self.assertIsNot(selected_train, train)
        self.assertIsNot(selected_validation, validation)

    def test_sample_limit_handles_empty_inputs(self):
        selected_train, selected_validation = limit_gpu_smoke_samples([], [])
        self.assertEqual(selected_train, [])
        self.assertEqual(selected_validation, [])


class TrainingResumeModeTests(unittest.TestCase):
    def test_standard_run_resumes_without_gpu_smoke_flag(self):
        require_resume_experiment_mode("standard", gpu_smoke=False)

    def test_gpu_smoke_run_resumes_with_gpu_smoke_flag(self):
        require_resume_experiment_mode("gpu_smoke", gpu_smoke=True)

    def test_gpu_smoke_run_cannot_resume_as_standard_training(self):
        with self.assertRaisesRegex(RuntimeError, "must be resumed with --gpu-smoke"):
            require_resume_experiment_mode("gpu_smoke", gpu_smoke=False)

    def test_standard_run_cannot_resume_as_gpu_smoke(self):
        with self.assertRaisesRegex(RuntimeError, "standard run must be resumed"):
            require_resume_experiment_mode("standard", gpu_smoke=True)


if __name__ == "__main__":
    unittest.main()
