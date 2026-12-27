from __future__ import annotations
import unittest
try:
    import torch
except ModuleNotFoundError as exc:
    if exc.name != "torch": raise
    raise unittest.SkipTest("Run the dedicated optional PyTorch neural component workflow.") from exc
from chitra_tts.neural import TextEncoder, TextEncoderConfig
from chitra_tts.neural.alignment import maximum_monotonic_path
from chitra_tts.neural.posterior_encoder import AudioPosteriorEncoder
from chitra_tts.neural.vocoder import ChitraWaveformGenerator


class PosteriorEncoderTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(20261227)
        self.encoder = AudioPosteriorEncoder(feature_channels=6, hidden_channels=24,
            latent_channels=12, num_layers=2, kernel_size=5, dropout=0.0)

    def test_returns_hidden_posterior_and_latent_shapes(self):
        x = torch.randn(2, 7, 6)
        x[1, 5:] = 0
        r = self.encoder(x, torch.tensor([7, 5]), sample=False)
        self.assertEqual(tuple(r.hidden_states.shape), (2, 7, 24))
        self.assertEqual(tuple(r.posterior_mean.shape), (2, 7, 12))
        self.assertEqual(tuple(r.posterior_log_scale.shape), (2, 7, 12))
        self.assertEqual(tuple(r.latent.shape), (2, 7, 12))
        self.assertEqual(tuple(r.valid_mask.shape), (2, 7))
        self.assertTrue(torch.equal(r.latent, r.posterior_mean))

    def test_padding_is_zero_in_all_posterior_outputs(self):
        x = torch.randn(1, 5, 6)
        x[:, 3:] = 0
        r = self.encoder(x, torch.tensor([3]), sample=False)
        for value in (r.hidden_states, r.posterior_mean, r.posterior_log_scale, r.latent):
            self.assertTrue(torch.equal(value[:, 3:], torch.zeros_like(value[:, 3:])))
        self.assertTrue(torch.equal(r.valid_mask, torch.tensor([[True, True, True, False, False]])))

    def test_reparameterized_sampling_is_finite_and_seedable(self):
        x = torch.randn(1, 4, 6)
        a = self.encoder(x, torch.tensor([4]), sample=True, generator=torch.Generator().manual_seed(99))
        b = self.encoder(x, torch.tensor([4]), sample=True, generator=torch.Generator().manual_seed(99))
        self.assertTrue(torch.equal(a.latent, b.latent))
        self.assertTrue(torch.isfinite(a.latent).all())
        self.assertFalse(torch.equal(a.latent, a.posterior_mean))

    def test_posterior_log_scale_is_clamped(self):
        r = self.encoder(torch.randn(1, 3, 6), torch.tensor([3]), sample=False)
        self.assertTrue(torch.all(r.posterior_log_scale >= -7.0))
        self.assertTrue(torch.all(r.posterior_log_scale <= 2.0))

    def test_rejects_nonzero_right_padding(self):
        with self.assertRaisesRegex(ValueError, "zero-padded"):
            self.encoder(torch.randn(1, 4, 6), torch.tensor([2]), sample=False)

    def test_rejects_non_finite_features(self):
        x = torch.randn(1, 3, 6)
        x[0, 1, 0] = float("nan")
        with self.assertRaisesRegex(ValueError, "finite"):
            self.encoder(x, torch.tensor([3]), sample=False)

    def test_rejects_invalid_shapes_lengths_and_sample_flag(self):
        with self.assertRaises(ValueError):
            self.encoder(torch.randn(1, 3, 5), torch.tensor([3]), sample=False)
        with self.assertRaises(ValueError):
            self.encoder(torch.randn(1, 3, 6), torch.tensor([0]), sample=False)
        with self.assertRaises(TypeError):
            self.encoder(torch.randn(1, 3, 6), torch.tensor([3]), sample=1)

    def test_gradient_flows_through_posterior_encoder(self):
        x = torch.randn(1, 5, 6, requires_grad=True)
        r = self.encoder(x, torch.tensor([5]), sample=False)
        r.posterior_mean.square().mean().backward()
        self.assertIsNotNone(x.grad)
        self.assertGreater(x.grad.abs().sum().item(), 0.0)
        self.assertGreater(self.encoder.posterior_projection.weight.grad.abs().sum().item(), 0.0)


