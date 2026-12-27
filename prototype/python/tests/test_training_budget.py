from __future__ import annotations

import json
import unittest
from contextlib import redirect_stdout
from io import StringIO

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

    def test_missing_gradient_and_activation_remain_unknown(self):
        result = estimate_training_memory(
            parameter_count=10,
            parameter_bytes_per_parameter=2,
            optimizer_state_bytes_per_parameter=0,
        )
        self.assertIsNone(result.gradient_memory_bytes)
        self.assertIsNone(result.activation_memory_bytes)
        self.assertEqual(result.known_component_subtotal_bytes, 20)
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

    def test_fractional_sample_frame_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "whole number of sample frames"):
            estimate_pcm_dataset_storage(
                duration_seconds="0.00001", sample_rate_hz=48_000, channels=1, bits_per_sample=16
            )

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
            ["gradient_memory", "activation_memory"],
        )
        self.assertEqual(report["raw_pcm_dataset"]["uncompressed_pcm_bytes"], 96_000)
        self.assertIn("Not peak RAM/VRAM", report["limitations"][1])

    def test_cli_requires_complete_pcm_arguments_when_any_is_supplied(self):
        with self.assertRaises(SystemExit) as caught:
            main([
                "--parameter-count", "1000",
                "--parameter-bytes-per-parameter", "4",
                "--optimizer-state-bytes-per-parameter", "8",
                "--duration-seconds", "1",
            ])
        self.assertEqual(caught.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
