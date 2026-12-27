"""Synthetic tests for CHI-118 neural checkpointing and prototype assembly."""
from __future__ import annotations

import json
import math
import tempfile
import unittest
from pathlib import Path

try:
    import torch
except ModuleNotFoundError:  # pragma: no cover - optional neural profile
    torch = None


@unittest.skipIf(torch is None, "Optional PyTorch neural test profile is not installed.")
class ChitraNeuralPrototypePipelineTests(unittest.TestCase):
    def _build_pipeline(self, seed: int = 20261227):
        from chitra_tts.neural.prototype_pipeline import (
            ChitraPrototypePipeline,
            PrototypeModelConfig,
        )

        torch.manual_seed(seed)
        cfg = PrototypeModelConfig(
            vocab_size=24,
            pad_token_id=0,
            hidden_channels=32,
            latent_channels=16,
            text_layers=1,
            text_heads=4,
            posterior_layers=1,
            duration_layers=1,
            vocoder_initial_channels=16,
            upsample_rates=(4, 4),
            discriminator_scales=(1, 2),
            discriminator_channels=(8, 16),
            sample_rate_hz=16_000,
            n_fft=64,
            hop_length=16,
            win_length=64,
            n_mels=12,
            f_min_hz=0.0,
            f_max_hz=8_000.0,
            dropout=0.0,
        )
        return ChitraPrototypePipeline(cfg), cfg

    def test_synthetic_training_step_updates_all_modules_with_finite_losses(self):
        model, _ = self._build_pipeline(101)
        gen_params = [p for m in model.generator_modules().values() for p in m.parameters()]
        disc_params = list(model.discriminator.parameters())
        opt_g = torch.optim.Adam(gen_params, lr=1e-3)
        opt_d = torch.optim.Adam(disc_params, lr=1e-3)

        before_text = model.text_encoder.token_embedding.weight.detach().clone()
        before_voc = model.vocoder.output_projection.weight.detach().clone()
        before_disc = model.discriminator.critics[0].output_projection.weight.detach().clone()

        tokens = torch.tensor([[1, 2, 3, 4, 0], [5, 6, 7, 0, 0]], dtype=torch.long)
        text_lengths = torch.tensor([4, 3], dtype=torch.long)
        waveforms = torch.randn((2, 160))
        waveforms[1, 128:] = 0.0
        sample_lengths = torch.tensor([160, 128], dtype=torch.long)

        gen = torch.Generator().manual_seed(7)
        metrics = model.training_step(
            tokens,
            text_lengths,
            waveforms,
            sample_lengths,
            opt_generator=opt_g,
            opt_discriminator=opt_d,
            generator=gen,
        )
        for value in (
            metrics.generator_total_loss,
            metrics.discriminator_loss,
            metrics.kl_loss,
            metrics.det_duration_loss,
            metrics.stoch_duration_nll,
            metrics.adv_generator_loss,
            metrics.feature_matching_loss,
            metrics.waveform_l1_loss,
        ):
            self.assertTrue(math.isfinite(value))
        self.assertGreater(metrics.generator_params, 0)
        self.assertGreater(metrics.discriminator_params, 0)
        self.assertGreater(metrics.elapsed_ms, 0.0)
        self.assertFalse(torch.equal(before_text, model.text_encoder.token_embedding.weight))
        self.assertFalse(torch.equal(before_voc, model.vocoder.output_projection.weight))
        self.assertFalse(torch.equal(before_disc, model.discriminator.critics[0].output_projection.weight))

    def test_audio_free_inference_is_deterministic_and_bounded(self):
        model, _ = self._build_pipeline(202)
        model.eval()
        tokens = torch.tensor([[1, 3, 5, 0], [2, 4, 0, 0]], dtype=torch.long)
        text_lengths = torch.tensor([3, 2], dtype=torch.long)

        out1 = model.synthesize_latents(tokens, text_lengths, temperature=0.0, noise_scale=0.0, max_duration=6)
        out2 = model.synthesize_latents(tokens, text_lengths, temperature=0.0, noise_scale=0.0, max_duration=6)
        self.assertTrue(torch.equal(out1.waveforms, out2.waveforms))
        self.assertTrue(torch.equal(out1.token_durations, out2.token_durations))
        self.assertEqual(out1.waveforms.shape[1], 1)
        self.assertTrue(torch.isfinite(out1.waveforms).all().item())
        self.assertTrue((out1.waveforms.abs() <= 1.0).all().item())
        self.assertTrue(torch.equal(out1.waveform_lengths, out1.frame_lengths * 16))
        self.assertEqual(int(out1.token_durations[0, 3].item()), 0)
        self.assertEqual(int(out1.token_durations[1, 2].item()), 0)

    def test_checkpoint_roundtrip_and_tamper_rejection(self):
        from chitra_tts.neural.checkpoint import (
            CheckpointError,
            load_prototype_checkpoint,
            save_prototype_checkpoint,
        )

        model, cfg = self._build_pipeline(303)
        gen_params = [p for m in model.generator_modules().values() for p in m.parameters()]
        opt_g = torch.optim.Adam(gen_params, lr=1e-3)
        opt_d = torch.optim.Adam(model.discriminator.parameters(), lr=1e-3)

        with tempfile.TemporaryDirectory() as tmpdir:
            meta = save_prototype_checkpoint(
                tmpdir,
                "step-0001",
                architecture_id=model.architecture_id,
                step=1,
                config=cfg.to_dict(),
                modules=model.checkpoint_modules(),
                optimizers={"generator": opt_g, "discriminator": opt_d},
                notes="synthetic test checkpoint",
            )
            self.assertTrue(meta.random_init_origin)
            self.assertEqual(meta.step, 1)

            # Refuse overwrite.
            with self.assertRaises(CheckpointError):
                save_prototype_checkpoint(
                    tmpdir,
                    "step-0001",
                    architecture_id=model.architecture_id,
                    step=1,
                    config=cfg.to_dict(),
                    modules=model.checkpoint_modules(),
                )

            # Restore into a freshly initialized model.
            restored, _ = self._build_pipeline(999)
            self.assertFalse(
                torch.equal(
                    model.text_encoder.token_embedding.weight,
                    restored.text_encoder.token_embedding.weight,
                )
            )
            loaded_meta = load_prototype_checkpoint(
                tmpdir,
                "step-0001",
                expected_architecture_id=model.architecture_id,
                modules=restored.checkpoint_modules(),
            )
            self.assertEqual(loaded_meta.weights_sha256, meta.weights_sha256)
            self.assertTrue(
                torch.equal(
                    model.text_encoder.token_embedding.weight,
                    restored.text_encoder.token_embedding.weight,
                )
            )
            self.assertTrue(
                torch.equal(
                    model.vocoder.output_projection.weight,
                    restored.vocoder.output_projection.weight,
                )
            )

            # Wrong architecture_id rejected.
            with self.assertRaises(CheckpointError):
                load_prototype_checkpoint(
                    tmpdir,
                    "step-0001",
                    expected_architecture_id="wrong.arch.id",
                    modules=restored.checkpoint_modules(),
                )

            # Tampering with weights fails SHA-256 verification.
            weights_file = Path(tmpdir) / meta.weights_file
            original = weights_file.read_bytes()
            weights_file.write_bytes(original[:-1] + bytes([original[-1] ^ 0xFF]))
            with self.assertRaises(CheckpointError):
                load_prototype_checkpoint(
                    tmpdir,
                    "step-0001",
                    expected_architecture_id=model.architecture_id,
                    modules=restored.checkpoint_modules(),
                )

            # Tampering with metadata random_init_origin rejected.
            weights_file.write_bytes(original)
            meta_file = Path(tmpdir) / "step-0001.meta.json"
            doc = json.loads(meta_file.read_text(encoding="utf-8"))
            doc["random_init_origin"] = False
            meta_file.write_text(json.dumps(doc), encoding="utf-8")
            with self.assertRaises(CheckpointError):
                load_prototype_checkpoint(
                    tmpdir,
                    "step-0001",
                    expected_architecture_id=model.architecture_id,
                    modules=restored.checkpoint_modules(),
                )


if __name__ == "__main__":
    unittest.main()
