"""CHITRA-authored invertible affine coupling flow over latent frames [B, T, C].

Implements a masked, volume-preserving-optional affine coupling stack with exact
forward (``z -> u``), exact inverse (``u -> z``), and exact log-determinant
Jacobian on valid frames only. All parameters are initialized locally from
random values (zero-initialized final projection so the initial flow is near
identity for training stability).
"""
from __future__ import annotations

import torch
from torch import Tensor, nn
from torch.nn import functional as F

_LOG_SCALE_CLAMP = 2.0


def _validate_latent_and_lengths(
    values: Tensor,
    lengths: Tensor,
    *,
    channels: int,
) -> Tensor:
    if not isinstance(values, Tensor) or not isinstance(lengths, Tensor):
        raise TypeError("values and lengths must be torch.Tensor instances.")
    if values.ndim != 3 or not values.is_floating_point():
        raise ValueError("values must be a floating tensor [batch, time, channels].")
    batch, time_steps, ch = values.shape
    if batch < 1 or time_steps < 1 or ch != channels:
        raise ValueError("values batch/time/channel dimensions are invalid.")
    if lengths.dtype != torch.long or lengths.ndim != 1 or lengths.shape[0] != batch:
        raise ValueError("lengths must be an int64 tensor [batch].")
    if lengths.device != values.device:
        raise ValueError("values and lengths must be on the same device.")
    if torch.any(lengths < 1).item() or torch.any(lengths > time_steps).item():
        raise ValueError("Every length must be in [1, time].")
    if not torch.isfinite(values).all().item():
        raise ValueError("Flow inputs must contain only finite values.")
    positions = torch.arange(time_steps, device=values.device).unsqueeze(0)
    return positions < lengths.unsqueeze(1)


class _MaskedCouplingNet(nn.Module):
    """Residual 1D conv conditioner strictly re-masked after every biased op."""

    def __init__(self, in_channels: int, hidden_channels: int, out_channels: int, kernel_size: int = 3) -> None:
        super().__init__()
        pad = kernel_size // 2
        self.in_proj = nn.Conv1d(in_channels, hidden_channels, kernel_size=1)
        self.conv = nn.Conv1d(hidden_channels, hidden_channels, kernel_size=kernel_size, padding=pad)
        self.norm = nn.LayerNorm(hidden_channels)
        self.out_proj = nn.Conv1d(hidden_channels, out_channels, kernel_size=1)
        self._init_weights()

    def _init_weights(self) -> None:
        nn.init.kaiming_normal_(self.in_proj.weight, nonlinearity="relu")
        nn.init.zeros_(self.in_proj.bias)
        nn.init.kaiming_normal_(self.conv.weight, nonlinearity="relu")
        nn.init.zeros_(self.conv.bias)
        nn.init.ones_(self.norm.weight)
        nn.init.zeros_(self.norm.bias)
        # Start near identity transform so early training steps stay numerically calm.
        nn.init.zeros_(self.out_proj.weight)
        nn.init.zeros_(self.out_proj.bias)

    def forward(self, x: Tensor, valid_mask: Tensor) -> Tensor:
        mask_b1t = valid_mask.unsqueeze(1).to(dtype=x.dtype)
        h = self.in_proj(x.transpose(1, 2)) * mask_b1t
        h = self.conv(F.gelu(h)) * mask_b1t
        h = self.norm(h.transpose(1, 2)).transpose(1, 2) * mask_b1t
        out = self.out_proj(F.gelu(h)) * mask_b1t
        return out.transpose(1, 2)


