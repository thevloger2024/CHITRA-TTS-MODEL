"""CHITRA-authored text encoder and conditional Gaussian prior.

This is one neural component, not a complete TTS model. All trainable parameters
are initialized locally from random values; no pretrained model or weights are
loaded, downloaded, wrapped or copied.
"""
from __future__ import annotations

import math
from typing import NamedTuple

import torch
from torch import Tensor, nn

from .config import TextEncoderConfig


class TextEncoderOutput(NamedTuple):
    """Text features and per-token Gaussian conditional-prior statistics."""

    hidden_states: Tensor
    prior_mean: Tensor
    prior_log_scale: Tensor
    valid_mask: Tensor


class _AttentionFeedForwardBlock(nn.Module):
    """Pre-norm self-attention and feed-forward residual block authored for CHITRA."""

    def __init__(
        self,
        *,
        hidden_channels: int,
        num_heads: int,
        feedforward_multiplier: int,
        dropout: float,
    ) -> None:
        super().__init__()
        self.attention_norm = nn.LayerNorm(hidden_channels)
        self.attention = nn.MultiheadAttention(
            embed_dim=hidden_channels,
            num_heads=num_heads,
            dropout=dropout,
            batch_first=True,
        )
        self.attention_residual_dropout = nn.Dropout(dropout)
        self.feedforward_norm = nn.LayerNorm(hidden_channels)
        self.feedforward = nn.Sequential(
            nn.Linear(hidden_channels, hidden_channels * feedforward_multiplier),
            nn.GELU(),
            nn.Dropout(dropout),
            nn.Linear(hidden_channels * feedforward_multiplier, hidden_channels),
            nn.Dropout(dropout),
        )

    def forward(self, hidden: Tensor, valid_mask: Tensor) -> Tensor:
        padding_mask = ~valid_mask
        normalized = self.attention_norm(hidden)
        attended, _ = self.attention(
            normalized,
            normalized,
            normalized,
            key_padding_mask=padding_mask,
            need_weights=False,
        )
        hidden = hidden + self.attention_residual_dropout(attended)
        hidden = hidden.masked_fill(padding_mask.unsqueeze(-1), 0.0)
        hidden = hidden + self.feedforward(self.feedforward_norm(hidden))
        return hidden.masked_fill(padding_mask.unsqueeze(-1), 0.0)


