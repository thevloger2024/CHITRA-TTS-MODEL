from __future__ import annotations

import math
import unittest

try:
    import torch
except ModuleNotFoundError as exc:
    if exc.name != "torch":
        raise
    raise unittest.SkipTest("Run the optional CPU PyTorch neural workflow.") from exc

from chitra_tts.neural.stochastic_duration import (
    StochasticDurationModel,
    StochasticDurationOutput,
    sample_integer_durations,
    stochastic_duration_nll,
)


class StochasticDurationModelTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(20261227)
        self.model = StochasticDurationModel(
            hidden_channels=8, filter_channels=16, num_layers=2, dropout=0.0
        )

    def test_distribution_shapes_masks_and_finite_values(self):
        hidden = torch.randn(2, 7, 8)
        hidden[1, 5:] = 0
        result = self.model(hidden, torch.tensor([7, 5]))
        self.assertEqual(tuple(result.mean_log_duration.shape), (2, 7))
        self.assertEqual(tuple(result.log_scale.shape), (2, 7))
        self.assertEqual(tuple(result.valid_mask.shape), (2, 7))
        self.assertTrue(torch.isfinite(result.mean_log_duration).all())
        self.assertTrue(torch.isfinite(result.log_scale).all())
        self.assertTrue(torch.all(result.log_scale[result.valid_mask] >= -5.0))
        self.assertTrue(torch.all(result.log_scale[result.valid_mask] <= 2.0))

    def test_padding_parameters_are_zero(self):
        hidden = torch.randn(1, 5, 8)
        hidden[:, 3:] = 0
        result = self.model(hidden, torch.tensor([3]))
        self.assertEqual(result.mean_log_duration[:, 3:].count_nonzero().item(), 0)
        self.assertEqual(result.log_scale[:, 3:].count_nonzero().item(), 0)
        self.assertTrue(torch.equal(result.valid_mask, torch.tensor([[True, True, True, False, False]])))

    def test_padding_invariance_with_nonzero_convolution_biases(self):
        self.model.eval()
        for module in self.model.modules():
            if isinstance(module, torch.nn.Conv1d) and module.bias is not None:
                torch.nn.init.constant_(module.bias, 0.125)
        hidden = torch.randn(2, 8, 8)
        hidden[1, 5:] = 0
        batched = self.model(hidden, torch.tensor([8, 5]))
        single = self.model(hidden[1:2, :5].clone(), torch.tensor([5]))
        torch.testing.assert_close(batched.mean_log_duration[1, :5], single.mean_log_duration[0], rtol=1e-6, atol=1e-6)
        torch.testing.assert_close(batched.log_scale[1, :5], single.log_scale[0], rtol=1e-6, atol=1e-6)

    def test_gradients_reach_hidden_states_and_parameters(self):
        hidden = torch.randn(2, 5, 8, requires_grad=True)
        result = self.model(hidden, torch.tensor([5, 5]))
        (result.mean_log_duration.square().mean() + result.log_scale.square().mean()).backward()
        self.assertGreater(hidden.grad.abs().sum().item(), 0.0)
        self.assertGreater(self.model.output_projection.weight.grad.abs().sum().item(), 0.0)

    def test_rejects_invalid_inputs_and_configuration(self):
        with self.assertRaises(ValueError):
            self.model(torch.randn(1, 4, 7), torch.tensor([4]))
        with self.assertRaises(ValueError):
            self.model(torch.randn(1, 4, 8), torch.tensor([0]))
        with self.assertRaisesRegex(ValueError, "must be zero"):
            self.model(torch.ones(1, 4, 8), torch.tensor([2]))
        bad = torch.randn(1, 4, 8)
        bad[0, 1, 0] = float("nan")
        with self.assertRaisesRegex(ValueError, "finite"):
            self.model(bad, torch.tensor([4]))
        for kwargs in (
            {"hidden_channels": 8, "kernel_size": 2},
            {"hidden_channels": 8, "num_layers": 0},
            {"hidden_channels": 8, "dropout": 1.0},
            {"hidden_channels": 8, "filter_channels": True},
        ):
            with self.subTest(kwargs=kwargs), self.assertRaises((TypeError, ValueError)):
                StochasticDurationModel(**kwargs)


