"""CHITRA-owned deterministic token-duration prediction primitives."""
from __future__ import annotations

import math
from typing import NamedTuple

import torch
from torch import Tensor, nn
from torch.nn import functional as F


class DurationPredictorOutput(NamedTuple):
    """Predicted log1p frame durations and the corresponding valid-token mask."""

    log_durations: Tensor
    valid_mask: Tensor


def _validate_lengths(
    lengths: Tensor,
    *,
    batch_size: int,
    time_steps: int,
    device: torch.device,
    name: str,
) -> None:
    if not isinstance(lengths, Tensor):
        raise TypeError(f"{name} must be a torch.Tensor.")
    if lengths.dtype != torch.long or lengths.ndim != 1 or lengths.shape[0] != batch_size:
        raise ValueError(f"{name} must be an int64 tensor with shape [batch].")
    if lengths.device != device:
        raise ValueError(f"{name} and model inputs must be on the same device.")
    if torch.any(lengths < 1).item() or torch.any(lengths > time_steps).item():
        raise ValueError(f"Every {name} entry must be between 1 and {time_steps}.")


def _valid_mask(lengths: Tensor, time_steps: int) -> Tensor:
    positions = torch.arange(time_steps, device=lengths.device).unsqueeze(0)
    return positions < lengths.unsqueeze(1)


def durations_from_alignment(
    alignment: Tensor,
    text_lengths: Tensor,
    audio_lengths: Tensor,
) -> Tensor:
    """Count audio frames assigned to each text unit by a monotonic one-hot path.

    The returned tensor is int64 [batch, text_time]. Padded text positions are
    zero. Every valid audio frame must be assigned exactly once, every valid
    text unit must receive at least one frame, and assignments must be ordered.
    """
    if not isinstance(alignment, Tensor):
        raise TypeError("alignment must be a torch.Tensor.")
    if alignment.ndim != 3 or not alignment.is_floating_point():
        raise ValueError("alignment must be a floating tensor [batch, text_time, audio_time].")

    batch_size, text_time, audio_time = alignment.shape
    if batch_size < 1 or text_time < 1 or audio_time < 1:
        raise ValueError("alignment batch, text and audio dimensions must be non-empty.")
    _validate_lengths(
        text_lengths,
        batch_size=batch_size,
        time_steps=text_time,
        device=alignment.device,
        name="text_lengths",
    )
    _validate_lengths(
        audio_lengths,
        batch_size=batch_size,
        time_steps=audio_time,
        device=alignment.device,
        name="audio_lengths",
    )
    if torch.any(audio_lengths < text_lengths).item():
        raise ValueError("audio_lengths must be >= text_lengths.")

    if not torch.isfinite(alignment).all().item():
        raise ValueError("alignment must contain only finite values.")
    is_binary = (alignment == 0) | (alignment == 1)
    if not torch.all(is_binary).item():
        raise ValueError("alignment must be a binary one-hot path.")

    durations = torch.zeros((batch_size, text_time), dtype=torch.long, device=alignment.device)
    for batch_index in range(batch_size):
        text_length = int(text_lengths[batch_index].item())
        audio_length = int(audio_lengths[batch_index].item())
        valid_path = alignment[batch_index, :text_length, :audio_length]

        frame_assignments = valid_path.sum(dim=0)
        if not torch.equal(frame_assignments, torch.ones_like(frame_assignments)):
            raise ValueError("Every valid audio frame must have exactly one text assignment.")

        token_durations = valid_path.sum(dim=1).to(dtype=torch.long)
        if torch.any(token_durations < 1).item():
            raise ValueError("Every valid text unit must receive at least one audio frame.")

        assigned_tokens = valid_path.argmax(dim=0)
        if assigned_tokens[0].item() != 0 or assigned_tokens[-1].item() != text_length - 1:
            raise ValueError("A valid monotonic path must start and end on the boundary text units.")
        if torch.any(assigned_tokens[1:] < assigned_tokens[:-1]).item():
            raise ValueError("Text assignments must be monotonic.")

        if torch.count_nonzero(alignment[batch_index, text_length:, :]).item():
            raise ValueError("Padded text positions in alignment must be zero.")
        if torch.count_nonzero(alignment[batch_index, :, audio_length:]).item():
            raise ValueError("Padded audio positions in alignment must be zero.")

        durations[batch_index, :text_length] = token_durations

    return durations


