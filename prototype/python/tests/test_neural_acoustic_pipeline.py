from __future__ import annotations

import unittest

try:
    import torch
except ModuleNotFoundError as exc:
    if exc.name != "torch":
        raise
    raise unittest.SkipTest(
        "Run the dedicated optional CPU PyTorch neural test workflow."
    ) from exc

from chitra_tts.neural.acoustic_frontend import AcousticFrontendConfig
from chitra_tts.neural.feature_normalization import AcousticFeatureStats
from chitra_tts.neural.acoustic_pipeline import (
    LogMelAcousticPipeline,
    LogMelAcousticPipelineOutput,
)


def make_config(**overrides):
    values = dict(
        sample_rate_hz=8000,
        n_fft=16,
        hop_length=4,
        win_length=16,
        n_mels=4,
        f_min_hz=0.0,
        f_max_hz=4000.0,
        mel_scale="slaney",
        mel_norm="slaney",
        power=2.0,
        center=True,
        pad_mode="constant",
        log_floor=1e-5,
    )
    values.update(overrides)
    return AcousticFrontendConfig(**values)


def make_waveforms(*, requires_grad=False, dtype=torch.float32):
    torch.manual_seed(20261227)
    waveforms = torch.zeros((2, 40), dtype=dtype)
    waveforms[0] = torch.randn(40, dtype=dtype)
    waveforms[1, :32] = torch.randn(32, dtype=dtype)
    if requires_grad:
        waveforms.requires_grad_()
    return waveforms


