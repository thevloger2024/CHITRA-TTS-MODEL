from __future__ import annotations

import math
import unittest

try:
    import torch
except ModuleNotFoundError as exc:
    if exc.name != "torch":
        raise
    raise unittest.SkipTest("Run the dedicated optional CPU PyTorch neural test workflow.") from exc

from chitra_tts.neural.feature_normalization import (
    AcousticFeatureNormalizer,
    AcousticFeatureStats,
    StreamingAcousticFeatureStats,
)


class StreamingAcousticFeatureStatsTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(20261227)
        self.first = torch.tensor(
            [[[1.0, 10.0], [2.0, 20.0], [3.0, 30.0], [0.0, 0.0]],
             [[4.0, 40.0], [5.0, 50.0], [0.0, 0.0], [0.0, 0.0]]],
            dtype=torch.float32,
        )
        self.first_lengths = torch.tensor([3, 2], dtype=torch.long)

    def test_statistics_match_valid_frame_reference_population_values(self):
        accumulator = StreamingAcousticFeatureStats()
        accumulator.update(self.first, self.first_lengths)
        stats = accumulator.finalize()
        valid = torch.cat((self.first[0, :3], self.first[1, :2]), dim=0).double()
        self.assertEqual(stats.frame_count, 5)
        self.assertEqual(stats.mean, tuple(valid.mean(0).tolist()))
        self.assertTrue(torch.allclose(torch.tensor(stats.scale, dtype=torch.float64), valid.std(0, unbiased=False), atol=1e-12))

    def test_streaming_updates_merge_to_same_statistics_as_one_batch(self):
        whole = StreamingAcousticFeatureStats().update(self.first, self.first_lengths).finalize()
        split = StreamingAcousticFeatureStats()
        split.update(self.first[:1], self.first_lengths[:1])
        split.update(self.first[1:], self.first_lengths[1:])
        result = split.finalize()
        self.assertEqual(result.frame_count, whole.frame_count)
        self.assertTrue(torch.allclose(torch.tensor(result.mean), torch.tensor(whole.mean), atol=1e-12))
        self.assertTrue(torch.allclose(torch.tensor(result.scale), torch.tensor(whole.scale), atol=1e-12))

    def test_padding_values_do_not_contribute_to_statistics(self):
        accumulator = StreamingAcousticFeatureStats()
        padded = self.first.clone()
        padded[0, 3] = 0
        padded[1, 2:] = 0
        accumulator.update(padded, self.first_lengths)
        stats = accumulator.finalize()
        expected = torch.tensor([[1., 10.], [2., 20.], [3., 30.], [4., 40.], [5., 50.]], dtype=torch.float64)
        self.assertTrue(torch.allclose(torch.tensor(stats.mean, dtype=torch.float64), expected.mean(0), atol=1e-12))

    def test_constant_channels_use_finite_minimum_scale(self):
        features = torch.zeros((2, 4, 2))
        features[0, :4] = 3.0
        features[1, :2] = 3.0
        stats = StreamingAcousticFeatureStats().update(features, torch.tensor([4, 2])).finalize()
        self.assertTrue(all(math.isfinite(x) and x > 0 for x in stats.scale))
        self.assertEqual(stats.scale, (1e-5, 1e-5))

    def test_finalize_rejects_no_observations(self):
        with self.assertRaisesRegex(RuntimeError, "before any valid frames"):
            StreamingAcousticFeatureStats().finalize()

    def test_channel_count_is_fixed_after_first_update(self):
        accumulator = StreamingAcousticFeatureStats()
        accumulator.update(self.first, self.first_lengths)
        with self.assertRaisesRegex(ValueError, "channel count changed"):
            accumulator.update(torch.ones(1, 2, 3), torch.tensor([2]))

    def test_explicit_channel_count_is_validated(self):
        with self.assertRaisesRegex(ValueError, "channel count"):
            StreamingAcousticFeatureStats(num_channels=3).update(self.first, self.first_lengths)

    def test_minimum_scale_must_be_positive_finite(self):
        acc = StreamingAcousticFeatureStats().update(self.first, self.first_lengths)
        for value in (0, -1, float("nan"), float("inf"), True):
            with self.subTest(value=value), self.assertRaises((TypeError, ValueError)):
                acc.finalize(min_scale=value)

    def test_rejects_bad_feature_rank_dtype_and_empty_shapes(self):
        acc = StreamingAcousticFeatureStats()
        with self.assertRaisesRegex(ValueError, "shape"):
            acc.update(torch.ones(2, 3), torch.tensor([3, 3]))
        with self.assertRaisesRegex(TypeError, "float32 or float64"):
            acc.update(torch.ones(1, 3, 2, dtype=torch.int64), torch.tensor([3]))
        with self.assertRaisesRegex(ValueError, "non-empty"):
            acc.update(torch.empty(1, 0, 2), torch.tensor([1]))

    def test_rejects_invalid_lengths_and_nonzero_padding(self):
        acc = StreamingAcousticFeatureStats()
        with self.assertRaisesRegex(ValueError, "int64"):
            acc.update(self.first, self.first_lengths.to(torch.int32))
        with self.assertRaisesRegex(ValueError, "between 1"):
            acc.update(self.first, torch.tensor([0, 2]))
        with self.assertRaisesRegex(ValueError, "zero-padded"):
            bad = self.first.clone()
            bad[1, 3, 0] = 1
            acc.update(bad, self.first_lengths)

    def test_rejects_nonfinite_feature_values(self):
        bad = self.first.clone()
        bad[0, 0, 0] = float("nan")
        with self.assertRaisesRegex(ValueError, "finite"):
            StreamingAcousticFeatureStats().update(bad, self.first_lengths)