class StochasticDurationObjectiveTests(unittest.TestCase):
    def test_nll_matches_diagonal_gaussian_formula_and_masks_gradients(self):
        mask = torch.tensor([[True, True, False]])
        mean = torch.zeros(1, 3, requires_grad=True)
        log_scale = torch.zeros(1, 3, requires_grad=True)
        output = StochasticDurationOutput(mean, log_scale, mask)
        targets = torch.tensor([[1, 3, 0]])
        loss = stochastic_duration_nll(output, targets, torch.tensor([2]))
        values = torch.log1p(torch.tensor([1.0, 3.0]))
        expected = (0.5 * values.square() + 0.5 * math.log(2.0 * math.pi)).mean()
        self.assertTrue(torch.allclose(loss, expected))
        loss.backward()
        self.assertEqual(mean.grad[0, 2].item(), 0.0)
        self.assertEqual(log_scale.grad[0, 2].item(), 0.0)

    def test_nll_supports_alignment_count_targets(self):
        model = StochasticDurationModel(hidden_channels=8, filter_channels=16, dropout=0.0)
        hidden = torch.randn(2, 4, 8)
        hidden[1, 2:] = 0
        lengths = torch.tensor([4, 2])
        output = model(hidden, lengths)
        loss = stochastic_duration_nll(output, torch.tensor([[2, 1, 4, 3], [1, 2, 0, 0]]), lengths)
        self.assertTrue(torch.isfinite(loss))
        self.assertEqual(loss.ndim, 0)

    def test_nll_rejects_invalid_targets(self):
        output = StochasticDurationOutput(torch.zeros(1, 2), torch.zeros(1, 2), torch.tensor([[True, True]]))
        with self.assertRaisesRegex(ValueError, "non-negative"):
            stochastic_duration_nll(output, torch.tensor([[1, -1]]), torch.tensor([2]))
        with self.assertRaisesRegex(ValueError, "whole frame"):
            stochastic_duration_nll(output, torch.tensor([[1.0, 1.5]]), torch.tensor([2]))
        with self.assertRaisesRegex(ValueError, "finite"):
            stochastic_duration_nll(output, torch.tensor([[1.0, float("nan")]]), torch.tensor([2]))
        with self.assertRaisesRegex(ValueError, "positive target"):
            stochastic_duration_nll(output, torch.tensor([[0, 0]]), torch.tensor([2]))
        with self.assertRaisesRegex(ValueError, "Padded target"):
            stochastic_duration_nll(
                StochasticDurationOutput(torch.zeros(1, 2), torch.zeros(1, 2), torch.tensor([[True, False]])),
                torch.tensor([[1, 2]]),
                torch.tensor([1]),
            )

    def test_nll_rejects_bad_shapes_and_mask(self):
        output = StochasticDurationOutput(torch.zeros(1, 2), torch.zeros(1, 2), torch.tensor([[True, False]]))
        with self.assertRaisesRegex(ValueError, "match"):
            stochastic_duration_nll(output, torch.ones(1, 2, 1), torch.tensor([1]))
        with self.assertRaisesRegex(ValueError, "valid_mask"):
            stochastic_duration_nll(
                StochasticDurationOutput(torch.zeros(1, 2), torch.zeros(1, 2), torch.tensor([[True, True]])),
                torch.tensor([[1, 0]]),
                torch.tensor([1]),
            )


class StochasticDurationSamplingTests(unittest.TestCase):
    @staticmethod
    def distribution(count=32):
        mask = torch.ones(1, count, dtype=torch.bool)
        mean = torch.full((1, count), math.log1p(5.0))
        scale = torch.full((1, count), 1.5)
        return StochasticDurationOutput(mean, scale, mask)

    def test_sampling_is_seed_reproducible_positive_and_bounded(self):
        output = self.distribution()
        first = sample_integer_durations(output, torch.tensor([32]), generator=torch.Generator().manual_seed(123), max_duration=20)
        second = sample_integer_durations(output, torch.tensor([32]), generator=torch.Generator().manual_seed(123), max_duration=20)
        self.assertTrue(torch.equal(first, second))
        self.assertTrue(torch.all(first >= 1))
        self.assertTrue(torch.all(first <= 20))

    def test_different_seeds_change_stochastic_samples(self):
        output = self.distribution(64)
        first = sample_integer_durations(output, torch.tensor([64]), generator=torch.Generator().manual_seed(1))
        second = sample_integer_durations(output, torch.tensor([64]), generator=torch.Generator().manual_seed(2))
        self.assertFalse(torch.equal(first, second))

    def test_zero_temperature_uses_mean_without_rng(self):
        output = self.distribution(4)
        first = sample_integer_durations(output, torch.tensor([4]), generator=torch.Generator().manual_seed(1), temperature=0.0)
        second = sample_integer_durations(output, torch.tensor([4]), generator=torch.Generator().manual_seed(999), temperature=0.0)
        self.assertTrue(torch.equal(first, second))
        self.assertEqual(first.tolist(), [[5, 5, 5, 5]])

    def test_extreme_means_are_capped_before_exponentiation(self):
        output = StochasticDurationOutput(
            torch.full((1, 3), 1_000_000.0), torch.zeros(1, 3), torch.ones(1, 3, dtype=torch.bool)
        )
        result = sample_integer_durations(output, torch.tensor([3]), temperature=0.0, max_duration=7)
        self.assertEqual(result.tolist(), [[7, 7, 7]])

    def test_negative_log_durations_still_return_positive_frames(self):
        output = StochasticDurationOutput(
            torch.full((1, 2), -100.0), torch.zeros(1, 2), torch.ones(1, 2, dtype=torch.bool)
        )
        result = sample_integer_durations(output, torch.tensor([2]), temperature=0.0, max_duration=12)
        self.assertEqual(result.tolist(), [[1, 1]])

    def test_sampling_validates_temperature_generator_cap_and_lengths(self):
        output = self.distribution(3)
        with self.assertRaises(ValueError):
            sample_integer_durations(output, torch.tensor([3]), temperature=-0.1)
        with self.assertRaises(ValueError):
            sample_integer_durations(output, torch.tensor([3]), max_duration=0)
        with self.assertRaises(ValueError):
            sample_integer_durations(output, torch.tensor([2]))
        with self.assertRaises(TypeError):
            sample_integer_durations(output, torch.tensor([3]), generator="bad")
        with self.assertRaises(ValueError):
            sample_integer_durations(output, torch.tensor([3]), generator=torch.Generator(device="cpu"), temperature=float("nan"))


if __name__ == "__main__":
    unittest.main()
