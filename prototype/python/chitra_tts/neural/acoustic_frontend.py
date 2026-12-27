"""Configurable CHITRA mono-waveform to log-mel feature frontend."""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import NamedTuple

import torch
from torch import Tensor, nn


@dataclass(frozen=True, slots=True)
class AcousticFrontendConfig:
    """Explicit acoustic-analysis parameters; no final preset is implied."""

    sample_rate_hz: int
    n_fft: int
    hop_length: int
    win_length: int
    n_mels: int
    f_min_hz: float
    f_max_hz: float
    mel_scale: str = "slaney"
    mel_norm: str = "slaney"
    power: float = 2.0
    center: bool = True
    pad_mode: str = "reflect"
    log_floor: float = 1.0e-5

    def __post_init__(self) -> None:
        for name, value, minimum in (
            ("sample_rate_hz", self.sample_rate_hz, 1),
            ("n_fft", self.n_fft, 2),
            ("hop_length", self.hop_length, 1),
            ("win_length", self.win_length, 1),
            ("n_mels", self.n_mels, 1),
        ):
            if isinstance(value, bool) or not isinstance(value, int):
                raise TypeError(f"{name} must be an integer.")
            if value < minimum:
                raise ValueError(f"{name} must be at least {minimum}.")
        if self.win_length > self.n_fft:
            raise ValueError("win_length must not exceed n_fft.")
        for name, value in (("f_min_hz", self.f_min_hz), ("f_max_hz", self.f_max_hz)):
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError(f"{name} must be a finite number.")
            if not math.isfinite(float(value)):
                raise ValueError(f"{name} must be a finite number.")
        if self.f_min_hz < 0 or self.f_max_hz <= self.f_min_hz:
            raise ValueError("Frequency bounds must satisfy 0 <= f_min_hz < f_max_hz.")
        if self.f_max_hz > self.sample_rate_hz / 2:
            raise ValueError("f_max_hz must not exceed the Nyquist frequency.")
        if self.mel_scale not in {"slaney", "htk"}:
            raise ValueError("mel_scale must be 'slaney' or 'htk'.")
        if self.mel_norm not in {"slaney", "none"}:
            raise ValueError("mel_norm must be 'slaney' or 'none'.")
        if isinstance(self.power, bool) or not isinstance(self.power, (int, float)):
            raise TypeError("power must be a finite positive number.")
        if not math.isfinite(float(self.power)) or self.power <= 0:
            raise ValueError("power must be a finite positive number.")
        if not isinstance(self.center, bool):
            raise TypeError("center must be a bool.")
        if self.pad_mode not in {"reflect", "constant"}:
            raise ValueError("pad_mode must be 'reflect' or 'constant'.")
        if isinstance(self.log_floor, bool) or not isinstance(self.log_floor, (int, float)):
            raise TypeError("log_floor must be a finite positive number.")
        if not math.isfinite(float(self.log_floor)) or self.log_floor <= 0:
            raise ValueError("log_floor must be a finite positive number.")


class AcousticFrontendOutput(NamedTuple):
    features: Tensor
    lengths: Tensor
    valid_mask: Tensor


def _hz_to_mel(value: float, scale: str) -> float:
    if scale == "htk":
        return 2595.0 * math.log10(1.0 + value / 700.0)
    f_sp = 200.0 / 3.0
    if value < 1000.0:
        return value / f_sp
    return 15.0 + math.log(value / 1000.0) / (math.log(6.4) / 27.0)


def _mel_to_hz(value: float, scale: str) -> float:
    if scale == "htk":
        return 700.0 * (10.0 ** (value / 2595.0) - 1.0)
    if value < 15.0:
        return value * (200.0 / 3.0)
    return 1000.0 * math.exp((math.log(6.4) / 27.0) * (value - 15.0))


def _build_mel_filterbank(config: AcousticFrontendConfig) -> Tensor:
    lo = _hz_to_mel(float(config.f_min_hz), config.mel_scale)
    hi = _hz_to_mel(float(config.f_max_hz), config.mel_scale)
    points_hz = [
        _mel_to_hz(lo + (hi - lo) * i / (config.n_mels + 1), config.mel_scale)
        for i in range(config.n_mels + 2)
    ]
    points = torch.tensor(points_hz, dtype=torch.float64)
    frequencies = torch.linspace(
        0.0, config.sample_rate_hz / 2.0, config.n_fft // 2 + 1, dtype=torch.float64
    )
    left_width = points[1:-1] - points[:-2]
    right_width = points[2:] - points[1:-1]
    rising = (frequencies[None, :] - points[:-2, None]) / left_width[:, None]
    falling = (points[2:, None] - frequencies[None, :]) / right_width[:, None]
    filters = torch.minimum(rising, falling).clamp_min(0.0)
    if config.mel_norm == "slaney":
        filters = filters * (2.0 / (points[2:] - points[:-2]))[:, None]
    if not torch.isfinite(filters).all().item() or torch.any(filters.sum(dim=1) <= 0).item():
        raise ValueError(
            "The selected n_fft/frequency range cannot resolve every mel filter; "
            "increase n_fft or reduce n_mels."
        )
    return filters.float()


