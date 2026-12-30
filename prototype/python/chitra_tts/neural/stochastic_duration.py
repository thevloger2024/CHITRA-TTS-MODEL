"""CHITRA-authored conditional stochastic duration distribution."""
from __future__ import annotations

import math
from typing import NamedTuple

import torch
from torch import Tensor, nn
from torch.nn import functional as F

LOG_SCALE_MIN = -5.0
LOG_SCALE_MAX = 2.0


class StochasticDurationOutput(NamedTuple):
    mean_log_duration: Tensor
    log_scale: Tensor
    valid_mask: Tensor


def _validate_lengths(lengths: Tensor, batch: int, time: int, device: torch.device) -> None:
    if not isinstance(lengths, Tensor):
        raise TypeError("text_lengths must be a tensor.")
    if lengths.dtype != torch.long or lengths.ndim != 1 or lengths.shape[0] != batch:
        raise ValueError("text_lengths must be int64 with shape [batch].")
    if lengths.device != device:
        raise ValueError("text_lengths and hidden states must share a device.")
    if torch.any(lengths < 1).item() or torch.any(lengths > time).item():
        raise ValueError("Every text length must be in [1, text_time].")


def _mask_from_lengths(lengths: Tensor, time: int) -> Tensor:
    return torch.arange(time, device=lengths.device).unsqueeze(0) < lengths.unsqueeze(1)


def _validate_output(output: StochasticDurationOutput, text_lengths: Tensor) -> Tensor:
    if not isinstance(output, StochasticDurationOutput):
        raise TypeError("output must be StochasticDurationOutput.")
    mean, log_scale, mask = output
    if not isinstance(mean, Tensor) or not isinstance(log_scale, Tensor) or not isinstance(mask, Tensor):
        raise TypeError("Distribution values must be tensors.")
    if mean.ndim != 2 or not mean.is_floating_point():
        raise ValueError("mean_log_duration must be floating [batch, text_time].")
    if log_scale.shape != mean.shape or log_scale.dtype != mean.dtype:
        raise ValueError("log_scale must match the mean shape and dtype.")
    if mask.shape != mean.shape or mask.dtype != torch.bool:
        raise ValueError("valid_mask must be boolean and match the parameter shape.")
    if log_scale.device != mean.device or mask.device != mean.device:
        raise ValueError("Distribution tensors must share a device.")
    batch, time = mean.shape
    if batch < 1 or time < 1:
        raise ValueError("Distribution dimensions must be non-empty.")
    _validate_lengths(text_lengths, batch, time, mean.device)
    expected = _mask_from_lengths(text_lengths, time)
    if not torch.equal(mask, expected):
        raise ValueError("valid_mask does not match text_lengths.")
    if not torch.isfinite(mean).all().item() or not torch.isfinite(log_scale).all().item():
        raise ValueError("Distribution parameters must be finite.")
    valid_scales = log_scale.masked_select(expected)
    if torch.any(valid_scales < LOG_SCALE_MIN).item() or torch.any(valid_scales > LOG_SCALE_MAX).item():
        raise ValueError("Valid log_scale values are outside supported bounds.")
    if torch.count_nonzero(mean.masked_select(~expected)).item():
        raise ValueError("Padded mean_log_duration values must be zero.")
    if torch.count_nonzero(log_scale.masked_select(~expected)).item():
        raise ValueError("Padded log_scale values must be zero.")
    return expected


class _MaskedResidualBlock(nn.Module):
    def __init__(self, channels: int, kernel_size: int, dropout: float) -> None:
        super().__init__()
        padding = kernel_size // 2
        self.conv1 = nn.Conv1d(channels, channels, kernel_size, padding=padding)
        self.norm1 = nn.LayerNorm(channels)
        self.conv2 = nn.Conv1d(channels, channels, kernel_size, padding=padding)
        self.norm2 = nn.LayerNorm(channels)
        self.dropout = nn.Dropout(dropout)

    def forward(self, x: Tensor, mask: Tensor) -> Tensor:
        y = self.conv1(F.relu(x)) * mask
        y = self.norm1(y.transpose(1, 2)).transpose(1, 2) * mask
        y = self.dropout(F.relu(y)) * mask
        y = self.conv2(y) * mask
        y = self.norm2(y.transpose(1, 2)).transpose(1, 2) * mask
        return (x + y) * mask


