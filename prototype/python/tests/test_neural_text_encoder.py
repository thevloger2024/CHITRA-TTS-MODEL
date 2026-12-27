from __future__ import annotations

import unittest

try:
    import torch
except ImportError as exc:
    raise unittest.SkipTest(
        "PyTorch is optional; run the dedicated CHITRA neural component workflow."
    ) from exc

from chitra_tts.neural import TextEncoder, TextEncoderConfig


class TextEncoderConfigTests(unittest.TestCase):
    def test_accepts_configurable_vocabulary_without_freezing_ids(self):
        config = TextEncoderConfig(vocab_size=48, pad_token_id=3)
        self.assertEqual(config.vocab_size, 48)
        self.assertEqual(config.pad_token_id, 3)

    def test_rejects_pad_id_outside_vocabulary(self):
        with self.assertRaises(ValueError):
            TextEncoderConfig(vocab_size=8, pad_token_id=8)

    def test_rejects_hidden_size_not_divisible_by_heads(self):
        with self.assertRaises(ValueError):
            TextEncoderConfig(vocab_size=16, hidden_channels=30, num_heads=4)

    def test_rejects_invalid_dropout(self):
        for value in (-0.1, 1.0, float("inf"), float("nan"), True):
            with self.subTest(value=value), self.assertRaises((TypeError, ValueError)):
                TextEncoderConfig(vocab_size=16, dropout=value)


class TextEncoderForwardTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(20261227)
        self.config = TextEncoderConfig(
            vocab_size=32,
            pad_token_id=0,
            hidden_channels=32,
            latent_channels=16,
            num_layers=2,
            num_heads=4,
            feedforward_multiplier=2,
            max_sequence_length=12,
            dropout=0.0,
        )
        self.model = TextEncoder(self.config)
        self.model.eval()

    def test_returns_hidden_states_and_conditional_prior_shapes(self):
        token_ids = torch.tensor([[4, 5, 6, 0], [7, 8, 0, 0]], dtype=torch.long)
        lengths = torch.tensor([3, 2], dtype=torch.long)
        result = self.model(token_ids, lengths)
        self.assertEqual(tuple(result.hidden_states.shape), (2, 4, 32))
        self.assertEqual(tuple(result.prior_mean.shape), (2, 4, 16))
        self.assertEqual(tuple(result.prior_log_scale.shape), (2, 4, 16))
        self.assertEqual(tuple(result.valid_mask.shape), (2, 4))
        self.assertEqual(result.valid_mask.dtype, torch.bool)

    def test_padding_positions_are_zero_for_every_output(self):
        token_ids = torch.tensor([[4, 5, 0, 0], [7, 8, 9, 10]], dtype=torch.long)
        lengths = torch.tensor([2, 4], dtype=torch.long)
        result = self.model(token_ids, lengths)
        padding = ~result.valid_mask
        self.assertTrue(torch.equal(result.hidden_states[padding], torch.zeros_like(result.hidden_states[padding])))
        self.assertTrue(torch.equal(result.prior_mean[padding], torch.zeros_like(result.prior_mean[padding])))
        self.assertTrue(torch.equal(result.prior_log_scale[padding], torch.zeros_like(result.prior_log_scale[padding])))

    def test_conditional_prior_log_scale_is_clamped_on_valid_positions(self):
        token_ids = torch.tensor([[4, 5, 6], [7, 8, 0]], dtype=torch.long)
        lengths = torch.tensor([3, 2], dtype=torch.long)
        result = self.model(token_ids, lengths)
        valid = result.valid_mask.unsqueeze(-1).expand_as(result.prior_log_scale)
        values = result.prior_log_scale[valid]
        self.assertTrue(torch.all(values >= self.config.prior_log_scale_min))
        self.assertTrue(torch.all(values <= self.config.prior_log_scale_max))

    def test_forward_outputs_are_finite(self):
        token_ids = torch.tensor([[4, 5, 6, 0], [7, 8, 9, 0]], dtype=torch.long)
        lengths = torch.tensor([3, 3], dtype=torch.long)
        result = self.model(token_ids, lengths)
        for tensor in (result.hidden_states, result.prior_mean, result.prior_log_scale):
            self.assertTrue(torch.isfinite(tensor).all().item())

    def test_identical_seed_gives_identical_random_initialization(self):
        torch.manual_seed(77)
        first = TextEncoder(self.config)
        torch.manual_seed(77)
        second = TextEncoder(self.config)
        for name, value in first.state_dict().items():
            self.assertTrue(torch.equal(value, second.state_dict()[name]), name)

    def test_different_seed_changes_random_initialization(self):
        torch.manual_seed(77)
        first = TextEncoder(self.config)
        torch.manual_seed(78)
        second = TextEncoder(self.config)
        self.assertTrue(any(
            not torch.equal(value, second.state_dict()[name])
            for name, value in first.state_dict().items()
        ))

    def test_padding_row_stays_zero(self):
        self.assertTrue(torch.equal(
            self.model.token_embedding.weight[self.config.pad_token_id],
            torch.zeros(self.config.hidden_channels),
        ))

    def test_valid_sequence_positions_receive_gradients(self):
        self.model.train()
        token_ids = torch.tensor([[4, 5, 6], [7, 8, 0]], dtype=torch.long)
        lengths = torch.tensor([3, 2], dtype=torch.long)
        result = self.model(token_ids, lengths)
        loss = (
            result.hidden_states.square().mean()
            + result.prior_mean.square().mean()
            + result.prior_log_scale.square().mean()
        )
        loss.backward()
        embedding_grad = self.model.token_embedding.weight.grad
        self.assertIsNotNone(embedding_grad)
        self.assertTrue(torch.isfinite(embedding_grad).all().item())
        self.assertGreater(embedding_grad[[4, 5, 6, 7, 8]].abs().sum().item(), 0.0)
        attention_grad = self.model.layers[0].attention.in_proj_weight.grad
        self.assertIsNotNone(attention_grad)
        self.assertTrue(torch.isfinite(attention_grad).all().item())
        self.assertGreater(attention_grad.abs().sum().item(), 0.0)
        projection_grad = self.model.prior_projection.weight.grad
        self.assertIsNotNone(projection_grad)
        self.assertTrue(torch.isfinite(projection_grad).all().item())
        self.assertGreater(projection_grad.abs().sum().item(), 0.0)