class InvertibleCouplingLayer(nn.Module):
    """Single affine coupling layer over even-channel [B, T, C] sequences."""

    def __init__(
        self,
        channels: int,
        hidden_channels: int = 64,
        kernel_size: int = 3,
        *,
        reverse_split: bool = False,
    ) -> None:
        super().__init__()
        if isinstance(channels, bool) or not isinstance(channels, int) or channels < 2 or channels % 2 != 0:
            raise ValueError("channels must be an even integer >= 2.")
        if isinstance(hidden_channels, bool) or not isinstance(hidden_channels, int) or hidden_channels < 1:
            raise ValueError("hidden_channels must be a positive integer.")
        if isinstance(kernel_size, bool) or not isinstance(kernel_size, int) or kernel_size < 1 or kernel_size % 2 == 0:
            raise ValueError("kernel_size must be a positive odd integer.")
        self.channels = channels
        self.half_channels = channels // 2
        self.reverse_split = reverse_split
        self.conditioner = _MaskedCouplingNet(
            self.half_channels,
            hidden_channels,
            self.half_channels * 2,
            kernel_size=kernel_size,
        )

    def _split(self, values: Tensor) -> tuple[Tensor, Tensor]:
        a, b = values.split(self.half_channels, dim=-1)
        return (b, a) if self.reverse_split else (a, b)

    def _merge(self, keep: Tensor, changed: Tensor) -> Tensor:
        return torch.cat([changed, keep], dim=-1) if self.reverse_split else torch.cat([keep, changed], dim=-1)

    def forward(self, values: Tensor, valid_mask: Tensor) -> tuple[Tensor, Tensor]:
        """Map z -> u and return per-frame log-det Jacobian [B, T] (0 on padding)."""
        keep, changed = self._split(values)
        params = self.conditioner(keep, valid_mask)
        shift, raw_log_scale = params.split(self.half_channels, dim=-1)
        log_scale = torch.tanh(raw_log_scale) * _LOG_SCALE_CLAMP
        mask_bt1 = valid_mask.unsqueeze(-1).to(dtype=values.dtype)
        shift = shift * mask_bt1
        log_scale = log_scale * mask_bt1
        transformed = (changed * torch.exp(log_scale) + shift) * mask_bt1
        out = self._merge(keep * mask_bt1, transformed)
        log_det = log_scale.sum(dim=-1) * valid_mask.to(dtype=values.dtype)
        return out, log_det

    def inverse(self, values: Tensor, valid_mask: Tensor) -> Tensor:
        """Exact inverse mapping u -> z on valid frames; padding stays zero."""
        keep, changed = self._split(values)
        params = self.conditioner(keep, valid_mask)
        shift, raw_log_scale = params.split(self.half_channels, dim=-1)
        log_scale = torch.tanh(raw_log_scale) * _LOG_SCALE_CLAMP
        mask_bt1 = valid_mask.unsqueeze(-1).to(dtype=values.dtype)
        shift = shift * mask_bt1
        log_scale = log_scale * mask_bt1
        restored = ((changed - shift) * torch.exp(-log_scale)) * mask_bt1
        return self._merge(keep * mask_bt1, restored)


class LatentNormalizingFlow(nn.Module):
    """Stack of alternating masked affine coupling layers (z <-> u)."""

    architecture_component_id = "chitra.latent-normalizing-flow"
    architecture_component_version = "0.1.0"

    def __init__(
        self,
        *,
        channels: int,
        hidden_channels: int = 64,
        num_layers: int = 4,
        kernel_size: int = 3,
    ) -> None:
        super().__init__()
        if isinstance(num_layers, bool) or not isinstance(num_layers, int) or num_layers < 1:
            raise ValueError("num_layers must be a positive integer.")
        self.channels = channels
        self.layers = nn.ModuleList(
            [
                InvertibleCouplingLayer(
                    channels,
                    hidden_channels=hidden_channels,
                    kernel_size=kernel_size,
                    reverse_split=(i % 2 == 1),
                )
                for i in range(num_layers)
            ]
        )

    def forward(self, latents: Tensor, lengths: Tensor) -> tuple[Tensor, Tensor]:
        """Forward flow z -> u returning ``(u [B,T,C], total_log_det [B,T])``."""
        valid_mask = _validate_latent_and_lengths(latents, lengths, channels=self.channels)
        mask_bt1 = valid_mask.unsqueeze(-1).to(dtype=latents.dtype)
        h = latents * mask_bt1
        total_log_det = latents.new_zeros(latents.shape[:2])
        for layer in self.layers:
            h, log_det = layer(h, valid_mask)
            total_log_det = total_log_det + log_det
        return h * mask_bt1, total_log_det

    def inverse(self, prior_latents: Tensor, lengths: Tensor) -> Tensor:
        """Inverse flow u -> z returning zero-padded ``z [B,T,C]``."""
        valid_mask = _validate_latent_and_lengths(prior_latents, lengths, channels=self.channels)
        mask_bt1 = valid_mask.unsqueeze(-1).to(dtype=prior_latents.dtype)
        h = prior_latents * mask_bt1
        for layer in reversed(self.layers):
            h = layer.inverse(h, valid_mask)
        return h * mask_bt1


__all__ = [
    "InvertibleCouplingLayer",
    "LatentNormalizingFlow",
]
