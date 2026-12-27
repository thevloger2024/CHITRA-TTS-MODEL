from __future__ import annotations

import unittest

try:
    import torch
except ModuleNotFoundError as exc:
    if exc.name != "torch":
        raise
    raise unittest.SkipTest("Run the dedicated optional PyTorch neural discriminator workflow.") from exc

from chitra_tts.neural.adversarial_losses import (
    discriminator_hinge_loss,
    feature_matching_loss,
    generator_hinge_loss,
)
from chitra_tts.neural.discriminator import (
    MultiScaleDiscriminatorOutput,
    MultiScaleWaveformDiscriminator,
    ScaleDiscriminatorOutput,
)


class MultiScaleWaveformDiscriminatorTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(20261227)
        self.discriminator = MultiScaleWaveformDiscriminator(
            input_channels=1,
            scales=(1, 2, 4),
            channels=(8, 16),
            kernel_size=5,
        )

    def test_returns_per_scale_logits_features_and_valid_lengths(self):
        waveform = torch.randn(2, 1, 17)
        waveform[1, :, 13:] = 0
        output = self.discriminator(waveform, torch.tensor([17, 13]))
        self.assertEqual(len(output.scales), 3)
        for result, factor in zip(output.scales, (1, 2, 4)):
            expected_lengths = torch.tensor([(17 + factor - 1) // factor, (13 + factor - 1) // factor])
            expected_lengths = torch.div(expected_lengths + 1, 2, rounding_mode="floor")
            expected_lengths = torch.div(expected_lengths + 1, 2, rounding_mode="floor")
            self.assertTrue(torch.equal(result.lengths, expected_lengths))
            self.assertEqual(result.logits.shape[:2], (2, 1))
            self.assertEqual(len(result.feature_maps), 2)
            self.assertTrue(torch.isfinite(result.logits).all())
            mask = torch.arange(result.logits.shape[-1]).unsqueeze(0) >= result.lengths.unsqueeze(1)
            self.assertEqual(result.logits.masked_select(mask.unsqueeze(1)).count_nonzero().item(), 0)
            for feature, feature_lengths in zip(result.feature_maps, result.feature_lengths):
                feature_mask = torch.arange(feature.shape[-1]).unsqueeze(0) >= feature_lengths.unsqueeze(1)
                self.assertEqual(feature.masked_select(feature_mask.unsqueeze(1).expand_as(feature)).count_nonzero().item(), 0)

    def test_short_item_valid_logits_and_features_are_batch_padding_invariant(self):
        self.discriminator.eval()
        for module in self.discriminator.modules():
            if isinstance(module, torch.nn.Conv1d) and module.bias is not None:
                torch.nn.init.constant_(module.bias, 0.125)

        waveform = torch.randn(2, 1, 21)
        waveform[1, :, 15:] = 0
        batched = self.discriminator(waveform, torch.tensor([21, 15])).scales
        single = self.discriminator(waveform[1:2, :, :15], torch.tensor([15])).scales
        for batch_result, single_result in zip(batched, single):
            valid = int(batch_result.lengths[1].item())
            self.assertTrue(torch.allclose(batch_result.logits[1, :, :valid], single_result.logits[0], atol=1e-6, rtol=1e-6))
            for batch_feature, single_feature, feature_lengths, single_feature_lengths in zip(batch_result.feature_maps, single_result.feature_maps, batch_result.feature_lengths, single_result.feature_lengths):
                feature_valid = int(feature_lengths[1].item())
                self.assertEqual(feature_valid, int(single_feature_lengths[0].item()))
                self.assertTrue(torch.allclose(batch_feature[1, :, :feature_valid], single_feature[0, :, :feature_valid], atol=1e-6, rtol=1e-6))

    def test_very_short_valid_lengths_survive_all_configured_scales(self):
        waveform = torch.zeros(2, 1, 7)
        waveform[0, 0, 0] = 0.5
        waveform[1, 0, :2] = torch.tensor([0.25, -0.25])
        output = self.discriminator(waveform, torch.tensor([1, 2]))
        for scale in output.scales:
            self.assertTrue(torch.all(scale.lengths >= 1))
            self.assertTrue(torch.isfinite(scale.logits).all())

    def test_gradients_flow_to_waveform_and_each_scale_parameters(self):
        waveform = torch.randn(2, 1, 19, requires_grad=True)
        output = self.discriminator(waveform, torch.tensor([19, 19]))
        score = sum(scale.logits.square().mean() for scale in output.scales)
        score.backward()
        self.assertIsNotNone(waveform.grad)
        self.assertGreater(waveform.grad.abs().sum().item(), 0.0)
        for critic in self.discriminator.critics:
            self.assertIsNotNone(critic.output_projection.weight.grad)
            self.assertGreater(critic.output_projection.weight.grad.abs().sum().item(), 0.0)

    def test_rejects_invalid_inputs_and_scales(self):
        with self.assertRaises(ValueError):
            self.discriminator(torch.randn(1, 2, 10), torch.tensor([10]))
        with self.assertRaisesRegex(ValueError, "zero-padded"):
            self.discriminator(torch.ones(1, 1, 5), torch.tensor([3]))
        with self.assertRaises(ValueError):
            self.discriminator(torch.randn(1, 1, 5), torch.tensor([0]))
        bad_finite = torch.randn(1, 1, 5)
        bad_finite[0, 0, 2] = float("nan")
        with self.assertRaisesRegex(ValueError, "finite"):
            self.discriminator(bad_finite, torch.tensor([5]))
        with self.assertRaises(ValueError):
            MultiScaleWaveformDiscriminator(scales=(1, 1))
        with self.assertRaises(ValueError):
            MultiScaleWaveformDiscriminator(scales=(1, 0))
        with self.assertRaises(ValueError):
            MultiScaleWaveformDiscriminator(channels=())
        with self.assertRaises(ValueError):
            MultiScaleWaveformDiscriminator(kernel_size=4)


class AdversarialObjectiveTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(17)
        self.discriminator = MultiScaleWaveformDiscriminator(scales=(1, 2), channels=(8,), kernel_size=3)
        self.real = torch.randn(2, 1, 20)
        self.fake = torch.randn(2, 1, 20, requires_grad=True)
        self.lengths = torch.tensor([20, 15])
        self.real[1, :, 15:] = 0
        with torch.no_grad():
            self.fake[1, :, 15:] = 0
        self.real_outputs = self.discriminator(self.real, self.lengths)
        self.fake_outputs = self.discriminator(self.fake, self.lengths)

    def test_hinge_losses_are_finite_and_differentiable(self):
        d_loss = discriminator_hinge_loss(self.real_outputs, self.fake_outputs)
        g_loss = generator_hinge_loss(self.fake_outputs)
        fm_loss = feature_matching_loss(self.real_outputs, self.fake_outputs)
        for loss in (d_loss, g_loss, fm_loss):
            self.assertTrue(torch.isfinite(loss))
            self.assertEqual(loss.ndim, 0)
        (g_loss + fm_loss).backward()
        self.assertIsNotNone(self.fake.grad)
        self.assertGreater(self.fake.grad.abs().sum().item(), 0.0)

    def test_losses_ignore_padded_logits_and_features(self):
        altered_real = []
        altered_fake = []
        for real_scale, fake_scale in zip(self.real_outputs.scales, self.fake_outputs.scales):
            real_logits = real_scale.logits.clone()
            fake_logits = fake_scale.logits.clone()
            real_features = tuple(f.clone() for f in real_scale.feature_maps)
            fake_features = tuple(f.clone() for f in fake_scale.feature_maps)
            mask = torch.arange(real_logits.shape[-1]).unsqueeze(0) >= real_scale.lengths.unsqueeze(1)
            real_logits.masked_fill_(mask.unsqueeze(1), 1000.0)
            fake_logits.masked_fill_(mask.unsqueeze(1), -1000.0)
            for r_feature, f_feature, feature_lengths in zip(real_features, fake_features, real_scale.feature_lengths):
                feature_mask = torch.arange(r_feature.shape[-1]).unsqueeze(0) >= feature_lengths.unsqueeze(1)
                r_feature.masked_fill_(feature_mask.unsqueeze(1), 1000.0)
                f_feature.masked_fill_(feature_mask.unsqueeze(1), -1000.0)
            altered_real.append(ScaleDiscriminatorOutput(real_logits, real_features, real_scale.feature_lengths, real_scale.lengths))
            altered_fake.append(ScaleDiscriminatorOutput(fake_logits, fake_features, fake_scale.feature_lengths, fake_scale.lengths))
        changed_real = MultiScaleDiscriminatorOutput(tuple(altered_real))
        changed_fake = MultiScaleDiscriminatorOutput(tuple(altered_fake))
        self.assertTrue(torch.allclose(discriminator_hinge_loss(self.real_outputs, self.fake_outputs), discriminator_hinge_loss(changed_real, changed_fake)))
        self.assertTrue(torch.allclose(generator_hinge_loss(self.fake_outputs), generator_hinge_loss(changed_fake)))
        self.assertTrue(torch.allclose(feature_matching_loss(self.real_outputs, self.fake_outputs), feature_matching_loss(changed_real, changed_fake)))

    def test_discriminator_hinge_update_detaches_fake_generator_branch(self):
        fake = torch.randn(2, 1, 20, requires_grad=True)
        with torch.no_grad():
            fake[1, :, 15:] = 0
        real = torch.randn(2, 1, 20)
        real[1, :, 15:] = 0
        real_outputs = self.discriminator(real, self.lengths)
        # Detach fake waveform input for a discriminator optimizer step.
        fake_outputs = self.discriminator(fake.detach(), self.lengths)
        loss = discriminator_hinge_loss(real_outputs, fake_outputs)
        loss.backward()
        self.assertIsNone(fake.grad)
        self.assertIsNotNone(self.discriminator.critics[0].output_projection.weight.grad)

    def test_generator_objective_does_propagate_through_fake_branch(self):
        fake = torch.randn(2, 1, 20, requires_grad=True)
        with torch.no_grad():
            fake[1, :, 15:] = 0
        outputs = self.discriminator(fake, self.lengths)
        generator_hinge_loss(outputs).backward()
        self.assertIsNotNone(fake.grad)
        self.assertGreater(fake.grad.abs().sum().item(), 0.0)

    def test_rejects_real_fake_shape_or_length_mismatch(self):
        wrong_waveform = self.fake.detach().clone()
        wrong_waveform[1, :, 14:] = 0
        wrong = self.discriminator(wrong_waveform, torch.tensor([20, 14]))
        with self.assertRaisesRegex(ValueError, "lengths.*must match"):
            discriminator_hinge_loss(self.real_outputs, wrong)


if __name__ == "__main__":
    unittest.main()
