"""CHITRA-authored multi-scale temporal waveform discriminator primitives."""
from __future__ import annotations

from typing import NamedTuple, Sequence

import torch
from torch import Tensor, nn
from torch.nn import functional as F


class ScaleDiscriminatorOutput(NamedTuple):
    """Logits and intermediate activations for one temporal scale."""

    logits: Tensor
    feature_maps: tuple[Tensor, ...]
    feature_lengths: tuple[Tensor, ...]
    lengths: Tensor


class MultiScaleDiscriminatorOutput(NamedTuple):
    """Outputs from each independently parameterized temporal scale."""

    scales: tuple[ScaleDiscriminatorOutput, ...]


def _validate_lengths(lengths: Tensor, *, batch: int, time: int, device: torch.device) -> None:
    if not isinstance(lengths, Tensor):
        raise TypeError("lengths must be a torch.Tensor.")
    if lengths.dtype != torch.long or lengths.ndim != 1 or lengths.shape[0] != batch:
        raise ValueError("lengths must be an int64 tensor with shape [batch].")
    if lengths.device != device:
        raise ValueError("lengths and waveforms must be on the same device.")
    if torch.any(lengths < 1).item() or torch.any(lengths > time).item():
        raise ValueError(f"Every length must be between 1 and {time}.")


def _sequence_mask(lengths: Tensor, time_steps: int) -> Tensor:
    positions = torch.arange(time_steps, device=lengths.device).unsqueeze(0)
    return positions < lengths.unsqueeze(1)


def _conv_output_lengths(
    lengths: Tensor,
    *,
    kernel_size: int,
    stride: int,
    padding: int,
    dilation: int = 1,
) -> Tensor:
    numerator = lengths + 2 * padding - dilation * (kernel_size - 1) - 1
    return torch.div(numerator, stride, rounding_mode="floor").add(1).clamp_min(1)


def _mask_time(values: Tensor, lengths: Tensor) -> Tensor:
    mask = _sequence_mask(lengths, values.shape[-1]).unsqueeze(1)
    return values * mask.to(dtype=values.dtype)