class _DurationResidualBlock(nn.Module):
    def __init__(self, channels: int, kernel_size: int, dropout: float) -> None:
        super().__init__()
        padding = kernel_size // 2
        self.first = nn.Conv1d(channels, channels, kernel_size, padding=padding)
        self.first_norm = nn.LayerNorm(channels)
        self.second = nn.Conv1d(channels, channels, kernel_size, padding=padding)
        self.second_norm = nn.LayerNorm(channels)
        self.dropout = nn.Dropout(dropout)

    def forward(self, values: Tensor, mask: Tensor) -> Tensor:
        # Re-mask after every biased convolution and normalization. This keeps
        # padded batch tails from influencing valid positions in later layers.
        update = self.first(F.relu(values)) * mask
        update = self.first_norm(update.transpose(1, 2)).transpose(1, 2) * mask
        update = self.dropout(F.relu(update)) * mask
        update = self.second(update) * mask
        update = self.second_norm(update.transpose(1, 2)).transpose(1, 2) * mask
        return (values + update) * mask


class DurationPredictor(nn.Module):
    """Predict log1p(frame count) for each supplied text hidden state.

    Input is [batch, text_time, hidden_channels]; padded hidden states must be
    zero. No text inventory, acoustic frame rate or speaker conditioning is
    selected here. Parameters are randomly initialized by CHITRA source.
    """

    architecture_component_id = "chitra.duration-predictor"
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
            raise ValueError("kernel_size must be odd to preserve the time dimension.")
        if isinstance(dropout, bool) or not isinstance(dropout, (float, int)):
            raise TypeError("dropout must be a finite number in [0, 1).")
        if not math.isfinite(float(dropout)) or not 0.0 <= float(dropout) < 1.0:
            raise ValueError("dropout must be a finite number in [0, 1).")

        self.hidden_channels = hidden_channels
        self.filter_channels = filter_channels
        self.input_projection = nn.Conv1d(hidden_channels, filter_channels, kernel_size=1)
        self.blocks = nn.ModuleList(
            _DurationResidualBlock(filter_channels, kernel_size, float(dropout))
            for _ in range(num_layers)
        )
        self.output_projection = nn.Conv1d(filter_channels, 1, kernel_size=1)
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

    def forward(self, hidden_states: Tensor, text_lengths: Tensor) -> DurationPredictorOutput:
        if not isinstance(hidden_states, Tensor):
            raise TypeError("hidden_states must be a torch.Tensor.")
        if hidden_states.ndim != 3 or not hidden_states.is_floating_point():
            raise ValueError("hidden_states must be a floating tensor [batch, text_time, channels].")
        batch_size, text_time, channels = hidden_states.shape
        if batch_size < 1 or text_time < 1 or channels != self.hidden_channels:
            raise ValueError("hidden_states batch/time/channel dimensions are invalid.")
        _validate_lengths(
            text_lengths,
            batch_size=batch_size,
            time_steps=text_time,
            device=hidden_states.device,
            name="text_lengths",
        )
        if not torch.isfinite(hidden_states).all().item():
            raise ValueError("hidden_states must contain only finite values.")

        valid_mask = _valid_mask(text_lengths, text_time)
        padding = hidden_states.masked_select(~valid_mask.unsqueeze(-1))
        if padding.numel() and torch.count_nonzero(padding).item():
            raise ValueError("Padded text hidden states must be zero.")

        mask = valid_mask.unsqueeze(1).to(dtype=hidden_states.dtype)
        values = self.input_projection(hidden_states.transpose(1, 2)) * mask
        for block in self.blocks:
            values = block(values, mask)
        log_durations = self.output_projection(F.relu(values)).squeeze(1)
        log_durations = log_durations * valid_mask.to(dtype=log_durations.dtype)
        return DurationPredictorOutput(log_durations, valid_mask)