class TextEncoderInputValidationTests(unittest.TestCase):
    def setUp(self):
        self.model = TextEncoder(TextEncoderConfig(
            vocab_size=16,
            hidden_channels=16,
            latent_channels=8,
            num_layers=1,
            num_heads=4,
            max_sequence_length=4,
            dropout=0.0,
        ))

    def test_rejects_wrong_token_tensor_dtype(self):
        with self.assertRaises(TypeError):
            self.model(torch.tensor([[1.0, 2.0]]), torch.tensor([2]))

    def test_rejects_wrong_lengths_dtype(self):
        with self.assertRaises(TypeError):
            self.model(torch.tensor([[1, 2]], dtype=torch.long), torch.tensor([2.0]))

    def test_rejects_wrong_token_rank(self):
        with self.assertRaises(ValueError):
            self.model(torch.tensor([1, 2]), torch.tensor([2]))

    def test_rejects_invalid_lengths(self):
        token_ids = torch.tensor([[1, 2, 0]], dtype=torch.long)
        for length in (0, 4):
            with self.subTest(length=length), self.assertRaises(ValueError):
                self.model(token_ids, torch.tensor([length], dtype=torch.long))

    def test_rejects_out_of_range_token_ids(self):
        with self.assertRaises(ValueError):
            self.model(torch.tensor([[1, 16]], dtype=torch.long), torch.tensor([2]))

    def test_rejects_pad_id_inside_valid_sequence(self):
        with self.assertRaises(ValueError):
            self.model(torch.tensor([[1, 0, 2]], dtype=torch.long), torch.tensor([3]))

    def test_rejects_non_pad_values_after_sequence_length(self):
        with self.assertRaises(ValueError):
            self.model(torch.tensor([[1, 2, 3]], dtype=torch.long), torch.tensor([2]))


if __name__ == "__main__":
    unittest.main()
