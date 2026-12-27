from __future__ import annotations

import unittest

try:
    import torch
except ModuleNotFoundError as exc:
    if exc.name != "torch":
        raise
    raise unittest.SkipTest("Run the dedicated optional CPU PyTorch neural test workflow.") from exc

from chitra_tts.neural.acoustic_frontend import AcousticFrontendConfig, ConfigurableLogMelFrontend


def make_config(**overrides):
    values = dict(
        sample_rate_hz=8000, n_fft=16, hop_length=4, win_length=16,
        n_mels=4, f_min_hz=0.0, f_max_hz=4000.0,
        mel_scale="slaney", mel_norm="slaney", power=2.0,
        center=True, pad_mode="constant", log_floor=1e-5,
    )
    values.update(overrides)
    return AcousticFrontendConfig(**values)


class ConfigurableLogMelFrontendTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(20261227)
        self.frontend = ConfigurableLogMelFrontend(make_config())

    def test_variable_length_waveforms_return_features_lengths_and_masks(self):
        wave = torch.zeros(2, 40)
        wave[0] = torch.randn(40)
        wave[1, :32] = torch.randn(32)
        result = self.frontend(wave, torch.tensor([40, 32]))
        self.assertEqual(tuple(result.features.shape), (2, 11, 4))
        self.assertEqual(result.lengths.tolist(), [11, 9])
        self.assertEqual(result.valid_mask.dtype, torch.bool)
        self.assertTrue(torch.equal(result.valid_mask.sum(1), result.lengths))
        self.assertEqual(result.features[1, 9:].count_nonzero().item(), 0)
        self.assertTrue(torch.isfinite(result.features).all())

    def test_padding_invariance_matches_independent_short_waveform(self):
        short = torch.randn(32)
        long = torch.randn(40)
        together = torch.zeros(2, 40)
        together[0] = long
        together[1, :32] = short
        batch = self.frontend(together, torch.tensor([40, 32]))
        alone = self.frontend(short.unsqueeze(0), torch.tensor([32]))
        self.assertTrue(torch.allclose(batch.features[1, :9], alone.features[0], atol=1e-6, rtol=1e-6))

    def test_center_false_frame_count_is_explicit(self):
        frontend = ConfigurableLogMelFrontend(make_config(center=False))
        out = frontend(torch.randn(1, 35), torch.tensor([35]))
        self.assertEqual(out.lengths.tolist(), [5])
        self.assertEqual(tuple(out.features.shape), (1, 5, 4))

    def test_float64_input_keeps_float64_output(self):
        out = self.frontend(torch.randn(1, 32, dtype=torch.float64), torch.tensor([32]))
        self.assertEqual(out.features.dtype, torch.float64)
        self.assertTrue(torch.isfinite(out.features).all())

    def test_htk_scale_and_unnormalized_filters_are_supported(self):
        frontend = ConfigurableLogMelFrontend(make_config(mel_scale="htk", mel_norm="none"))
        self.assertEqual(tuple(frontend(torch.randn(1, 40), torch.tensor([40])).features.shape), (1, 11, 4))

    def test_output_is_deterministic(self):
        wave = torch.randn(1, 40)
        self.assertTrue(torch.equal(self.frontend(wave, torch.tensor([40])).features, self.frontend(wave, torch.tensor([40])).features))

    def test_gradient_flows_to_waveform(self):
        wave = torch.randn(1, 40, requires_grad=True)
        self.frontend(wave, torch.tensor([40])).features.square().mean().backward()
        self.assertIsNotNone(wave.grad)
        self.assertTrue(torch.isfinite(wave.grad).all())
        self.assertGreater(wave.grad.abs().sum().item(), 0.0)

    def test_nonzero_waveform_padding_is_rejected(self):
        wave = torch.zeros(1, 40)
        wave[0, 35:] = 0.1
        with self.assertRaisesRegex(ValueError, "padding.*zero"):
            self.frontend(wave, torch.tensor([35]))

    def test_non_finite_waveform_is_rejected(self):
        wave = torch.randn(1, 32)
        wave[0, 4] = float("nan")
        with self.assertRaisesRegex(ValueError, "finite"):
            self.frontend(wave, torch.tensor([32]))

    def test_rejects_stereo_or_rank_mismatch(self):
        with self.assertRaisesRegex(ValueError, "mono shape"):
            self.frontend(torch.randn(1, 2, 32), torch.tensor([32]))
        with self.assertRaisesRegex(ValueError, "mono shape"):
            self.frontend(torch.randn(32), torch.tensor([32]))

    def test_rejects_integer_and_unsupported_float_dtypes(self):
        with self.assertRaisesRegex(TypeError, "float32 or float64"):
            self.frontend(torch.ones(1, 32, dtype=torch.long), torch.tensor([32]))
        with self.assertRaisesRegex(TypeError, "float32 or float64"):
            self.frontend(torch.ones(1, 32, dtype=torch.float16), torch.tensor([32]))

    def test_rejects_invalid_lengths(self):
        with self.assertRaisesRegex(ValueError, "int64"):
            self.frontend(torch.randn(1, 32), torch.tensor([32], dtype=torch.int32))
        with self.assertRaisesRegex(ValueError, "between 1"):
            self.frontend(torch.randn(1, 32), torch.tensor([0]))
        with self.assertRaisesRegex(ValueError, "between 1"):
            self.frontend(torch.randn(1, 32), torch.tensor([33]))
        with self.assertRaisesRegex(ValueError, "batch size"):
            self.frontend(torch.randn(2, 32), torch.tensor([32]))

    def test_rejects_center_false_signal_shorter_than_fft(self):
        frontend = ConfigurableLogMelFrontend(make_config(center=False))
        with self.assertRaisesRegex(ValueError, "at least n_fft"):
            frontend(torch.randn(1, 12), torch.tensor([12]))

    def test_reflect_padding_rejects_too_short_signal(self):
        frontend = ConfigurableLogMelFrontend(make_config(pad_mode="reflect"))
        with self.assertRaisesRegex(ValueError, "longer than n_fft // 2"):
            frontend(torch.randn(1, 8), torch.tensor([8]))

    def test_rejects_unresolvable_mel_filterbank(self):
        with self.assertRaisesRegex(ValueError, "cannot resolve every mel filter"):
            ConfigurableLogMelFrontend(make_config(n_fft=8, win_length=8, n_mels=128))

    def test_config_rejects_invalid_sample_rate_nyquist_and_window(self):
        with self.assertRaisesRegex(ValueError, "sample_rate_hz"):
            make_config(sample_rate_hz=0)
        with self.assertRaisesRegex(ValueError, "Nyquist"):
            make_config(f_max_hz=4001.0)
        with self.assertRaisesRegex(ValueError, "win_length"):
            make_config(n_fft=16, win_length=17)

    def test_config_rejects_bad_mel_and_padding_modes(self):
        with self.assertRaisesRegex(ValueError, "mel_scale"):
            make_config(mel_scale="other")
        with self.assertRaisesRegex(ValueError, "mel_norm"):
            make_config(mel_norm="other")
        with self.assertRaisesRegex(ValueError, "pad_mode"):
            make_config(pad_mode="wrap")

    def test_rejects_inconsistent_module_configuration_type(self):
        with self.assertRaisesRegex(TypeError, "AcousticFrontendConfig"):
            ConfigurableLogMelFrontend(object())


if __name__ == "__main__":
    unittest.main()
