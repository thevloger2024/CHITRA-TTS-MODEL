from __future__ import annotations

import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path

from chitra_tts.training_budget import (
    estimate_pcm_dataset_storage,
    estimate_training_memory,
    format_bytes,
)
from scripts.report_training_budget import main


class TrainingMemoryEstimateTests(unittest.TestCase):
    def test_calculates_exact_supplied_components(self):
        result = estimate_training_memory(
            parameter_count=1_000_000,
            parameter_bytes_per_parameter=4,
            optimizer_state_bytes_per_parameter=8,
            gradient_bytes_per_parameter=4,
            activation_memory_bytes=3_000_000,
        )
        self.assertEqual(result.parameter_memory_bytes, 4_000_000)
        self.assertEqual(result.optimizer_state_memory_bytes, 8_000_000)
        self.assertEqual(result.gradient_memory_bytes, 4_000_000)
        self.assertEqual(result.activation_memory_bytes, 3_000_000)
        self.assertEqual(result.known_component_subtotal_bytes, 19_000_000)
        self.assertEqual(result.unknown_components, ())

    def test_missing_activation_remains_unknown(self):
        result = estimate_training_memory(
            parameter_count=10,
            parameter_bytes_per_parameter=2,
            optimizer_state_bytes_per_parameter=0,
        )
        self.assertIsNone(result.activation_memory_bytes)
        self.assertEqual(result.known_component_subtotal_bytes, 40)
        self.assertEqual(result.unknown_components, ("gradient_memory", "activation_memory"))

    def test_activation_bytes_per_sample_multiplies_explicit_batch(self):
        result = estimate_training_memory(
            parameter_count=2,
            parameter_bytes_per_parameter=4,
            optimizer_state_bytes_per_parameter=8,
            activation_bytes_per_sample=128,
            batch_size=8,
        )
        self.assertEqual(result.activation_memory_bytes, 1024)
        self.assertEqual(result.activation_bytes_per_sample, 128)
        self.assertEqual(result.batch_size, 8)

    def test_parameter_count_must_be_positive_integer(self):
        for value in (0, -1, True, 1.5, "10"):
            with self.subTest(value=value):
                with self.assertRaises((TypeError, ValueError)):
                    estimate_training_memory(
                        parameter_count=value,
                        parameter_bytes_per_parameter=4,
                        optimizer_state_bytes_per_parameter=8,
                    )

    def test_byte_widths_reject_bool_and_negative(self):
        with self.assertRaises(TypeError):
            estimate_training_memory(
                parameter_count=10,
                parameter_bytes_per_parameter=True,
                optimizer_state_bytes_per_parameter=8,
            )
        with self.assertRaises(ValueError):
            estimate_training_memory(
                parameter_count=10,
                parameter_bytes_per_parameter=4,
                optimizer_state_bytes_per_parameter=-1,
            )

    def test_gradient_width_must_be_non_negative_integer(self):
        with self.assertRaises(TypeError):
            estimate_training_memory(
                parameter_count=10,
                parameter_bytes_per_parameter=4,
                optimizer_state_bytes_per_parameter=8,
                gradient_bytes_per_parameter=False,
            )
        with self.assertRaises(ValueError):
            estimate_training_memory(
                parameter_count=10,
                parameter_bytes_per_parameter=4,
                optimizer_state_bytes_per_parameter=8,
                gradient_bytes_per_parameter=-1,
            )

    def test_activation_inputs_are_mutually_exclusive(self):
        with self.assertRaisesRegex(ValueError, "not both"):
            estimate_training_memory(
                parameter_count=10,
                parameter_bytes_per_parameter=4,
                optimizer_state_bytes_per_parameter=8,
                activation_memory_bytes=1024,
                activation_bytes_per_sample=64,
                batch_size=2,
            )

    def test_activation_sample_bytes_require_batch_size(self):
        with self.assertRaisesRegex(ValueError, "batch_size is required"):
            estimate_training_memory(
                parameter_count=10,
                parameter_bytes_per_parameter=4,
                optimizer_state_bytes_per_parameter=8,
                activation_bytes_per_sample=64,
            )

    def test_batch_size_is_rejected_without_sample_activation_input(self):
        with self.assertRaisesRegex(ValueError, "only valid"):
            estimate_training_memory(
                parameter_count=10,
                parameter_bytes_per_parameter=4,
                optimizer_state_bytes_per_parameter=8,
                batch_size=2,
            )

    def test_activation_batch_size_must_be_positive(self):
        with self.assertRaises(ValueError):
            estimate_training_memory(
                parameter_count=10,
                parameter_bytes_per_parameter=4,
                optimizer_state_bytes_per_parameter=8,
                activation_bytes_per_sample=64,
                batch_size=0,
            )


