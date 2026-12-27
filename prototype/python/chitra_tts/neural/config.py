"""Configuration for the first CHITRA-owned neural text encoder prototype."""
from __future__ import annotations

import math
from dataclasses import dataclass


def _integer(name: str, value: object, *, minimum: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer.")
    if value < minimum:
        raise ValueError(f"{name} must be at least {minimum}.")
    return value


@dataclass(frozen=True, slots=True)
class TextEncoderConfig:
    """Small configurable prototype settings; these do not freeze the final model.

    The vocabulary size and padding ID must come from a separately reviewed
    tokenizer configuration. This task deliberately does not assign Hindi IDs.
    """

    vocab_size: int
    pad_token_id: int = 0
    hidden_channels: int = 128
    latent_channels: int = 128
    num_layers: int = 4
    num_heads: int = 4
    feedforward_multiplier: int = 4
    max_sequence_length: int = 512
    dropout: float = 0.1
    prior_log_scale_min: float = -7.0
    prior_log_scale_max: float = 2.0

    def __post_init__(self) -> None:
        _integer("vocab_size", self.vocab_size, minimum=2)
        _integer("pad_token_id", self.pad_token_id, minimum=0)
        if self.pad_token_id >= self.vocab_size:
            raise ValueError("pad_token_id must be smaller than vocab_size.")
        _integer("hidden_channels", self.hidden_channels, minimum=1)
        _integer("latent_channels", self.latent_channels, minimum=1)
        _integer("num_layers", self.num_layers, minimum=1)
        _integer("num_heads", self.num_heads, minimum=1)
        _integer("feedforward_multiplier", self.feedforward_multiplier, minimum=1)
        _integer("max_sequence_length", self.max_sequence_length, minimum=1)
        if self.hidden_channels % self.num_heads:
            raise ValueError("hidden_channels must be divisible by num_heads.")
        if isinstance(self.dropout, bool) or not isinstance(self.dropout, (int, float)):
            raise TypeError("dropout must be a finite number between 0 and 1.")
        if not math.isfinite(float(self.dropout)) or not 0.0 <= float(self.dropout) < 1.0:
            raise ValueError("dropout must be a finite number between 0 and 1.")
        for name, value in (
            ("prior_log_scale_min", self.prior_log_scale_min),
            ("prior_log_scale_max", self.prior_log_scale_max),
        ):
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError(f"{name} must be a finite number.")
            if not math.isfinite(float(value)):
                raise ValueError(f"{name} must be a finite number.")
        if self.prior_log_scale_min >= self.prior_log_scale_max:
            raise ValueError("prior_log_scale_min must be smaller than prior_log_scale_max.")
