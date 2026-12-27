import unittest

from chitra_tts.training_budget import estimate_pcm_dataset_storage, estimate_training_memory


class TrainingMemoryEstimateTests(unittest.TestCase):
    def test_default_fp32_adam_known_floor_is_16_bytes_per_parameter(self):
        report = estimate_training_memory(parameter_count=1_000_000, batch_size=2)
        memory = report["memory_bytes"]
        self.assertEqual(memory["parameters"], 4_000_000)
        self.assertEqual(memory["gradients"], 4_000_000)
        self.assertEqual(memory["optimizer_state"], 8_000_000)
        self.assertEqual(memory["known_floor_without_activations"], 16_000_000)
        self.assertIsNone(memory["estimated_peak_with_safety_factor"])
        self.assertEqual(report["capacity_assessment"], "UNKNOWN")

    def test_peak_uses_explicit_activation_and_workspace_inputs(self):
        report = estimate_training_memory(
            parameter_count=1_000,
            batch_size=2,
            parameter_bytes_per_parameter=4,
            gradient_bytes_per_parameter=2,
            optimizer_state_bytes_per_parameter=8,
            activation_bytes_per_sample=100,
            workspace_bytes=50,
            safety_factor=1.1,
        )
        self.assertEqual(report["memory_bytes"]["activations"], 200)
        self.assertEqual(report["memory_bytes"]["known_floor_without_activations"], 14_050)
        self.assertEqual(report["memory_bytes"]["estimated_peak_with_safety_factor"], 15_675)

    def test_capacity_is_compared_only_when_peak_and_available_memory_exist(self):
        report = estimate_training_memory(
            parameter_count=10,
            batch_size=1,
            activation_bytes_per_sample=100,
            available_memory_bytes=1_000,
        )
        self.assertEqual(report["capacity_assessment"], "WITHIN_REPORTED_MEMORY")

    def test_over_capacity_is_reported_without_claiming_runtime_failure(self):
        report = estimate_training_memory(
            parameter_count=100,
            batch_size=2,
            activation_bytes_per_sample=10_000,
            available_memory_bytes=1_000,
        )
        self.assertEqual(report["capacity_assessment"], "EXCEEDS_REPORTED_MEMORY")

    def test_zero_available_memory_reports_exceeded_capacity(self):
        report = estimate_training_memory(
            parameter_count=1,
            batch_size=1,
            activation_bytes_per_sample=0,
            available_memory_bytes=0,
        )
        self.assertEqual(report["capacity_assessment"], "EXCEEDS_REPORTED_MEMORY")

    def test_available_memory_does_not_produce_verdict_without_activation_estimate(self):
        report = estimate_training_memory(
            parameter_count=10,
            batch_size=1,
            available_memory_bytes=1_000_000,
        )
        self.assertEqual(report["capacity_assessment"], "UNKNOWN")

    def test_custom_optimizer_state_size(self):
        report = estimate_training_memory(
            parameter_count=100,
            batch_size=1,
            parameter_bytes_per_parameter=2,
            gradient_bytes_per_parameter=2,
            optimizer_state_bytes_per_parameter=0,
            activation_bytes_per_sample=0,
            safety_factor=1.0,
        )
        self.assertEqual(report["memory_bytes"]["optimizer_state"], 0)
        self.assertEqual(report["capacity_assessment"], "UNKNOWN")

    def test_bool_parameter_count_is_rejected(self):
        with self.assertRaises(ValueError):
            estimate_training_memory(parameter_count=True, batch_size=1)

    def test_zero_batch_size_is_rejected(self):
        with self.assertRaises(ValueError):
            estimate_training_memory(parameter_count=1, batch_size=0)

    def test_non_finite_or_too_small_safety_factor_is_rejected(self):
        for value in (0.99, float("inf"), float("nan")):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    estimate_training_memory(parameter_count=1, batch_size=1, safety_factor=value)


class PcmDatasetStorageEstimateTests(unittest.TestCase):
    def test_mono_24khz_16bit_storage(self):
        report = estimate_pcm_dataset_storage(duration_seconds=2, sample_rate_hz=24_000)
        self.assertEqual(report["uncompressed_pcm_payload_bytes"], 96_000)
        self.assertEqual(report["estimated_bytes_with_margin"], 105_600)

    def test_stereo_24bit_audio_storage(self):
        report = estimate_pcm_dataset_storage(
            duration_seconds=1,
            sample_rate_hz=48_000,
            channels=2,
            bits_per_sample=24,
            storage_margin_factor=1.0,
        )
        self.assertEqual(report["uncompressed_pcm_payload_bytes"], 288_000)

    def test_invalid_audio_inputs_are_rejected(self):
        invalid_cases = (
            {"duration_seconds": 0, "sample_rate_hz": 24_000},
            {"duration_seconds": float("nan"), "sample_rate_hz": 24_000},
            {"duration_seconds": 1, "sample_rate_hz": 0},
            {"duration_seconds": 1, "sample_rate_hz": 24_000, "channels": True},
            {"duration_seconds": 1, "sample_rate_hz": 24_000, "bits_per_sample": 20},
        )
        for kwargs in invalid_cases:
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(ValueError):
                    estimate_pcm_dataset_storage(**kwargs)


if __name__ == "__main__":
    unittest.main()
