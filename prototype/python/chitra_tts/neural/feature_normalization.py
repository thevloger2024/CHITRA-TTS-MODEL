"""Streaming statistics and masked normalization for CHITRA acoustic features."""
from __future__ import annotations

import math
from dataclasses import dataclass

import torch
from torch import Tensor


def _positive_scale(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a finite positive number.")
    result = float(value)
    if not math.isfinite(result) or result <= 0:
        raise ValueError(f"{name} must be a finite positive number.")
    return result


def _validate_features(features: Tensor, lengths: Tensor) -> Tensor:
    if not isinstance(features, Tensor) or not isinstance(lengths, Tensor):
        raise TypeError("features and lengths must be torch.Tensor instances.")
    if features.ndim != 3:
        raise ValueError("features must have shape [batch, time, channels].")
    if features.dtype not in (torch.float32, torch.float64):
        raise TypeError("features must use float32 or float64 dtype.")
    batch, time, channels = features.shape
    if batch < 1 or time < 1 or channels < 1:
        raise ValueError("features must have non-empty batch, time and channel dimensions.")
    if features.device.type == "meta":
        raise ValueError("Meta tensors cannot be processed because they have no data values.")
    if lengths.dtype != torch.long or lengths.ndim != 1 or lengths.shape[0] != batch:
        raise ValueError("lengths must be int64 with shape [batch].")
    if lengths.device != features.device:
        raise ValueError("features and lengths must be on the same device.")
    if torch.any(lengths < 1).item() or torch.any(lengths > time).item():
        raise ValueError("Every length must be between 1 and the padded time width.")
    if not torch.isfinite(features).all().item():
        raise ValueError("features must contain only finite values.")
    positions = torch.arange(time, device=features.device).unsqueeze(0)
    valid_mask = positions < lengths.unsqueeze(1)
    padded = features.masked_select(~valid_mask.unsqueeze(-1).expand_as(features))
    if padded.numel() and torch.count_nonzero(padded).item():
        raise ValueError("Feature positions after each length must be zero-padded.")
    return valid_mask


@dataclass(frozen=True, slots=True)
class AcousticFeatureStats:
    """Immutable, portable per-channel population mean and normalization scale."""

    mean: tuple[float, ...]
    scale: tuple[float, ...]
    frame_count: int

    def __post_init__(self) -> None:
        if isinstance(self.mean, (str, bytes)) or isinstance(self.scale, (str, bytes)):
            raise TypeError("mean and scale must be ordered sequences of numbers.")
        mean, scale = tuple(self.mean), tuple(self.scale)
        if not mean or len(mean) != len(scale):
            raise ValueError("mean and scale must have the same non-empty channel count.")
        if any(isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(float(x)) for x in mean):
            raise ValueError("mean must contain only finite numbers.")
        if any(isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(float(x)) or float(x) <= 0 for x in scale):
            raise ValueError("scale must contain only finite positive numbers.")
        if isinstance(self.frame_count, bool) or not isinstance(self.frame_count, int) or self.frame_count < 1:
            raise ValueError("frame_count must be a positive integer.")
        object.__setattr__(self, "mean", tuple(float(x) for x in mean))
        object.__setattr__(self, "scale", tuple(float(x) for x in scale))

    @property
    def channels(self) -> int:
        return len(self.mean)


class StreamingAcousticFeatureStats:
    """Merge per-batch Welford statistics over valid frames only.

    The caller must pass examples from the training split only. Statistics are
    accumulated in CPU float64; no dataset or split is inspected by this class.
    """

    def __init__(self, *, num_channels: int | None = None) -> None:
        if num_channels is not None and (
            isinstance(num_channels, bool) or not isinstance(num_channels, int) or num_channels < 1
        ):
            raise ValueError("num_channels must be a positive integer when supplied.")
        self._channels = num_channels
        self._count = 0
        self._mean: Tensor | None = None
        self._m2: Tensor | None = None

    @property
    def frame_count(self) -> int:
        return self._count

    @property
    def num_channels(self) -> int | None:
        return self._channels

    def update(self, features: Tensor, lengths: Tensor) -> "StreamingAcousticFeatureStats":
        _validate_features(features, lengths)
        channels = int(features.shape[2])
        if self._channels is None:
            self._channels = channels
        elif self._channels != channels:
            raise ValueError("Feature channel count changed between statistics updates.")

        rows = [
            features[index, : int(lengths[index].item()), :]
            for index in range(features.shape[0])
        ]
        values = torch.cat(rows, dim=0).detach().to(device="cpu", dtype=torch.float64)
        batch_count = int(values.shape[0])
        batch_mean = values.mean(dim=0)
        batch_m2 = (values - batch_mean).square().sum(dim=0)

        if self._count == 0:
            self._count = batch_count
            self._mean = batch_mean
            self._m2 = batch_m2
            return self

        assert self._mean is not None and self._m2 is not None
        delta = batch_mean - self._mean
        total = self._count + batch_count
        self._mean = self._mean + delta * (batch_count / total)
        self._m2 = (
            self._m2
            + batch_m2
            + delta.square() * (self._count * batch_count / total)
        )
        self._count = total
        return self

    def finalize(self, *, min_scale: float = 1.0e-5) -> AcousticFeatureStats:
        floor = _positive_scale(min_scale, "min_scale")
        if self._count == 0 or self._mean is None or self._m2 is None:
            raise RuntimeError("Cannot finalize acoustic feature statistics before any valid frames.")
        variance = (self._m2 / self._count).clamp_min(0.0)
        scale = variance.sqrt().clamp_min(floor)
        return AcousticFeatureStats(
            mean=tuple(self._mean.tolist()),
            scale=tuple(scale.tolist()),
            frame_count=self._count,
        )


class AcousticFeatureNormalizer:
    """Apply/invert per-channel statistics while preserving zero-padded tails."""

    def __init__(self, stats: AcousticFeatureStats) -> None:
        if not isinstance(stats, AcousticFeatureStats):
            raise TypeError("stats must be an AcousticFeatureStats instance.")
        self.stats = stats

    def _parameters(self, features: Tensor) -> tuple[Tensor, Tensor]:
        if not isinstance(features, Tensor) or features.ndim != 3:
            raise ValueError("features must have shape [batch, time, channels].")
        if features.shape[2] != self.stats.channels:
            raise ValueError("Feature channel count does not match the supplied statistics.")
        mean = torch.tensor(self.stats.mean, dtype=features.dtype, device=features.device)
        scale = torch.tensor(self.stats.scale, dtype=features.dtype, device=features.device)
        return mean.view(1, 1, -1), scale.view(1, 1, -1)

    def normalize(self, features: Tensor, lengths: Tensor) -> Tensor:
        valid_mask = _validate_features(features, lengths)
        mean, scale = self._parameters(features)
        normalized = (features - mean) / scale
        return normalized.masked_fill(~valid_mask.unsqueeze(-1), 0.0)

    def denormalize(self, features: Tensor, lengths: Tensor) -> Tensor:
        valid_mask = _validate_features(features, lengths)
        mean, scale = self._parameters(features)
        denormalized = features * scale + mean
        return denormalized.masked_fill(~valid_mask.unsqueeze(-1), 0.0)


__all__ = [
    "AcousticFeatureNormalizer",
    "AcousticFeatureStats",
    "StreamingAcousticFeatureStats",
]
