"""Original CHITRA latent-to-waveform generator prototype."""
from __future__ import annotations
from typing import NamedTuple, Sequence
import torch
from torch import Tensor, nn
from torch.nn import functional as F

class WaveformOutput(NamedTuple):
    samples: Tensor
    lengths: Tensor

class _WaveformResidualBlock(nn.Module):
    def __init__(self, channels: int) -> None:
        super().__init__()
        self.first = nn.Conv1d(channels, channels, kernel_size=3, padding=1)
        self.second = nn.Conv1d(channels, channels, kernel_size=3, padding=1)
    def forward(self, values: Tensor) -> Tensor:
        update = self.first(F.leaky_relu(values, negative_slope=0.2))
        update = self.second(F.leaky_relu(update, negative_slope=0.2))
        return values + update

class ChitraWaveformGenerator(nn.Module):
    """Upsample [B,T,latent_channels] to a bounded waveform tensor.

    Rates are caller-supplied. Sample rate, feature hop and final dimensions
    deliberately remain unfrozen. All parameters are randomly initialized in
    CHITRA source; no external vocoder weights are loaded.
    """
    architecture_component_id = "chitra.waveform-generator"
    architecture_component_version = "0.1.0"
    def __init__(self, *, latent_channels: int, upsample_rates: Sequence[int],
                 initial_channels: int = 128, output_channels: int = 1) -> None:
        super().__init__()
        for name, value in (("latent_channels", latent_channels),
                            ("initial_channels", initial_channels),
                            ("output_channels", output_channels)):
            if isinstance(value, bool) or not isinstance(value, int) or value < 1:
                raise ValueError(f"{name} must be a positive integer.")
        if initial_channels < 16:
            raise ValueError("initial_channels must be >= 16 for the prototype channel schedule.")
        if isinstance(upsample_rates, (str, bytes)) or not isinstance(upsample_rates, Sequence):
            raise TypeError("upsample_rates must be a sequence of integers.")
        rates = tuple(upsample_rates)
        if not rates or any(isinstance(r, bool) or not isinstance(r, int) or r < 2 for r in rates):
            raise ValueError("upsample_rates must contain only integers >= 2.")
        self.latent_channels, self.upsample_rates = latent_channels, rates
        self.input_projection = nn.Conv1d(latent_channels, initial_channels, kernel_size=7, padding=3)
        stages, residuals = [], []
        current = initial_channels
        for i, rate in enumerate(rates):
            next_channels = max(initial_channels // (2 ** (i + 1)), 8)
            stages.append(nn.ConvTranspose1d(
                current, next_channels, kernel_size=2 * rate, stride=rate,
                padding=(rate + 1) // 2, output_padding=rate % 2,
            ))
            residuals.append(_WaveformResidualBlock(next_channels))
            current = next_channels
        self.upsampling_stages = nn.ModuleList(stages)
        self.residual_blocks = nn.ModuleList(residuals)
        self.output_projection = nn.Conv1d(current, output_channels, kernel_size=7, padding=3)
        self._initialize_from_scratch()
    def _initialize_from_scratch(self) -> None:
        for module in self.modules():
            if isinstance(module, (nn.Conv1d, nn.ConvTranspose1d)):
                nn.init.kaiming_normal_(module.weight, a=0.2, nonlinearity="leaky_relu")
                if module.bias is not None: nn.init.zeros_(module.bias)
    @property
    def upsample_factor(self) -> int:
        factor = 1
        for rate in self.upsample_rates: factor *= rate
        return factor
    def forward(self, latents: Tensor, lengths: Tensor) -> WaveformOutput:
        if not isinstance(latents, Tensor) or not isinstance(lengths, Tensor):
            raise TypeError("latents and lengths must be torch.Tensor instances.")
        if latents.ndim != 3 or not latents.is_floating_point():
            raise ValueError("latents must be a floating tensor [batch, audio_time, latent_channels].")
        if latents.shape[0] < 1 or latents.shape[1] < 1 or latents.shape[2] != self.latent_channels:
            raise ValueError("latents batch/time/channel dimensions are invalid.")
        if not torch.isfinite(latents).all().item():
            raise ValueError("latents must contain only finite values.")
        if lengths.dtype != torch.long or lengths.ndim != 1 or lengths.shape[0] != latents.shape[0]:
            raise ValueError("lengths must be an int64 tensor with shape [batch].")
        if lengths.device != latents.device:
            raise ValueError("latents and lengths must be on the same device.")
        if torch.any(lengths < 1).item() or torch.any(lengths > latents.shape[1]).item():
            raise ValueError("Every latent length must be between 1 and audio_time.")
        positions = torch.arange(latents.shape[1], device=latents.device).unsqueeze(0)
        valid = positions < lengths.unsqueeze(1)
        padding = latents.masked_select(~valid.unsqueeze(-1))
        if padding.numel() and torch.count_nonzero(padding).item():
            raise ValueError("Latent positions after each length must be zero-padded.")
        hidden = self.input_projection(latents.transpose(1, 2))
        output_lengths = lengths
        for upsampler, residual in zip(self.upsampling_stages, self.residual_blocks):
            hidden = upsampler(F.leaky_relu(hidden, negative_slope=0.2))
            output_lengths = output_lengths * upsampler.stride[0]
            pos = torch.arange(hidden.shape[-1], device=hidden.device).unsqueeze(0)
            mask = pos < output_lengths.unsqueeze(1)
            hidden = residual(hidden) * mask.unsqueeze(1).to(dtype=hidden.dtype)
        samples = torch.tanh(self.output_projection(F.leaky_relu(hidden, negative_slope=0.2)))
        pos = torch.arange(samples.shape[-1], device=samples.device).unsqueeze(0)
        mask = pos < output_lengths.unsqueeze(1)
        samples = samples * mask.unsqueeze(1).to(dtype=samples.dtype)
        return WaveformOutput(samples, output_lengths)
