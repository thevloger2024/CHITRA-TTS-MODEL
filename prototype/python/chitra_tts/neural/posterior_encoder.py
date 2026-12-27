"""CHITRA-authored audio posterior encoder for the VITS-inspired prototype."""
from __future__ import annotations
import math
from typing import NamedTuple
import torch
from torch import Tensor, nn
from torch.nn import functional as F

class PosteriorEncoderOutput(NamedTuple):
    hidden_states: Tensor
    posterior_mean: Tensor
    posterior_log_scale: Tensor
    latent: Tensor
    valid_mask: Tensor

class _TemporalResidualBlock(nn.Module):
    def __init__(self, channels: int, kernel_size: int, dropout: float) -> None:
        super().__init__()
        self.convolution = nn.Conv1d(channels, channels, kernel_size, padding=kernel_size // 2)
        self.normalization = nn.LayerNorm(channels)
        self.dropout = nn.Dropout(dropout)
    def forward(self, values: Tensor, valid_mask: Tensor) -> Tensor:
        update = self.convolution(values.transpose(1, 2)).transpose(1, 2)
        update = self.dropout(F.gelu(update))
        values = self.normalization(values + update)
        return values.masked_fill(~valid_mask.unsqueeze(-1), 0.0)

def _positive_integer(name: str, value: int) -> None:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{name} must be a positive integer.")

class AudioPosteriorEncoder(nn.Module):
    """Encode caller-supplied acoustic features [B,T,C] into a Gaussian posterior.

    Feature extraction, sample rate, FFT/mel settings and frame hop are external
    and deliberately not frozen by this component.
    """
    architecture_component_id = "chitra.audio-posterior-encoder"
    architecture_component_version = "0.1.0"
    def __init__(self, *, feature_channels: int, hidden_channels: int = 128,
                 latent_channels: int = 128, num_layers: int = 4,
                 kernel_size: int = 5, dropout: float = 0.1,
                 log_scale_min: float = -7.0, log_scale_max: float = 2.0) -> None:
        super().__init__()
        for name, value in (("feature_channels", feature_channels),
                            ("hidden_channels", hidden_channels),
                            ("latent_channels", latent_channels),
                            ("num_layers", num_layers), ("kernel_size", kernel_size)):
            _positive_integer(name, value)
        if kernel_size % 2 == 0:
            raise ValueError("kernel_size must be odd to preserve audio time length.")
        if isinstance(dropout, bool) or not isinstance(dropout, (int, float)):
            raise TypeError("dropout must be a finite number in [0, 1).")
        if not math.isfinite(float(dropout)) or not 0.0 <= float(dropout) < 1.0:
            raise ValueError("dropout must be a finite number in [0, 1).")
        for name, value in (("log_scale_min", log_scale_min), ("log_scale_max", log_scale_max)):
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)):
                raise ValueError(f"{name} must be a finite number.")
        if log_scale_min >= log_scale_max:
            raise ValueError("log_scale_min must be smaller than log_scale_max.")
        self.feature_channels = feature_channels
        self.log_scale_min, self.log_scale_max = float(log_scale_min), float(log_scale_max)
        self.input_projection = nn.Linear(feature_channels, hidden_channels)
        self.blocks = nn.ModuleList([_TemporalResidualBlock(hidden_channels, kernel_size, float(dropout)) for _ in range(num_layers)])
        self.final_norm = nn.LayerNorm(hidden_channels)
        self.posterior_projection = nn.Linear(hidden_channels, 2 * latent_channels)
        self._initialize_from_scratch()
    def _initialize_from_scratch(self) -> None:
        for module in self.modules():
            if isinstance(module, nn.Linear):
                nn.init.xavier_uniform_(module.weight)
                if module.bias is not None: nn.init.zeros_(module.bias)
            elif isinstance(module, nn.Conv1d):
                nn.init.kaiming_normal_(module.weight, a=0.2, nonlinearity="leaky_relu")
                if module.bias is not None: nn.init.zeros_(module.bias)
            elif isinstance(module, nn.LayerNorm):
                nn.init.ones_(module.weight); nn.init.zeros_(module.bias)
    def _validate_inputs(self, audio_features: Tensor, lengths: Tensor) -> Tensor:
        if not isinstance(audio_features, Tensor) or not isinstance(lengths, Tensor):
            raise TypeError("audio_features and lengths must be torch.Tensor instances.")
        if audio_features.ndim != 3:
            raise ValueError("audio_features must have shape [batch, audio_time, feature_channels].")
        if not audio_features.is_floating_point():
            raise TypeError("audio_features must use a floating-point dtype.")
        if audio_features.shape[0] < 1 or audio_features.shape[1] < 1:
            raise ValueError("audio_features must have non-empty batch and time dimensions.")
        if audio_features.shape[2] != self.feature_channels:
            raise ValueError("audio_features channel count does not match feature_channels.")
        if lengths.dtype != torch.long or lengths.ndim != 1 or lengths.shape[0] != audio_features.shape[0]:
            raise ValueError("lengths must be an int64 tensor with shape [batch].")
        if lengths.device != audio_features.device:
            raise ValueError("audio_features and lengths must be on the same device.")
        if torch.any(lengths < 1).item() or torch.any(lengths > audio_features.shape[1]).item():
            raise ValueError("Every length must be between 1 and audio_time.")
        if not torch.isfinite(audio_features).all().item():
            raise ValueError("audio_features must contain only finite values.")
        positions = torch.arange(audio_features.shape[1], device=audio_features.device).unsqueeze(0)
        valid_mask = positions < lengths.unsqueeze(1)
        padding = audio_features.masked_select(~valid_mask.unsqueeze(-1))
        if padding.numel() and torch.count_nonzero(padding).item():
            raise ValueError("Audio feature positions after each length must be zero-padded.")
        return valid_mask
    def forward(self, audio_features: Tensor, lengths: Tensor, *, sample: bool = True,
                generator: torch.Generator | None = None) -> PosteriorEncoderOutput:
        if not isinstance(sample, bool): raise TypeError("sample must be a bool.")
        valid_mask = self._validate_inputs(audio_features, lengths)
        hidden = self.input_projection(audio_features).masked_fill(~valid_mask.unsqueeze(-1), 0.0)
        for block in self.blocks: hidden = block(hidden, valid_mask)
        hidden = self.final_norm(hidden).masked_fill(~valid_mask.unsqueeze(-1), 0.0)
        posterior_mean, posterior_log_scale = self.posterior_projection(hidden).chunk(2, dim=-1)
        posterior_log_scale = posterior_log_scale.clamp(min=self.log_scale_min, max=self.log_scale_max)
        posterior_mean = posterior_mean.masked_fill(~valid_mask.unsqueeze(-1), 0.0)
        posterior_log_scale = posterior_log_scale.masked_fill(~valid_mask.unsqueeze(-1), 0.0)
        if sample:
            noise = torch.randn(posterior_mean.shape, dtype=posterior_mean.dtype,
                                device=posterior_mean.device, generator=generator)
            latent = posterior_mean + noise * posterior_log_scale.exp()
        else: latent = posterior_mean
        latent = latent.masked_fill(~valid_mask.unsqueeze(-1), 0.0)
        return PosteriorEncoderOutput(hidden, posterior_mean, posterior_log_scale, latent, valid_mask)