class OwnerCompatibilityAndCapacityTests(unittest.TestCase):
    def test_default_fp32_adam_floor_is_16_bytes_per_parameter(self):
        result = estimate_training_memory(parameter_count=1_000_000)
        self.assertEqual(result.known_floor_without_activations_bytes, 16_000_000)
        self.assertIsNone(result.estimated_peak_memory_bytes)
        self.assertEqual(result.capacity_assessment, "UNKNOWN")

    def test_workspace_and_safety_factor_match_decimal_arithmetic(self):
        result = estimate_training_memory(
            parameter_count=1_000,
            parameter_bytes_per_parameter=4,
            gradient_bytes_per_parameter=2,
            optimizer_state_bytes_per_parameter=8,
            activation_bytes_per_sample=100,
            batch_size=2,
            workspace_bytes=50,
            safety_factor="1.1",
        )
        self.assertEqual(result.known_floor_without_activations_bytes, 14_050)
        self.assertEqual(result.estimated_peak_memory_bytes, 15_675)

    def test_capacity_states_are_reported_only_from_supplied_values(self):
        within = estimate_training_memory(
            parameter_count=10,
            activation_memory_bytes=100,
            available_memory_bytes=1_000,
        )
        exceeded = estimate_training_memory(
            parameter_count=100,
            activation_memory_bytes=10_000,
            available_memory_bytes=1_000,
        )
        unknown = estimate_training_memory(
            parameter_count=10,
            available_memory_bytes=1_000,
        )
        self.assertEqual(within.capacity_assessment, "WITHIN_REPORTED_MEMORY")
        self.assertEqual(exceeded.capacity_assessment, "EXCEEDS_REPORTED_MEMORY")
        self.assertEqual(unknown.capacity_assessment, "UNKNOWN")

    def test_zero_available_memory_is_valid(self):
        result = estimate_training_memory(
            parameter_count=1,
            activation_memory_bytes=0,
            available_memory_bytes=0,
        )
        self.assertEqual(result.capacity_assessment, "EXCEEDS_REPORTED_MEMORY")

    def test_json_report_never_overwrites_existing_file(self):
        with tempfile.TemporaryDirectory() as folder:
            report_path = Path(folder) / "budget.json"
            first_output = StringIO()
            with redirect_stdout(first_output):
                first_status = main([
                    "--parameters", "1000",
                    "--json-report", str(report_path),
                    "--format", "json",
                ])
            self.assertEqual(first_status, 0)
            original = report_path.read_text(encoding="utf-8")
            self.assertEqual(
                json.loads(original)["training_memory"]["parameter_count"], 1000
            )

            errors = StringIO()
            with redirect_stdout(StringIO()), redirect_stderr(errors):
                second_status = main([
                    "--parameters", "10",
                    "--json-report", str(report_path),
                    "--format", "json",
                ])
            self.assertEqual(second_status, 2)
            self.assertIn("not overwritten", errors.getvalue())
            self.assertEqual(report_path.read_text(encoding="utf-8"), original)

    def test_cli_accepts_zero_available_gib(self):
        output = StringIO()
        with redirect_stdout(output):
            status = main([
                "--parameters", "1",
                "--activation-memory-bytes", "0",
                "--available-memory-gib", "0",
                "--format", "json",
            ])
        report = json.loads(output.getvalue())
        self.assertEqual(status, 0)
        self.assertEqual(
            report["training_memory"]["capacity_assessment"],
            "EXCEEDS_REPORTED_MEMORY",
        )