class MonotonicAlignmentTests(unittest.TestCase):
    def test_each_audio_frame_gets_one_monotonic_text_assignment(self):
        scores = torch.tensor([[[8., 8., 1., 0., 0.], [0., 0., 9., 9., 0.], [0., 0., 0., 0., 10.]]])
        path = maximum_monotonic_path(scores, torch.tensor([3]), torch.tensor([5]))
        self.assertEqual(tuple(path.shape), (1, 3, 5))
        self.assertTrue(torch.equal(path.sum(1), torch.ones(1, 5)))
        self.assertTrue(torch.all(path.sum(2) > 0))
        text_indices = path[0].argmax(0)
        self.assertTrue(torch.all(text_indices[1:] >= text_indices[:-1]))

    def test_batched_alignment_masks_padded_regions(self):
        path = maximum_monotonic_path(torch.zeros(2, 4, 6), torch.tensor([3, 2]), torch.tensor([6, 4]))
        self.assertTrue(torch.equal(path[0].sum(0), torch.ones(6)))
        self.assertTrue(torch.equal(path[1, :, :4].sum(0), torch.ones(4)))
        self.assertEqual(path[1, :, 4:].count_nonzero().item(), 0)
        self.assertEqual(path[1, 2:, :].count_nonzero().item(), 0)

    def test_tie_breaking_is_deterministic(self):
        scores = torch.zeros(1, 3, 5)
        first = maximum_monotonic_path(scores, torch.tensor([3]), torch.tensor([5]))
        second = maximum_monotonic_path(scores, torch.tensor([3]), torch.tensor([5]))
        self.assertTrue(torch.equal(first, second))

    def test_alignment_is_non_differentiable(self):
        scores = torch.randn(1, 2, 3, requires_grad=True)
        path = maximum_monotonic_path(scores, torch.tensor([2]), torch.tensor([3]))
        self.assertFalse(path.requires_grad)
        self.assertTrue(scores.requires_grad)

    def test_rejects_audio_shorter_than_text(self):
        with self.assertRaisesRegex(ValueError, "audio_lengths must be >= text_lengths"):
            maximum_monotonic_path(torch.zeros(1, 3, 2), torch.tensor([3]), torch.tensor([2]))

    def test_rejects_non_finite_valid_scores(self):
        scores = torch.zeros(1, 2, 3)
        scores[0, 0, 1] = float("inf")
        with self.assertRaisesRegex(ValueError, "must be finite"):
            maximum_monotonic_path(scores, torch.tensor([2]), torch.tensor([3]))


class ChitraWaveformGeneratorTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(20261228)
        self.generator = ChitraWaveformGenerator(latent_channels=12, upsample_rates=(2, 3), initial_channels=32)

    def test_waveform_length_matches_upsampling_factor(self):
        x = torch.randn(2, 5, 12)
        x[1, 3:] = 0
        result = self.generator(x, torch.tensor([5, 3]))
        self.assertEqual(self.generator.upsample_factor, 6)
        self.assertEqual(tuple(result.samples.shape), (2, 1, 30))
        self.assertEqual(result.lengths.tolist(), [30, 18])
        self.assertTrue(torch.all(result.samples.abs() <= 1.0))
        self.assertEqual(result.samples[1, :, 18:].count_nonzero().item(), 0)

    def test_waveform_generator_supports_configurable_output_channels(self):
        generator = ChitraWaveformGenerator(
            latent_channels=8, upsample_rates=(2, 2), initial_channels=32, output_channels=2
        )
        result = generator(torch.randn(1, 3, 8), torch.tensor([3]))
        self.assertEqual(tuple(result.samples.shape), (1, 2, 12))

    def test_waveform_gradients_reach_latents_and_generator_weights(self):
        x = torch.randn(1, 4, 12, requires_grad=True)
        result = self.generator(x, torch.tensor([4]))
        result.samples.square().mean().backward()
        self.assertIsNotNone(x.grad)
        self.assertGreater(x.grad.abs().sum().item(), 0.0)
        self.assertGreater(self.generator.input_projection.weight.grad.abs().sum().item(), 0.0)

    def test_rejects_bad_rates_shapes_and_nonzero_padding(self):
        with self.assertRaises(ValueError):
            ChitraWaveformGenerator(latent_channels=8, upsample_rates=(), initial_channels=32)
        with self.assertRaises(ValueError):
            ChitraWaveformGenerator(latent_channels=8, upsample_rates=(2, 1), initial_channels=32)
        with self.assertRaises(ValueError):
            self.generator(torch.randn(1, 4, 12), torch.tensor([2]))
        with self.assertRaises(ValueError):
            self.generator(torch.randn(1, 4, 11), torch.tensor([4]))

    def test_variable_length_batch_matches_single_item_after_training_biases(self):
        self.generator.eval()
        for module in self.generator.modules():
            if isinstance(module, (torch.nn.Conv1d, torch.nn.ConvTranspose1d)) and module.bias is not None:
                torch.nn.init.constant_(module.bias, 0.125)

        latents = torch.randn(2, 5, 12)
        latents[1, 3:] = 0
        batch_result = self.generator(latents, torch.tensor([5, 3]))
        single_result = self.generator(latents[1:2, :3].clone(), torch.tensor([3]))

        self.assertEqual(batch_result.lengths.tolist(), [30, 18])
        self.assertEqual(single_result.lengths.tolist(), [18])
        torch.testing.assert_close(
            batch_result.samples[1, :, :18],
            single_result.samples[0, :, :18],
            rtol=1e-5,
            atol=1e-6,
        )


class JointPrimitiveIntegrationTests(unittest.TestCase):
    def test_text_posterior_alignment_and_vocoder_connect(self):
        torch.manual_seed(20261229)
        text_encoder = TextEncoder(TextEncoderConfig(
            vocab_size=24, hidden_channels=16, latent_channels=12,
            num_layers=1, num_heads=4, max_sequence_length=8, dropout=0.0,
        ))
        posterior_encoder = AudioPosteriorEncoder(
            feature_channels=6, hidden_channels=16, latent_channels=12, num_layers=1, dropout=0.0,
        )
        vocoder = ChitraWaveformGenerator(latent_channels=12, upsample_rates=(2, 2), initial_channels=32)

        tokens = torch.tensor([[1, 2, 3, 0], [4, 5, 0, 0]], dtype=torch.long)
        text_lengths = torch.tensor([3, 2], dtype=torch.long)
        features = torch.randn(2, 6, 6)
        features[1, 5:] = 0
        audio_lengths = torch.tensor([6, 5], dtype=torch.long)

        prior = text_encoder(tokens, text_lengths)
        posterior = posterior_encoder(features, audio_lengths, sample=False)
        scores = torch.bmm(prior.hidden_states, posterior.hidden_states.transpose(1, 2))
        path = maximum_monotonic_path(scores, text_lengths, audio_lengths)
        expanded_prior = torch.bmm(path.transpose(1, 2), prior.prior_mean)
        self.assertEqual(tuple(expanded_prior.shape), tuple(posterior.posterior_mean.shape))
        self.assertTrue(torch.isfinite(expanded_prior).all())

        waveform = vocoder(posterior.latent, audio_lengths)
        self.assertEqual(tuple(waveform.samples.shape), (2, 1, 24))
        self.assertEqual(waveform.lengths.tolist(), [24, 20])
        self.assertTrue(torch.isfinite(waveform.samples).all())


if __name__ == "__main__":
    unittest.main()