class StochasticDurationModel(nn.Module):
    """Predict a diagonal Gaussian over log1p token frame durations."""

    architecture_component_id = "chitra.stochastic-duration"
    architecture_component_version = "0.1.0"

    def __init__(
        self,
        *,
        hidden_channels: int,
        filter_channels: int = 128,
        num_layers: int = 2,
        kernel_size: int = 3,
        dropout: float = 0.1,
    ) -> None:
        super().__init__()
        for name, value in (
            ("hidden_channels", hidden_channels),
            ("filter_channels", filter_channels),
            ("num_layers", num_layers),
            ("kernel_size", kernel_size),
        ):
            if isinstance(value, bool) or not isinstance(value, int) or value < 1:
                raise ValueError(f"{name} must be a positive integer.")
        if kernel_size % 2 == 0:
            raise ValueError("kernel_size must be odd.")
        if isinstance(dropout, bool) or not isinstance(dropout, (int, float)):
            raise TypeError("dropout must be a finite number in [0, 1).")
        if not math.isfinite(float(dropout)) or not 0.0 <= float(dropout) < 1.0:
            raise ValueError("dropout must be a finite number in [0, 1).")

        self.hidden_channels = hidden_channels
        self.input_projection = nn.Conv1d(hidden_channels, filter_channels, 1)
        self.blocks = nn.ModuleList(
            _MaskedResidualBlock(filter_channels, kernel_size, float(dropout))
            for _ in range(num_layers)
        )
        self.output_projection = nn.Conv1d(filter_channels, 2, 1)
        self._initialize_from_scratch()

    def _initialize_from_scratch(self) -> None:
        for module in self.modules():
            if isinstance(module, nn.Conv1d):
                nn.init.kaiming_normal_(module.weight, nonlinearity="relu")
                if module.bias is not None:
                    nn.init.zeros_(module.bias)
            elif isinstance(module, nn.LayerNorm):
                nn.init.ones_(module.weight)
                nn.init.zeros_(module.bias)

    def forward(self, hidden_states: Tensor, text_lengths: Tensor) -> StochasticDurationOutput:
        if not isinstance(hidden_states, Tensor):
            raise TypeError("hidden_states must be a tensor.")
        if hidden_states.ndim != 3 or not hidden_states.is_floating_point():
            raise ValueError("hidden_states must be floating [batch, text_time, channels].")
        batch, time, channels = hidden_states.shape
        if batch < 1 or time < 1 or channels != self.hidden_channels:
            raise ValueError("hidden_states dimensions do not match model configuration.")
        _validate_lengths(text_lengths, batch, time, hidden_states.device)
        if not torch.isfinite(hidden_states).all().item():
            raise ValueError("hidden_states must be finite.")

        valid = _mask_from_lengths(text_lengths, time)
        padding = hidden_states.masked_select(~valid.unsqueeze(-1))
        if padding.numel() and torch.count_nonzero(padding).item():
            raise ValueError("Padded hidden states must be zero.")

        mask = valid.unsqueeze(1).to(dtype=hidden_states.dtype)
        x = self.input_projection(hidden_states.transpose(1, 2)) * mask
        for block in self.blocks:
            x = block(x, mask)
        params = self.output_projection(F.relu(x)).transpose(1, 2)
        mean, raw_log_scale = params.unbind(dim=-1)
        mean = mean * valid.to(dtype=mean.dtype)
        log_scale = raw_log_scale.clamp(LOG_SCALE_MIN, LOG_SCALE_MAX)
        log_scale = log_scale * valid.to(dtype=log_scale.dtype)
        return StochasticDurationOutput(mean, log_scale, valid)