def _pool_waveform(values: Tensor, lengths: Tensor, factor: int) -> tuple[Tensor, Tensor]:
    if factor == 1:
        return _mask_time(values, lengths), lengths

    # Explicitly pad the batch width to a full pooling window. Every item has
    # zero-padded samples after its own valid length, so its final partial bin
    # has identical arithmetic whether run alone or in a longer batch.
    width = values.shape[-1]
    padded_width = ((width + factor - 1) // factor) * factor
    masked = _mask_time(values, lengths)
    if padded_width > width:
        masked = F.pad(masked, (0, padded_width - width))
    pooled = F.avg_pool1d(masked, kernel_size=factor, stride=factor, ceil_mode=False)
    pooled_lengths = torch.div(lengths + factor - 1, factor, rounding_mode="floor")
    return _mask_time(pooled, pooled_lengths), pooled_lengths


class _TemporalPatchCritic(nn.Module):
    def __init__(
        self,
        *,
        input_channels: int,
        channels: Sequence[int],
        kernel_size: int,
    ) -> None:
        super().__init__()
        layers: list[nn.Conv1d] = []
        current_channels = input_channels
        for output_channels in channels:
            layers.append(
                nn.Conv1d(
                    current_channels,
                    output_channels,
                    kernel_size=kernel_size,
                    stride=2,
                    padding=kernel_size // 2,
                )
            )
            current_channels = output_channels
        self.layers = nn.ModuleList(layers)
        self.output_projection = nn.Conv1d(current_channels, 1, kernel_size=3, stride=1, padding=1)
        self._initialize_from_scratch()

    def _initialize_from_scratch(self) -> None:
        for module in self.modules():
            if isinstance(module, nn.Conv1d):
                nn.init.kaiming_normal_(module.weight, a=0.2, nonlinearity="leaky_relu")
                if module.bias is not None:
                    nn.init.zeros_(module.bias)

    def forward(self, waveform: Tensor, lengths: Tensor) -> ScaleDiscriminatorOutput:
        features: list[Tensor] = []
        feature_lengths: list[Tensor] = []
        values = _mask_time(waveform, lengths)
        current_lengths = lengths
        for layer in self.layers:
            values = layer(F.leaky_relu(values, negative_slope=0.2))
            current_lengths = _conv_output_lengths(
                current_lengths,
                kernel_size=layer.kernel_size[0],
                stride=layer.stride[0],
                padding=layer.padding[0],
                dilation=layer.dilation[0],
            )
            values = _mask_time(values, current_lengths)
            features.append(values)
            feature_lengths.append(current_lengths)

        logits = self.output_projection(F.leaky_relu(values, negative_slope=0.2))
        output_lengths = _conv_output_lengths(
            current_lengths,
            kernel_size=self.output_projection.kernel_size[0],
            stride=self.output_projection.stride[0],
            padding=self.output_projection.padding[0],
            dilation=self.output_projection.dilation[0],
        )
        logits = _mask_time(logits, output_lengths)
        return ScaleDiscriminatorOutput(logits, tuple(features), tuple(feature_lengths), output_lengths)


class MultiScaleWaveformDiscriminator(nn.Module):
    """Independent CHITRA temporal patch critics over caller-selected scales.

    Input waveforms use [batch, channels, samples] and zero right-padding.
    Each scale owns its own randomly initialized convolutional critic. This is
    an original CHITRA baseline, not a port of an upstream TTS discriminator.
    """

    architecture_component_id = "chitra.multi-scale-waveform-discriminator"
    architecture_component_version = "0.1.0"

    def __init__(
        self,
        *,
        input_channels: int = 1,
        scales: Sequence[int] = (1, 2, 4),
        channels: Sequence[int] = (32, 64, 128),
        kernel_size: int = 7,
    ) -> None:
        super().__init__()
        if isinstance(input_channels, bool) or not isinstance(input_channels, int) or input_channels < 1:
            raise ValueError("input_channels must be a positive integer.")
        if isinstance(kernel_size, bool) or not isinstance(kernel_size, int) or kernel_size < 3 or kernel_size % 2 == 0:
            raise ValueError("kernel_size must be an odd integer >= 3.")
        if isinstance(scales, (str, bytes)) or not isinstance(scales, Sequence):
            raise TypeError("scales must be a sequence of positive integers.")
        scale_values = tuple(scales)
        if not scale_values or any(isinstance(v, bool) or not isinstance(v, int) or v < 1 for v in scale_values):
            raise ValueError("scales must contain positive integers.")
        if len(set(scale_values)) != len(scale_values):
            raise ValueError("scales must be unique.")
        if isinstance(channels, (str, bytes)) or not isinstance(channels, Sequence):
            raise TypeError("channels must be a sequence of positive integers.")
        channel_values = tuple(channels)
        if not channel_values or any(isinstance(v, bool) or not isinstance(v, int) or v < 1 for v in channel_values):
            raise ValueError("channels must contain positive integers.")

        self.input_channels = input_channels
        self.scales = scale_values
        self.critics = nn.ModuleList(
            _TemporalPatchCritic(
                input_channels=input_channels,
                channels=channel_values,
                kernel_size=kernel_size,
            )
            for _ in scale_values
        )

    def forward(self, waveforms: Tensor, lengths: Tensor) -> MultiScaleDiscriminatorOutput:
        if not isinstance(waveforms, Tensor) or not isinstance(lengths, Tensor):
            raise TypeError("waveforms and lengths must be torch.Tensor instances.")
        if waveforms.ndim != 3 or not waveforms.is_floating_point():
            raise ValueError("waveforms must be a floating tensor [batch, channels, samples].")
        batch, channels, time_steps = waveforms.shape
        if batch < 1 or time_steps < 1 or channels != self.input_channels:
            raise ValueError("waveforms batch/channel/sample dimensions are invalid.")
        if not torch.isfinite(waveforms).all().item():
            raise ValueError("waveforms must contain only finite values.")
        _validate_lengths(lengths, batch=batch, time=time_steps, device=waveforms.device)
        valid = _sequence_mask(lengths, time_steps).unsqueeze(1)
        padding = waveforms.masked_select(~valid.expand_as(waveforms))
        if padding.numel() and torch.count_nonzero(padding).item():
            raise ValueError("Waveform samples after each valid length must be zero-padded.")

        outputs: list[ScaleDiscriminatorOutput] = []
        for factor, critic in zip(self.scales, self.critics):
            scaled_waveforms, scaled_lengths = _pool_waveform(waveforms, lengths, factor)
            outputs.append(critic(scaled_waveforms, scaled_lengths))
        return MultiScaleDiscriminatorOutput(tuple(outputs))