class LogMelAcousticPipelineTests(unittest.TestCase):
    def test_raw_route_returns_features_lengths_mask_and_disabled_flag(self):
        pipeline = LogMelAcousticPipeline(make_config())
        output = pipeline(make_waveforms(), torch.tensor([40, 32]))

        self.assertIsInstance(output, LogMelAcousticPipelineOutput)
        self.assertEqual(tuple(output.features.shape), (2, 11, 4))
        self.assertEqual(output.lengths.tolist(), [11, 9])
        self.assertEqual(output.valid_mask.dtype, torch.bool)
        self.assertTrue(torch.equal(output.valid_mask.sum(dim=1), output.lengths))
        self.assertFalse(output.normalization_applied)
        self.assertFalse(pipeline.normalization_enabled)
        self.assertTrue(torch.isfinite(output.features).all())
        self.assertEqual(output.features[1, 9:].count_nonzero().item(), 0)

    def test_optional_stats_route_applies_caller_channel_statistics(self):
        stats = AcousticFeatureStats(
            mean=(1.0, 2.0, 3.0, 4.0),
            scale=(2.0, 3.0, 4.0, 5.0),
            frame_count=128,
        )
        raw = LogMelAcousticPipeline(make_config())(
            make_waveforms(), torch.tensor([40, 32])
        )
        pipeline = LogMelAcousticPipeline(make_config(), stats=stats)
        normalized = pipeline(make_waveforms(), torch.tensor([40, 32]))

        mean = torch.tensor(stats.mean).view(1, 1, -1)
        scale = torch.tensor(stats.scale).view(1, 1, -1)
        expected = (raw.features - mean) / scale
        expected = expected.masked_fill(~raw.valid_mask.unsqueeze(-1), 0.0)

        self.assertTrue(pipeline.normalization_enabled)
        self.assertTrue(normalized.normalization_applied)
        self.assertTrue(torch.allclose(normalized.features, expected))
        self.assertTrue(torch.equal(normalized.lengths, raw.lengths))
        self.assertTrue(torch.equal(normalized.valid_mask, raw.valid_mask))
        self.assertEqual(normalized.features[1, 9:].count_nonzero().item(), 0)

    def test_pipeline_without_stats_is_exact_frontend_output(self):
        pipeline = LogMelAcousticPipeline(make_config())
        frontend_only = pipeline.frontend(
            make_waveforms(), torch.tensor([40, 32])
        )
        output = pipeline(make_waveforms(), torch.tensor([40, 32]))
        self.assertTrue(torch.equal(output.features, frontend_only.features))
        self.assertTrue(torch.equal(output.lengths, frontend_only.lengths))
        self.assertTrue(torch.equal(output.valid_mask, frontend_only.valid_mask))

    def test_stats_channel_count_must_match_mel_bins(self):
        stats = AcousticFeatureStats(
            mean=(0.0, 0.0, 0.0),
            scale=(1.0, 1.0, 1.0),
            frame_count=10,
        )
        with self.assertRaisesRegex(ValueError, "match config.n_mels"):
            LogMelAcousticPipeline(make_config(), stats=stats)

    def test_config_and_stats_types_are_validated(self):
        with self.assertRaisesRegex(TypeError, "AcousticFrontendConfig"):
            LogMelAcousticPipeline(object())
        with self.assertRaisesRegex(TypeError, "AcousticFeatureStats"):
            LogMelAcousticPipeline(make_config(), stats=object())

    def test_variable_length_item_is_padding_partition_invariant(self):
        waveforms = make_waveforms()
        pipeline = LogMelAcousticPipeline(make_config())
        together = pipeline(waveforms, torch.tensor([40, 32]))
        alone = pipeline(waveforms[1:2, :32], torch.tensor([32]))
        self.assertTrue(
            torch.allclose(
                together.features[1, :9],
                alone.features[0],
                atol=1e-6,
                rtol=1e-6,
            )
        )

    def test_normalized_pipeline_preserves_gradient_to_waveforms(self):
        stats = AcousticFeatureStats(
            mean=(0.0, 0.0, 0.0, 0.0),
            scale=(1.0, 1.0, 1.0, 1.0),
            frame_count=100,
        )
        waveforms = make_waveforms(requires_grad=True)
        output = LogMelAcousticPipeline(make_config(), stats=stats)(
            waveforms, torch.tensor([40, 32])
        )
        output.features.square().mean().backward()
        self.assertIsNotNone(waveforms.grad)
        self.assertTrue(torch.isfinite(waveforms.grad).all())
        self.assertGreater(waveforms.grad.abs().sum().item(), 0.0)

    def test_raw_pipeline_preserves_float64_dtype(self):
        output = LogMelAcousticPipeline(make_config())(
            make_waveforms(dtype=torch.float64),
            torch.tensor([40, 32]),
        )
        self.assertEqual(output.features.dtype, torch.float64)

    def test_output_is_deterministic_for_same_input_and_stats(self):
        stats = AcousticFeatureStats(
            mean=(0.0, 0.0, 0.0, 0.0),
            scale=(1.0, 1.0, 1.0, 1.0),
            frame_count=100,
        )
        pipeline = LogMelAcousticPipeline(make_config(), stats=stats)
        waveforms = make_waveforms()
        lengths = torch.tensor([40, 32])
        first = pipeline(waveforms, lengths)
        second = pipeline(waveforms, lengths)
        self.assertTrue(torch.equal(first.features, second.features))
        self.assertTrue(torch.equal(first.lengths, second.lengths))
        self.assertTrue(torch.equal(first.valid_mask, second.valid_mask))

    def test_invalid_waveform_lengths_fail_closed_through_frontend(self):
        pipeline = LogMelAcousticPipeline(make_config())
        with self.assertRaisesRegex(ValueError, "between 1"):
            pipeline(torch.randn(1, 40), torch.tensor([0]))

    def test_pipeline_does_not_mutate_caller_stats_or_waveforms(self):
        stats = AcousticFeatureStats(
            mean=(0.0, 0.0, 0.0, 0.0),
            scale=(1.0, 1.0, 1.0, 1.0),
            frame_count=100,
        )
        pipeline = LogMelAcousticPipeline(make_config(), stats=stats)
        waveforms = make_waveforms()
        before = waveforms.clone()
        stats_before = (stats.mean, stats.scale, stats.frame_count)
        pipeline(waveforms, torch.tensor([40, 32]))
        self.assertTrue(torch.equal(waveforms, before))
        self.assertEqual((stats.mean, stats.scale, stats.frame_count), stats_before)


if __name__ == "__main__":
    unittest.main()