class AcousticFeatureNormalizerTests(unittest.TestCase):
    def setUp(self):
        self.features = torch.tensor(
            [[[1., 10.], [3., 30.], [0., 0.]],
             [[5., 50.], [0., 0.], [0., 0.]]],
            dtype=torch.float32,
        )
        self.lengths = torch.tensor([2, 1], dtype=torch.long)
        self.stats = AcousticFeatureStats(mean=(3.0, 30.0), scale=(2.0, 20.0), frame_count=3)
        self.normalizer = AcousticFeatureNormalizer(self.stats)

    def test_normalize_uses_supplied_channel_statistics_and_keeps_padding_zero(self):
        output = self.normalizer.normalize(self.features, self.lengths)
        expected = torch.tensor([[[-1., -1.], [0., 0.], [0., 0.]],
                                 [[1., 1.], [0., 0.], [0., 0.]]])
        self.assertTrue(torch.equal(output, expected))

    def test_denormalize_is_inverse_on_valid_frames(self):
        normalized = self.normalizer.normalize(self.features, self.lengths)
        restored = self.normalizer.denormalize(normalized, self.lengths)
        self.assertTrue(torch.allclose(restored, self.features))
        self.assertEqual(restored[0, 2:].count_nonzero().item(), 0)

    def test_normalization_is_padding_partition_invariant(self):
        together = self.normalizer.normalize(self.features, self.lengths)
        alone = self.normalizer.normalize(self.features[1:2, :1], torch.tensor([1]))
        self.assertTrue(torch.equal(together[1, :1], alone[0]))

    def test_gradient_flows_through_normalize(self):
        features = self.features.clone().requires_grad_(True)
        self.normalizer.normalize(features, self.lengths).square().sum().backward()
        self.assertIsNotNone(features.grad)
        self.assertGreater(features.grad.abs().sum().item(), 0.0)
        self.assertEqual(features.grad[0, 2:].count_nonzero().item(), 0)

    def test_float64_input_preserves_dtype(self):
        features = self.features.double()
        output = self.normalizer.normalize(features, self.lengths)
        self.assertEqual(output.dtype, torch.float64)

    def test_rejects_statistics_with_wrong_channel_count(self):
        stats = AcousticFeatureStats(mean=(0.0,), scale=(1.0,), frame_count=3)
        with self.assertRaisesRegex(ValueError, "channel count"):
            AcousticFeatureNormalizer(stats).normalize(self.features, self.lengths)

    def test_stats_validate_mean_scale_and_count(self):
        for kwargs in (
            {"mean": (), "scale": (), "frame_count": 1},
            {"mean": (0.0,), "scale": (), "frame_count": 1},
            {"mean": (float("nan"),), "scale": (1.0,), "frame_count": 1},
            {"mean": (0.0,), "scale": (0.0,), "frame_count": 1},
            {"mean": (0.0,), "scale": (1.0,), "frame_count": 0},
        ):
            with self.subTest(kwargs=kwargs), self.assertRaises((TypeError, ValueError)):
                AcousticFeatureStats(**kwargs)

    def test_accumulator_and_normalizer_preserve_input_tensors(self):
        before = self.features.clone()
        stats = StreamingAcousticFeatureStats().update(self.features, self.lengths).finalize()
        AcousticFeatureNormalizer(stats).normalize(self.features, self.lengths)
        self.assertTrue(torch.equal(self.features, before))

    def test_normalizer_requires_stats_instance(self):
        with self.assertRaisesRegex(TypeError, "AcousticFeatureStats"):
            AcousticFeatureNormalizer(object())


if __name__ == "__main__":
    unittest.main()