def stochastic_duration_nll(
    output: StochasticDurationOutput,
    target_durations: Tensor,
    text_lengths: Tensor,
) -> Tensor:
    """Gaussian NLL on log1p(integer frame counts), excluding padding.

    This is a continuous objective in transformed duration space, not an exact
    discrete probability mass over integer frame counts.
    """
    valid = _validate_output(output, text_lengths)
    if not isinstance(target_durations, Tensor):
        raise TypeError("target_durations must be a tensor.")
    if target_durations.shape != output.mean_log_duration.shape:
        raise ValueError("target_durations must match [batch, text_time].")
    if not (
        target_durations.is_floating_point()
        or target_durations.dtype in (torch.int32, torch.int64)
    ):
        raise TypeError("target_durations must be integer or floating point.")
    if target_durations.device != output.mean_log_duration.device:
        raise ValueError("Targets and distribution parameters must share a device.")
    if target_durations.is_floating_point():
        if not torch.isfinite(target_durations).all().item():
            raise ValueError("target_durations must be finite.")
        if torch.any(target_durations != target_durations.round()).item():
            raise ValueError("target_durations must contain whole frame counts.")
    if torch.any(target_durations < 0).item():
        raise ValueError("target_durations must be non-negative.")
    if torch.any(target_durations.masked_select(valid) < 1).item():
        raise ValueError("Every valid token needs a positive target duration.")
    if torch.count_nonzero(target_durations.masked_select(~valid)).item():
        raise ValueError("Padded target durations must be zero.")

    target_log = torch.log1p(target_durations.to(dtype=output.mean_log_duration.dtype))
    standardized = (target_log - output.mean_log_duration) * torch.exp(-output.log_scale)
    per_token = (
        0.5 * standardized.square()
        + output.log_scale
        + 0.5 * math.log(2.0 * math.pi)
    )
    return per_token.masked_select(valid).mean()


def sample_integer_durations(
    output: StochasticDurationOutput,
    text_lengths: Tensor,
    *,
    generator: torch.Generator | None = None,
    temperature: float = 1.0,
    max_duration: int = 1000,
) -> Tensor:
    """Sample positive bounded integer frame counts; padded tokens remain zero.

    A zero temperature returns the conditional mean path without random noise.
    The upper bound is applied in log space before expm1 to prevent overflow.
    """
    valid = _validate_output(output, text_lengths)
    if isinstance(temperature, bool) or not isinstance(temperature, (int, float)):
        raise TypeError("temperature must be a finite non-negative number.")
    if not math.isfinite(float(temperature)) or float(temperature) < 0.0:
        raise ValueError("temperature must be a finite non-negative number.")
    if isinstance(max_duration, bool) or not isinstance(max_duration, int) or max_duration < 1:
        raise ValueError("max_duration must be a positive integer.")
    if generator is not None:
        if not isinstance(generator, torch.Generator):
            raise TypeError("generator must be a torch.Generator or None.")
        gen_dev = generator.device
        dist_dev = output.mean_log_duration.device
        if gen_dev.type != dist_dev.type or (
            gen_dev.index is not None and dist_dev.index is not None and gen_dev.index != dist_dev.index
        ):
            raise ValueError("generator and distribution must share a device.")

    mean = output.mean_log_duration
    if float(temperature) == 0.0:
        sampled_log = mean
    else:
        noise = torch.randn(
            mean.shape,
            dtype=mean.dtype,
            device=mean.device,
            generator=generator,
        )
        sampled_log = mean + float(temperature) * torch.exp(output.log_scale) * noise

    upper = math.log1p(max_duration)
    safe_log = sampled_log.clamp(min=0.0, max=upper)
    frames = torch.expm1(safe_log).round().clamp(min=1, max=max_duration).to(torch.long)
    return frames * valid.to(dtype=torch.long)