class TextEncoder(nn.Module):
    """Encode token IDs and predict a conditional Gaussian prior per text position.

    Inputs:
      token_ids: LongTensor [batch, time], right-padded with pad_token_id.
      lengths: LongTensor [batch], positive non-padding lengths.

    Outputs are [batch, time, channels]. Padding positions are always zero.
    Vocabulary ID semantics are external and are not frozen by this module.
    """

    architecture_component_id = "chitra.text-encoder.gaussian-prior"
    architecture_component_version = "0.1.0"

    def __init__(self, config: TextEncoderConfig) -> None:
        super().__init__()
        self.config = config
        self.token_embedding = nn.Embedding(
            num_embeddings=config.vocab_size,
            embedding_dim=config.hidden_channels,
            padding_idx=config.pad_token_id,
        )
        self.position_embedding = nn.Embedding(
            num_embeddings=config.max_sequence_length,
            embedding_dim=config.hidden_channels,
        )
        self.embedding_dropout = nn.Dropout(config.dropout)
        self.layers = nn.ModuleList(
            [
                _AttentionFeedForwardBlock(
                    hidden_channels=config.hidden_channels,
                    num_heads=config.num_heads,
                    feedforward_multiplier=config.feedforward_multiplier,
                    dropout=config.dropout,
                )
                for _ in range(config.num_layers)
            ]
        )
        self.final_norm = nn.LayerNorm(config.hidden_channels)
        self.prior_projection = nn.Linear(
            config.hidden_channels,
            config.latent_channels * 2,
        )
        self._initialize_from_scratch()

    def _initialize_from_scratch(self) -> None:
        """Initialize every trainable tensor locally; keep only the pad row zero."""
        for module in self.modules():
            if isinstance(module, nn.Embedding):
                nn.init.normal_(module.weight, mean=0.0, std=1.0 / math.sqrt(module.embedding_dim))
                if module.padding_idx is not None:
                    with torch.no_grad():
                        module.weight[module.padding_idx].zero_()
            elif isinstance(module, nn.Linear):
                nn.init.xavier_uniform_(module.weight)
                if module.bias is not None:
                    nn.init.zeros_(module.bias)
            elif isinstance(module, nn.MultiheadAttention):
                if module.in_proj_weight is not None:
                    nn.init.xavier_uniform_(module.in_proj_weight)
                if module.in_proj_bias is not None:
                    nn.init.zeros_(module.in_proj_bias)
            elif isinstance(module, nn.LayerNorm):
                nn.init.ones_(module.weight)
                nn.init.zeros_(module.bias)

    def _validate_inputs(self, token_ids: Tensor, lengths: Tensor) -> Tensor:
        if not isinstance(token_ids, torch.Tensor):
            raise TypeError("token_ids must be a torch.Tensor.")
        if not isinstance(lengths, torch.Tensor):
            raise TypeError("lengths must be a torch.Tensor.")
        if token_ids.dtype != torch.long:
            raise TypeError("token_ids must use torch.int64 / torch.long.")
        if lengths.dtype != torch.long:
            raise TypeError("lengths must use torch.int64 / torch.long.")
        if token_ids.ndim != 2:
            raise ValueError("token_ids must have shape [batch, time].")
        if lengths.ndim != 1 or lengths.shape[0] != token_ids.shape[0]:
            raise ValueError("lengths must have shape [batch].")
        batch_size, time_steps = token_ids.shape
        if batch_size < 1 or time_steps < 1:
            raise ValueError("token_ids must have non-empty batch and time dimensions.")
        if time_steps > self.config.max_sequence_length:
            raise ValueError("token sequence exceeds max_sequence_length.")
        if lengths.device != token_ids.device:
            raise ValueError("token_ids and lengths must be on the same device.")
        if torch.any(lengths < 1) or torch.any(lengths > time_steps):
            raise ValueError("Each length must be between 1 and the padded time dimension.")
        if torch.any(token_ids < 0) or torch.any(token_ids >= self.config.vocab_size):
            raise ValueError("token_ids contains an ID outside the configured vocabulary.")

        positions = torch.arange(time_steps, device=token_ids.device).unsqueeze(0)
        valid_mask = positions < lengths.unsqueeze(1)
        padding_mask = ~valid_mask
        if torch.any(token_ids[valid_mask] == self.config.pad_token_id):
            raise ValueError("A valid token position cannot contain pad_token_id.")
        if torch.any(token_ids[padding_mask] != self.config.pad_token_id):
            raise ValueError("All positions after each supplied length must contain pad_token_id.")
        return valid_mask

    def forward(self, token_ids: Tensor, lengths: Tensor) -> TextEncoderOutput:
        valid_mask = self._validate_inputs(token_ids, lengths)
        batch_size, time_steps = token_ids.shape
        positions = torch.arange(time_steps, device=token_ids.device)
        scale = math.sqrt(self.config.hidden_channels)

        hidden = (
            self.token_embedding(token_ids) * scale
            + self.position_embedding(positions).unsqueeze(0)
        )
        hidden = self.embedding_dropout(hidden)
        hidden = hidden.masked_fill(~valid_mask.unsqueeze(-1), 0.0)

        for layer in self.layers:
            hidden = layer(hidden, valid_mask)

        hidden = self.final_norm(hidden)
        hidden = hidden.masked_fill(~valid_mask.unsqueeze(-1), 0.0)
        prior_mean, prior_log_scale = self.prior_projection(hidden).chunk(2, dim=-1)
        prior_log_scale = prior_log_scale.clamp(
            min=self.config.prior_log_scale_min,
            max=self.config.prior_log_scale_max,
        )
        prior_mean = prior_mean.masked_fill(~valid_mask.unsqueeze(-1), 0.0)
        prior_log_scale = prior_log_scale.masked_fill(~valid_mask.unsqueeze(-1), 0.0)
        return TextEncoderOutput(
            hidden_states=hidden,
            prior_mean=prior_mean,
            prior_log_scale=prior_log_scale,
            valid_mask=valid_mask,
        )