def duration_prediction_loss(
    predicted_log_durations: Tensor,
    target_durations: Tensor,
    text_lengths: Tensor,
) -> Tensor:
    """Return mean squared error on valid log1p(frame-count) targets only."""
    if not isinstance(predicted_log_durations, Tensor) or not isinstance(target_durations, Tensor):
        raise TypeError("predicted_log_durations and target_durations must be tensors.")
    if predicted_log_durations.ndim != 2 or not predicted_log_durations.is_floating_point():
        raise ValueError("predicted_log_durations must be a floating tensor [batch, text_time].")
    if target_durations.shape != predicted_log_durations.shape:
        raise ValueError("target_durations must have the same [batch, text_time] shape.")
    if not (target_durations.is_floating_point() or target_durations.dtype in (torch.int32, torch.int64)):
        raise ValueError("target_durations must use a floating or integer dtype.")
    if target_durations.device != predicted_log_durations.device:
        raise ValueError("prediction and target tensors must be on the same device.")

    batch_size, text_time = predicted_log_durations.shape
    if batch_size < 1 or text_time < 1:
        raise ValueError("duration prediction and target dimensions must be non-empty.")
    _validate_lengths(
        text_lengths,
        batch_size=batch_size,
        time_steps=text_time,
        device=predicted_log_durations.device,
        name="text_lengths",
    )
    if not torch.isfinite(predicted_log_durations).all().item() or not torch.isfinite(target_durations).all().item():
        raise ValueError("duration predictions and targets must be finite.")
    if torch.any(target_durations < 0).item():
        raise ValueError("target_durations must be non-negative.")
    if target_durations.is_floating_point() and torch.any(target_durations != target_durations.round()).item():
        raise ValueError("target_durations must contain whole frame counts.")

    valid_mask = _valid_mask(text_lengths, text_time)
    valid_targets = target_durations.masked_select(valid_mask)
    if torch.any(valid_targets < 1).item():
        raise ValueError("Every valid text unit must have a positive target duration.")
    if torch.count_nonzero(predicted_log_durations.masked_select(~valid_mask)).item():
        raise ValueError("Padded predicted log durations must be zero.")
    if torch.count_nonzero(target_durations.masked_select(~valid_mask)).item():
        raise ValueError("Padded target durations must be zero.")

    target_log = torch.log1p(target_durations.to(dtype=predicted_log_durations.dtype))
    squared_error = (predicted_log_durations - target_log).square()
    return squared_error.masked_select(valid_mask).mean()


def log_durations_to_integer(
    predicted_log_durations: Tensor,
    text_lengths: Tensor,
    *,
    max_duration: int = 1000,
) -> Tensor:
    """Convert log1p durations to bounded positive frame counts for valid tokens.

    Values are rounded to the nearest frame, clamped to [1, max_duration] for
    valid tokens, and set to zero for padded tokens. The upper clamp is applied
    before expm1 so extreme finite predictions cannot overflow.
    """
    if not isinstance(predicted_log_durations, Tensor):
        raise TypeError("predicted_log_durations must be a torch.Tensor.")
    if predicted_log_durations.ndim != 2 or not predicted_log_durations.is_floating_point():
        raise ValueError("predicted_log_durations must be a floating tensor [batch, text_time].")
    if isinstance(max_duration, bool) or not isinstance(max_duration, int) or max_duration < 1:
        raise ValueError("max_duration must be a positive integer.")

    batch_size, text_time = predicted_log_durations.shape
    if batch_size < 1 or text_time < 1:
        raise ValueError("predicted_log_durations dimensions must be non-empty.")
    _validate_lengths(
        text_lengths,
        batch_size=batch_size,
        time_steps=text_time,
        device=predicted_log_durations.device,
        name="text_lengths",
    )
    if not torch.isfinite(predicted_log_durations).all().item():
        raise ValueError("predicted_log_durations must contain only finite values.")

    valid_mask = _valid_mask(text_lengths, text_time)
    if torch.count_nonzero(predicted_log_durations.masked_select(~valid_mask)).item():
        raise ValueError("Padded predicted log durations must be zero.")

    upper_log_bound = math.log1p(max_duration)
    safe_log_durations = predicted_log_durations.clamp(max=upper_log_bound)
    frame_counts = torch.expm1(safe_log_durations).round()
    frame_counts = frame_counts.clamp(min=1, max=max_duration).to(dtype=torch.long)
    return frame_counts * valid_mask.to(dtype=torch.long)
