"""Deterministic monotonic maximum-path alignment for CHITRA training batches."""
from __future__ import annotations
import math
import torch
from torch import Tensor

def maximum_monotonic_path(scores: Tensor, text_lengths: Tensor, audio_lengths: Tensor) -> Tensor:
    """Return a detached [B,T_text,T_audio] maximum-score monotonic path.

    Each valid audio frame maps to one text unit; the path starts at the first
    and ends at the last text unit; each text unit receives at least one frame.
    CPU dynamic programming is for short prototype batches, not a production
    accelerator kernel.
    """
    if not isinstance(scores, Tensor) or not isinstance(text_lengths, Tensor) or not isinstance(audio_lengths, Tensor):
        raise TypeError("scores, text_lengths and audio_lengths must be tensors.")
    if scores.ndim != 3 or not scores.is_floating_point():
        raise ValueError("scores must be a floating tensor [batch, text_time, audio_time].")
    batch_size, text_time, audio_time = scores.shape
    if batch_size < 1 or text_time < 1 or audio_time < 1:
        raise ValueError("scores must have non-empty batch, text and audio dimensions.")
    for name, value, max_len in (("text_lengths", text_lengths, text_time), ("audio_lengths", audio_lengths, audio_time)):
        if value.dtype != torch.long or value.ndim != 1 or value.shape[0] != batch_size:
            raise ValueError(f"{name} must be an int64 tensor with shape [batch].")
        if value.device != scores.device:
            raise ValueError(f"{name} and scores must be on the same device.")
        if torch.any(value < 1).item() or torch.any(value > max_len).item():
            raise ValueError(f"Every {name} entry must be between 1 and {max_len}.")
    if torch.any(audio_lengths < text_lengths).item():
        raise ValueError("audio_lengths must be >= text_lengths so every text unit can receive a frame.")
    local_scores = scores.detach().to(device="cpu", dtype=torch.float64)
    path = torch.zeros((batch_size, text_time, audio_time), dtype=scores.dtype, device="cpu")
    neg_inf = float("-inf")
    for b in range(batch_size):
        n_text, n_audio = int(text_lengths[b].item()), int(audio_lengths[b].item())
        local = local_scores[b, :n_text, :n_audio]
        if not torch.isfinite(local).all().item():
            raise ValueError("Valid alignment scores must be finite.")
        dp = [[neg_inf] * n_audio for _ in range(n_text)]
        advanced_from = [[False] * n_audio for _ in range(n_text)]
        dp[0][0] = float(local[0, 0].item())
        for a in range(1, n_audio):
            lo, hi = max(0, n_text + a - n_audio), min(n_text - 1, a)
            for t in range(lo, hi + 1):
                stay = dp[t][a - 1]
                advance = dp[t - 1][a - 1] if t > 0 else neg_inf
                # Deterministic tie-break: stay at the current text unit.
                if stay >= advance: best, did_advance = stay, False
                else: best, did_advance = advance, True
                if math.isfinite(best):
                    dp[t][a] = best + float(local[t, a].item())
                    advanced_from[t][a] = did_advance
        if not math.isfinite(dp[n_text - 1][n_audio - 1]):
            raise RuntimeError("No complete monotonic path exists for these lengths.")
        t = n_text - 1
        for a in range(n_audio - 1, -1, -1):
            path[b, t, a] = 1
            if a > 0 and advanced_from[t][a]: t -= 1
        if t != 0:
            raise RuntimeError("Monotonic alignment backtracking did not reach the first text unit.")
    return path.to(device=scores.device)