class ConfigurableLogMelFrontend(nn.Module):
    """Convert zero-right-padded mono waveforms to natural-log mel-power features.

    Input waveforms are [batch, samples] and must already use the configured
    sample rate. Each valid waveform is cropped before STFT so another batch
    item's padding cannot change its valid features.
    """

    architecture_component_id = "chitra.configurable-log-mel-frontend"
    architecture_component_version = "0.1.0"

    def __init__(self, config: AcousticFrontendConfig) -> None:
        super().__init__()
        if not isinstance(config, AcousticFrontendConfig):
            raise TypeError("config must be an AcousticFrontendConfig.")
        self.config = config
        self.register_buffer(
            "_window", torch.hann_window(config.win_length, periodic=True), persistent=False
        )
        self.register_buffer(
            "_mel_filterbank", _build_mel_filterbank(config), persistent=False
        )

    def forward(self, waveforms: Tensor, sample_lengths: Tensor) -> AcousticFrontendOutput:
        if not isinstance(waveforms, Tensor) or not isinstance(sample_lengths, Tensor):
            raise TypeError("waveforms and sample_lengths must be torch.Tensor instances.")
        if waveforms.ndim != 2:
            raise ValueError("waveforms must have mono shape [batch, samples].")
        if waveforms.dtype not in (torch.float32, torch.float64):
            raise TypeError("waveforms must use float32 or float64 dtype.")
        if waveforms.shape[0] < 1 or waveforms.shape[1] < 1:
            raise ValueError("waveforms must have non-empty batch and sample dimensions.")
        if sample_lengths.dtype != torch.long or sample_lengths.ndim != 1:
            raise ValueError("sample_lengths must be int64 with shape [batch].")
        if sample_lengths.shape[0] != waveforms.shape[0]:
            raise ValueError("sample_lengths batch size must match waveforms.")
        if sample_lengths.device != waveforms.device:
            raise ValueError("sample_lengths and waveforms must be on the same device.")
        if waveforms.device.type == "meta":
            raise ValueError("Meta tensors cannot be processed because they contain no sample values.")
        if torch.any(sample_lengths < 1).item() or torch.any(sample_lengths > waveforms.shape[1]).item():
            raise ValueError("Every sample length must be between 1 and the padded waveform width.")
        if not torch.isfinite(waveforms).all().item():
            raise ValueError("waveforms must contain only finite values.")

        sample_positions = torch.arange(waveforms.shape[1], device=waveforms.device)[None, :]
        valid = sample_positions < sample_lengths[:, None]
        if torch.count_nonzero(waveforms.masked_select(~valid)).item():
            raise ValueError("Waveform padding after each valid sample length must be zero.")

        cfg = self.config
        window = self._window.to(device=waveforms.device, dtype=waveforms.dtype)
        mel_filters = self._mel_filterbank.to(device=waveforms.device, dtype=waveforms.dtype)
        rows: list[Tensor] = []
        frame_lengths: list[int] = []
        for i in range(waveforms.shape[0]):
            length = int(sample_lengths[i].item())
            signal = waveforms[i, :length]
            if not cfg.center and length < cfg.n_fft:
                raise ValueError(
                    "A center=False STFT requires each waveform to contain at least n_fft samples."
                )
            if cfg.center and cfg.pad_mode == "reflect" and length <= cfg.n_fft // 2:
                raise ValueError(
                    "Reflect-centered STFT requires each waveform to be longer than n_fft // 2 samples; "
                    "use pad_mode='constant' for shorter signals."
                )
            spectrum = torch.stft(
                signal,
                n_fft=cfg.n_fft,
                hop_length=cfg.hop_length,
                win_length=cfg.win_length,
                window=window,
                center=cfg.center,
                pad_mode=cfg.pad_mode,
                normalized=False,
                onesided=True,
                return_complex=True,
            )
            power = spectrum.abs().pow(float(cfg.power))
            mel_power = torch.matmul(mel_filters, power)
            log_mel = mel_power.clamp_min(float(cfg.log_floor)).log().transpose(0, 1).contiguous()
            if not torch.isfinite(log_mel).all().item():
                raise ValueError("Acoustic frontend produced non-finite log-mel features.")
            rows.append(log_mel)
            frame_lengths.append(int(log_mel.shape[0]))

        max_frames = max(frame_lengths)
        features = waveforms.new_zeros((waveforms.shape[0], max_frames, cfg.n_mels))
        for i, row in enumerate(rows):
            features[i, : row.shape[0], :] = row
        lengths = torch.tensor(frame_lengths, dtype=torch.long, device=waveforms.device)
        frame_positions = torch.arange(max_frames, device=waveforms.device)[None, :]
        mask = frame_positions < lengths[:, None]
        return AcousticFrontendOutput(features, lengths, mask)


__all__ = ["AcousticFrontendConfig", "AcousticFrontendOutput", "ConfigurableLogMelFrontend"]
