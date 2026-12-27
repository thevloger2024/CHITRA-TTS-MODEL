from __future__ import annotations

import unittest

try:
    import torch
except ModuleNotFoundError as exc:
    if exc.name != "torch":
        raise
    raise unittest.SkipTest("Run the dedicated optional PyTorch neural duration workflow.") from exc

from chitra_tts.neural.duration_predictor import (
    DurationPredictor,
    duration_prediction_loss,
    durations_from_alignment,
    log_durations_to_integer,
)


class AlignmentDurationTests(unittest.TestCase):
    def setUp(self):
        self.alignment = torch.zeros(2, 4, 6)
        self.alignment[0, 0, :2] = 1
        self.alignment[0, 1, 2] = 1
        self.alignment[0, 2, 3:5] = 1
        self.alignment[1, 0, 0] = 1
        self.alignment[1, 1, 1:3] = 1

    def test_extracts_frame_counts_and_zeroes_padded_tokens(self):
        durations = durations_from_alignment(
            self.alignment,
            torch.tensor([3, 2]),
            torch.tensor([5, 3]),
        )
        self.assertEqual(durations.dtype, torch.long)
        self.assertEqual(durations.tolist(), [[2, 1, 2, 0], [1, 2, 0, 0]])
        self.assertEqual(durations.sum(dim=1).tolist(), [5, 3])

    def test_rejects_fractional_or_non_binary_alignment(self):
        bad = self.alignment.clone()
        bad[0, 0, 0] = 0.5
        with self.assertRaisesRegex(ValueError, "binary one-hot"):
            durations_from_alignment(bad, torch.tensor([3, 2]), torch.tensor([5, 3]))

    def test_rejects_unassigned_or_double_assigned_frames(self):
        bad = self.alignment.clone()
        bad[0, :, 0] = 0
        with self.assertRaisesRegex(ValueError, "exactly one"):
            durations_from_alignment(bad, torch.tensor([3, 2]), torch.tensor([5, 3]))
        bad = self.alignment.clone()
        bad[0, 1, 0] = 1
        with self.assertRaisesRegex(ValueError, "exactly one"):
            durations_from_alignment(bad, torch.tensor([3, 2]), torch.tensor([5, 3]))

    def test_rejects_non_monotonic_paths_and_missing_token_coverage(self):
        bad = torch.zeros_like(self.alignment)
        bad[0, 0, 0] = 1
        bad[0, 2, 1] = 1
        bad[0, 1, 2:4] = 1
        bad[0, 2, 4] = 1
        bad[1, 0, 0] = 1
        bad[1, 1, 1:3] = 1
        with self.assertRaisesRegex(ValueError, "monotonic"):
            durations_from_alignment(bad, torch.tensor([3, 2]), torch.tensor([5, 3]))

    def test_rejects_nonzero_padded_regions(self):
        bad = self.alignment.clone()
        bad[1, 2, 4] = 1
        with self.assertRaisesRegex(ValueError, "Padded text"):
            durations_from_alignment(bad, torch.tensor([3, 2]), torch.tensor([5, 3]))
        bad = self.alignment.clone()
        bad[0, 0, 5] = 1
        with self.assertRaisesRegex(ValueError, "Padded audio"):
            durations_from_alignment(bad, torch.tensor([3, 2]), torch.tensor([5, 3]))

    def test_rejects_short_audio_and_invalid_lengths(self):
        with self.assertRaisesRegex(ValueError, "audio_lengths must be >= text_lengths"):
            durations_from_alignment(
                self.alignment, torch.tensor([3, 2]), torch.tensor([2, 3])
            )
        with self.assertRaises(ValueError):
            durations_from_alignment(self.alignment, torch.tensor([0, 2]), torch.tensor([5, 3]))


class DurationPredictorTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(20261227)
        self.predictor = DurationPredictor(
            hidden_channels=8,
            filter_channels=16,
            num_layers=2,
            kernel_size=3,
            dropout=0.0,
        )

    def test_output_shapes_mask_and_finite_values(self):
        hidden = torch.randn(2, 7, 8)
        hidden[1, 5:] = 0
        output = self.predictor(hidden, torch.tensor([7, 5]))
        self.assertEqual(tuple(output.log_durations.shape), (2, 7))
        self.assertEqual(tuple(output.valid_mask.shape), (2, 7))
        self.assertTrue(torch.isfinite(output.log_durations).all())
        self.assertTrue(torch.equal(output.valid_mask, torch.tensor([
            [True, True, True, True, True, True, True],
            [True, True, True, True, True, False, False],
        ])))
        self.assertEqual(output.log_durations[1, 5:].count_nonzero().item(), 0)

    def test_short_item_is_invariant_to_longer_batch_padding_with_biases(self):
        self.predictor.eval()
        for module in self.predictor.modules():
            if isinstance(module, torch.nn.Conv1d) and module.bias is not None:
                torch.nn.init.constant_(module.bias, 0.125)

        hidden = torch.randn(2, 8, 8)
        hidden[1, 5:] = 0
        batched = self.predictor(hidden, torch.tensor([8, 5])).log_durations[1, :5]
        single = self.predictor(hidden[1:2, :5], torch.tensor([5])).log_durations[0]
        self.assertTrue(torch.allclose(batched, single, atol=1e-6, rtol=1e-6))

    def test_gradient_flows_to_input_and_predictor_weights(self):
        hidden = torch.randn(2, 5, 8, requires_grad=True)
        output = self.predictor(hidden, torch.tensor([5, 5]))
        output.log_durations.square().mean().backward()
        self.assertIsNotNone(hidden.grad)
        self.assertGreater(hidden.grad.abs().sum().item(), 0.0)
        self.assertIsNotNone(self.predictor.output_projection.weight.grad)
        self.assertGreater(self.predictor.output_projection.weight.grad.abs().sum().item(), 0.0)

    def test_rejects_bad_shapes_lengths_padding_and_non_finite_values(self):
        with self.assertRaises(ValueError):
            self.predictor(torch.randn(1, 4, 7), torch.tensor([4]))
        with self.assertRaises(ValueError):
            self.predictor(torch.randn(1, 4, 8), torch.tensor([0]))
        with self.assertRaisesRegex(ValueError, "must be zero"):
            self.predictor(torch.ones(1, 4, 8), torch.tensor([2]))
        hidden = torch.randn(1, 4, 8)
        hidden[0, 1, 0] = float("nan")
        with self.assertRaisesRegex(ValueError, "finite"):
            self.predictor(hidden, torch.tensor([4]))

    def test_rejects_invalid_configuration(self):
        for kwargs in (
            {"hidden_channels": 8, "kernel_size": 2},
            {"hidden_channels": 8, "num_layers": 0},
            {"hidden_channels": 8, "dropout": 1.0},
        ):
            with self.assertRaises((TypeError, ValueError)):
                DurationPredictor(**kwargs)


class DurationObjectiveAndInferenceTests(unittest.TestCase):
    def test_masked_log_duration_loss_uses_only_valid_tokens(self):
        prediction = torch.tensor([[0.0, 0.0, 0.0], [0.0, 0.0, 0.0]], requires_grad=True)
        targets = torch.tensor([[1, 3, 0], [2, 0, 0]])
        loss = duration_prediction_loss(prediction, targets, torch.tensor([2, 1]))
        expected = torch.tensor([
            torch.log1p(torch.tensor(1.0)).square(),
            torch.log1p(torch.tensor(3.0)).square(),
            torch.log1p(torch.tensor(2.0)).square(),
        ]).mean()
        self.assertTrue(torch.allclose(loss, expected))
        loss.backward()
        self.assertIsNotNone(prediction.grad)
        self.assertEqual(prediction.grad[0, 2:].count_nonzero().item(), 0)
        self.assertEqual(prediction.grad[1, 1:].count_nonzero().item(), 0)

    def test_loss_rejects_zero_valid_targets_and_padded_values(self):
        with self.assertRaisesRegex(ValueError, "positive target"):
            duration_prediction_loss(
                torch.zeros(1, 2), torch.tensor([[0, 0]]), torch.tensor([2])
            )
        with self.assertRaisesRegex(ValueError, "Padded target"):
            duration_prediction_loss(
                torch.zeros(1, 2), torch.tensor([[1, 2]]), torch.tensor([1])
            )

    def test_log_predictions_convert_to_bounded_integer_durations(self):
        values = torch.tensor([[torch.log(torch.tensor(2.0)), 10_000.0, -10.0, 0.0]])
        result = log_durations_to_integer(values, torch.tensor([3]), max_duration=4)
        self.assertEqual(result.dtype, torch.long)
        self.assertEqual(result.tolist(), [[1, 4, 1, 0]])

    def test_duration_conversion_rejects_non_finite_and_nonzero_padding(self):
        with self.assertRaisesRegex(ValueError, "finite"):
            log_durations_to_integer(torch.tensor([[float("inf")]]), torch.tensor([1]))
        with self.assertRaisesRegex(ValueError, "Padded"):
            log_durations_to_integer(torch.tensor([[0.0, 1.0]]), torch.tensor([1]))

    def test_duration_conversion_rejects_invalid_caps_and_shapes(self):
        with self.assertRaises(ValueError):
            log_durations_to_integer(torch.zeros(1, 2), torch.tensor([2]), max_duration=0)
        with self.assertRaises(ValueError):
            log_durations_to_integer(torch.zeros(1, 2, 1), torch.tensor([2]))


if __name__ == "__main__":
    unittest.main()