class PcmDatasetEstimateTests(unittest.TestCase):
    def test_one_second_mono_48khz_pcm16(self):
        result = estimate_pcm_dataset_storage(
            duration_seconds="1", sample_rate_hz=48_000, channels=1, bits_per_sample=16
        )
        self.assertEqual(result.sample_frames_per_channel, 48_000)
        self.assertEqual(result.bytes_per_sample_frame, 2)
        self.assertEqual(result.uncompressed_pcm_bytes, 96_000)

    def test_one_second_stereo_48khz_pcm24(self):
        result = estimate_pcm_dataset_storage(
            duration_seconds="1.0", sample_rate_hz=48_000, channels=2, bits_per_sample=24
        )
        self.assertEqual(result.bytes_per_sample_frame, 6)
        self.assertEqual(result.uncompressed_pcm_bytes, 288_000)

    def test_multiple_hours_calculate_exact_integer_bytes(self):
        result = estimate_pcm_dataset_storage(
            duration_seconds="3600", sample_rate_hz=16_000, channels=1, bits_per_sample=16
        )
        self.assertEqual(result.uncompressed_pcm_bytes, 115_200_000)

    def test_fractional_sample_frame_rounds_up_to_full_frame(self):
        result = estimate_pcm_dataset_storage(
            duration_seconds="0.00001", sample_rate_hz=48_000, channels=1, bits_per_sample=16
        )
        self.assertEqual(result.sample_frames_per_channel, 1)
        self.assertEqual(result.uncompressed_pcm_bytes, 2)

    def test_float_duration_is_rejected_to_avoid_ambiguous_precision(self):
        with self.assertRaises(TypeError):
            estimate_pcm_dataset_storage(
                duration_seconds=1.0, sample_rate_hz=48_000, channels=1, bits_per_sample=16
            )

    def test_non_finite_or_negative_duration_is_rejected(self):
        for value in ("NaN", "Infinity", "-0.1"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    estimate_pcm_dataset_storage(
                        duration_seconds=value, sample_rate_hz=48_000, channels=1, bits_per_sample=16
                    )

    def test_pcm_format_values_must_be_positive_integers(self):
        for kwargs in (
            {"sample_rate_hz": 0, "channels": 1, "bits_per_sample": 16},
            {"sample_rate_hz": 48_000, "channels": True, "bits_per_sample": 16},
            {"sample_rate_hz": 48_000, "channels": 1, "bits_per_sample": 0},
        ):
            with self.subTest(kwargs=kwargs):
                with self.assertRaises((TypeError, ValueError)):
                    estimate_pcm_dataset_storage(duration_seconds="1", **kwargs)

    def test_bits_per_sample_must_be_a_whole_number_of_bytes(self):
        with self.assertRaisesRegex(ValueError, "multiple of 8"):
            estimate_pcm_dataset_storage(
                duration_seconds="1", sample_rate_hz=48_000, channels=1, bits_per_sample=12
            )


class FormattingAndCliTests(unittest.TestCase):
    def test_format_bytes_uses_binary_units(self):
        self.assertEqual(format_bytes(1000), "1000 B")
        self.assertEqual(format_bytes(1024), "1.00 KiB")
        self.assertEqual(format_bytes(1024 * 1024), "1.00 MiB")

    def test_json_cli_reports_known_and_unknown_components(self):
        output = StringIO()
        with redirect_stdout(output):
            status = main([
                "--parameter-count", "1000",
                "--parameter-bytes-per-parameter", "4",
                "--optimizer-state-bytes-per-parameter", "8",
                "--duration-seconds", "1",
                "--sample-rate-hz", "48000",
                "--channels", "1",
                "--bits-per-sample", "16",
                "--format", "json",
            ])
        report = json.loads(output.getvalue())
        self.assertEqual(status, 0)
        self.assertEqual(report["training_memory"]["parameter_memory_bytes"], 4000)
        self.assertEqual(
            report["training_memory"]["unknown_components"],
            ["activation_memory"],
        )
        self.assertEqual(report["raw_pcm_dataset"]["uncompressed_pcm_bytes"], 96_000)
        self.assertIn("not peak RAM/VRAM", report["limitations"][1])

    def test_cli_uses_default_pcm_format_when_duration_is_supplied(self):
        output = StringIO()
        with redirect_stdout(output):
            status = main([
                "--parameter-count", "1000",
                "--duration-seconds", "1",
                "--format", "json",
            ])
        report = json.loads(output.getvalue())
        self.assertEqual(status, 0)
        self.assertEqual(report["raw_pcm_dataset"]["sample_rate_hz"], 24_000)
        self.assertEqual(report["raw_pcm_dataset"]["uncompressed_pcm_bytes"], 48_000)


if __name__ == "__main__":
    unittest.main()
