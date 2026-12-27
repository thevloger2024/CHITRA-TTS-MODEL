"""End-to-end synthetic assembly of already-merged CHITRA neural components.

Composes only modules present on ``main`` (`CHI-095`–`CHI-099`, `CHI-111`):
- `TextEncoder` (`CHI-095`)
- `AudioPosteriorEncoder`, `maximum_monotonic_path`, `ChitraWaveformGenerator` (`CHI-096`)
- `DurationPredictor`, `durations_from_alignment`, `duration_prediction_loss` (`CHI-097`)
- `MultiScaleWaveformDiscriminator`, masked hinge & feature-matching losses (`CHI-098`)
- `StochasticDurationModel`, `stochastic_duration_nll`, `sample_integer_durations` (`CHI-099`)
- `LogMelAcousticPipeline` (`CHI-111`)

Explicit boundary:
- Does NOT implement or replace C2-reserved `latent_flow.py` or `training_objectives.py`.
- All parameters are initialized locally from random values (DEC-022).
- Inference (`synthesize_latents`) requires NO training audio and NO posterior encoder.
- Intended for reproducible synthetic pipeline tests, parameter counts, and
  forward/backward compute probes before any real-data experiment.
"""
from __future__ import annotations

import math
import time
from dataclasses import dataclass
from typing import Any

import torch
from torch import Tensor, nn
from torch.nn import functional as F

from .acoustic_frontend import AcousticFrontendConfig
from .acoustic_pipeline import LogMelAcousticPipeline
from .adversarial_losses import (
    discriminator_hinge_loss,
    feature_matching_loss,
    generator_hinge_loss,
)
from .alignment import maximum_monotonic_path
from .config import TextEncoderConfig
from .discriminator import MultiScaleWaveformDiscriminator
from .duration_predictor import (
    DurationPredictor,
    duration_prediction_loss,
    durations_from_alignment,
)
from .feature_normalization import AcousticFeatureStats
from .posterior_encoder import AudioPosteriorEncoder
from .stochastic_duration import (
    StochasticDurationModel,
    sample_integer_durations,
    stochastic_duration_nll,
)
from .text_encoder import TextEncoder
from .vocoder import ChitraWaveformGenerator

PROTOTYPE_ARCHITECTURE_ID = "chitra.vits-inspired.synthetic-assembly.v0"


@dataclass(frozen=True, slots=True)
class PrototypeModelConfig:
    """Configurable small dimensions for synthetic prototype verification.

    These values are experimental test settings only; they do not freeze the
    final CHITRA vocabulary, sample rate, hop length, or layer widths.
    """

    vocab_size: int
    pad_token_id: int = 0
    hidden_channels: int = 64
    latent_channels: int = 32
    text_layers: int = 2
    text_heads: int = 4
    posterior_layers: int = 2
    duration_layers: int = 2
    vocoder_initial_channels: int = 32
    upsample_rates: tuple[int, ...] = (4, 4)
    discriminator_scales: tuple[int, ...] = (1, 2)
    discriminator_channels: tuple[int, ...] = (16, 32)
    sample_rate_hz: int = 16_000
    n_fft: int = 64
    hop_length: int = 16
    win_length: int = 64
    n_mels: int = 16
    f_min_hz: float = 0.0
    f_max_hz: float = 8_000.0
    dropout: float = 0.0

    def to_dict(self) -> dict[str, Any]:
        return {
            "vocab_size": self.vocab_size,
            "pad_token_id": self.pad_token_id,
            "hidden_channels": self.hidden_channels,
            "latent_channels": self.latent_channels,
            "text_layers": self.text_layers,
            "text_heads": self.text_heads,
            "posterior_layers": self.posterior_layers,
            "duration_layers": self.duration_layers,
            "vocoder_initial_channels": self.vocoder_initial_channels,
            "upsample_rates": list(self.upsample_rates),
            "discriminator_scales": list(self.discriminator_scales),
            "discriminator_channels": list(self.discriminator_channels),
            "sample_rate_hz": self.sample_rate_hz,
            "n_fft": self.n_fft,
            "hop_length": self.hop_length,
            "win_length": self.win_length,
            "n_mels": self.n_mels,
            "f_min_hz": self.f_min_hz,
            "f_max_hz": self.f_max_hz,
            "dropout": self.dropout,
        }


@dataclass(frozen=True, slots=True)
class SyntheticStepMetrics:
    """Loss breakdown and parameter/timing snapshot for one training step."""

    generator_total_loss: float
    discriminator_loss: float
    kl_loss: float
    det_duration_loss: float
    stoch_duration_nll: float
    adv_generator_loss: float
    feature_matching_loss: float
    waveform_l1_loss: float
    elapsed_ms: float
    generator_params: int
    discriminator_params: int


@dataclass(frozen=True, slots=True)
class SyntheticInferenceOutput:
    """Waveform output produced without training audio or posterior encoder."""

    waveforms: Tensor
    waveform_lengths: Tensor
    token_durations: Tensor
    frame_lengths: Tensor


def _gaussian_kl_masked(
    post_mean: Tensor,
    post_log_scale: Tensor,
    prior_mean: Tensor,
    prior_log_scale: Tensor,
    valid_mask: Tensor,
) -> Tensor:
    """Closed-form KL(q || p) for diagonal Gaussians over valid [B, T, C] frames."""
    post_var = torch.exp(2.0 * post_log_scale)
    prior_var = torch.exp(2.0 * prior_log_scale)
    kl = (
        (prior_log_scale - post_log_scale)
        + 0.5 * (post_var + (post_mean - prior_mean).square()) / prior_var
        - 0.5
    )
    return kl.masked_select(valid_mask.unsqueeze(-1)).mean()


def _expand_by_durations(values: Tensor, durations: Tensor, text_lengths: Tensor) -> tuple[Tensor, Tensor]:
    """Expand [B, T_text, C] sequences according to integer token durations."""
    batch, _, channels = values.shape
    rows: list[Tensor] = []
    frame_lengths: list[int] = []
    for b in range(batch):
        t_len = int(text_lengths[b].item())
        d = durations[b, :t_len]
        expanded = torch.repeat_interleave(values[b, :t_len, :], d, dim=0)
        rows.append(expanded)
        frame_lengths.append(int(expanded.shape[0]))
    max_frames = max(frame_lengths)
    out = values.new_zeros((batch, max_frames, channels))
    for b, row in enumerate(rows):
        out[b, : row.shape[0], :] = row
    return out, torch.tensor(frame_lengths, dtype=torch.long, device=values.device)


def _align_waveform_pair(
    real_waveforms: Tensor,
    real_lengths: Tensor,
    fake_waveforms: Tensor,
    fake_lengths: Tensor,
) -> tuple[Tensor, Tensor, Tensor]:
    """Crop/zero-pad real and generated [B, 1, S] waveforms to shared valid lengths."""
    shared_lengths = torch.minimum(real_lengths, fake_lengths)
    max_shared = int(shared_lengths.max().item())
    real_out = real_waveforms.new_zeros((real_waveforms.shape[0], 1, max_shared))
    fake_out = fake_waveforms.new_zeros((fake_waveforms.shape[0], 1, max_shared))
    for b in range(real_waveforms.shape[0]):
        length = int(shared_lengths[b].item())
        real_out[b, :, :length] = real_waveforms[b, :, :length]
        fake_out[b, :, :length] = fake_waveforms[b, :, :length]
    return real_out, fake_out, shared_lengths


class ChitraPrototypePipeline(nn.Module):
    """Compose merged CHITRA neural components for synthetic train/infer probes."""

    architecture_id = PROTOTYPE_ARCHITECTURE_ID

    def __init__(
        self,
        config: PrototypeModelConfig,
        *,
        acoustic_stats: AcousticFeatureStats | None = None,
    ) -> None:
        super().__init__()
        self.config = config
        self.acoustic_pipeline = LogMelAcousticPipeline(
            AcousticFrontendConfig(
                sample_rate_hz=config.sample_rate_hz,
                n_fft=config.n_fft,
                hop_length=config.hop_length,
                win_length=config.win_length,
                n_mels=config.n_mels,
                f_min_hz=config.f_min_hz,
                f_max_hz=config.f_max_hz,
                pad_mode="constant",
            ),
            stats=acoustic_stats,
        )
        self.text_encoder = TextEncoder(
            TextEncoderConfig(
                vocab_size=config.vocab_size,
                pad_token_id=config.pad_token_id,
                hidden_channels=config.hidden_channels,
                latent_channels=config.latent_channels,
                num_layers=config.text_layers,
                num_heads=config.text_heads,
                dropout=config.dropout,
            )
        )
        self.posterior_encoder = AudioPosteriorEncoder(
            feature_channels=config.n_mels,
            hidden_channels=config.hidden_channels,
            latent_channels=config.latent_channels,
            num_layers=config.posterior_layers,
            dropout=config.dropout,
        )
        self.duration_predictor = DurationPredictor(
            hidden_channels=config.hidden_channels,
            filter_channels=config.hidden_channels,
            num_layers=config.duration_layers,
            dropout=config.dropout,
        )
        self.stochastic_duration = StochasticDurationModel(
            hidden_channels=config.hidden_channels,
            filter_channels=config.hidden_channels,
            num_layers=config.duration_layers,
            dropout=config.dropout,
        )
        self.vocoder = ChitraWaveformGenerator(
            latent_channels=config.latent_channels,
            upsample_rates=config.upsample_rates,
            initial_channels=config.vocoder_initial_channels,
            output_channels=1,
        )
        self.discriminator = MultiScaleWaveformDiscriminator(
            input_channels=1,
            scales=config.discriminator_scales,
            channels=config.discriminator_channels,
        )

    def generator_modules(self) -> dict[str, nn.Module]:
        return {
            "text_encoder": self.text_encoder,
            "posterior_encoder": self.posterior_encoder,
            "duration_predictor": self.duration_predictor,
            "stochastic_duration": self.stochastic_duration,
            "vocoder": self.vocoder,
        }

    def checkpoint_modules(self) -> dict[str, nn.Module]:
        modules = self.generator_modules()
        modules["discriminator"] = self.discriminator
        return modules

    def parameter_counts(self) -> dict[str, int]:
        gen = sum(p.numel() for m in self.generator_modules().values() for p in m.parameters() if p.requires_grad)
        disc = sum(p.numel() for p in self.discriminator.parameters() if p.requires_grad)
        return {"generator": gen, "discriminator": disc, "total": gen + disc}

    def _alignment_scores(
        self,
        latent: Tensor,
        prior_mean: Tensor,
        prior_log_scale: Tensor,
    ) -> Tensor:
        """Gaussian log-likelihood matrix [B, T_text, T_mel] for monotonic DP."""
        # Expand to [B, T_text, T_mel, C] in float32/64 for small prototype batches.
        inv_var = torch.exp(-2.0 * prior_log_scale).unsqueeze(2)
        diff = latent.unsqueeze(1) - prior_mean.unsqueeze(2)
        log_prob = -0.5 * (diff.square() * inv_var + 2.0 * prior_log_scale.unsqueeze(2) + math.log(2.0 * math.pi))
        return log_prob.sum(dim=-1)

    def training_step(
        self,
        token_ids: Tensor,
        text_lengths: Tensor,
        waveforms: Tensor,
        sample_lengths: Tensor,
        *,
        opt_generator: torch.optim.Optimizer,
        opt_discriminator: torch.optim.Optimizer,
        generator: torch.Generator | None = None,
    ) -> SyntheticStepMetrics:
        """Run one complete discriminator + generator step on a synthetic batch."""
        start = time.perf_counter()

        # 1) Acoustic preprocessing -> posterior encoder
        acoustic_out = self.acoustic_pipeline(waveforms, sample_lengths)
        text_out = self.text_encoder(token_ids, text_lengths)
        post_out = self.posterior_encoder(
            acoustic_out.features,
            acoustic_out.lengths,
            sample=True,
            generator=generator,
        )

        # 2) Detached monotonic alignment & duration targets
        with torch.no_grad():
            scores = self._alignment_scores(
                post_out.latent,
                text_out.prior_mean,
                text_out.prior_log_scale,
            )
            alignment = maximum_monotonic_path(scores, text_lengths, acoustic_out.lengths)
            target_durations = durations_from_alignment(alignment, text_lengths, acoustic_out.lengths)

        # 3) Aligned prior params (KL target) and waveform generation
        aligned_prior_mean = torch.bmm(alignment.transpose(1, 2), text_out.prior_mean)
        aligned_prior_log_scale = torch.bmm(alignment.transpose(1, 2), text_out.prior_log_scale)
        fake_out = self.vocoder(post_out.latent, acoustic_out.lengths)

        real_aligned, fake_aligned, shared_lengths = _align_waveform_pair(
            waveforms.unsqueeze(1),
            sample_lengths,
            fake_out.samples,
            fake_out.lengths,
        )

        # 4) Discriminator update (fake detached)
        opt_discriminator.zero_grad(set_to_none=True)
        real_disc_d = self.discriminator(real_aligned, shared_lengths)
        fake_disc_d = self.discriminator(fake_aligned.detach(), shared_lengths)
        disc_loss = discriminator_hinge_loss(real_disc_d, fake_disc_d)
        disc_loss.backward()
        opt_discriminator.step()

        # 5) Generator update
        opt_generator.zero_grad(set_to_none=True)
        kl_loss = _gaussian_kl_masked(
            post_out.posterior_mean,
            post_out.posterior_log_scale,
            aligned_prior_mean,
            aligned_prior_log_scale,
            acoustic_out.valid_mask,
        )
        det_dur_out = self.duration_predictor(text_out.hidden_states, text_lengths)
        det_dur_loss = duration_prediction_loss(det_dur_out.log_durations, target_durations, text_lengths)
        stoch_dur_out = self.stochastic_duration(text_out.hidden_states, text_lengths)
        stoch_loss = stochastic_duration_nll(stoch_dur_out, target_durations, text_lengths)

        real_disc_g = self.discriminator(real_aligned, shared_lengths)
        fake_disc_g = self.discriminator(fake_aligned, shared_lengths)
        adv_g_loss = generator_hinge_loss(fake_disc_g)
        fm_loss = feature_matching_loss(real_disc_g, fake_disc_g)

        wav_mask = (
            torch.arange(real_aligned.shape[-1], device=real_aligned.device).unsqueeze(0)
            < shared_lengths.unsqueeze(1)
        ).unsqueeze(1)
        wav_l1_loss = F.l1_loss(
            fake_aligned.masked_select(wav_mask),
            real_aligned.masked_select(wav_mask),
        )

        gen_total_loss = (
            kl_loss
            + det_dur_loss
            + stoch_loss
            + adv_g_loss
            + fm_loss
            + wav_l1_loss
        )
        gen_total_loss.backward()
        opt_generator.step()

        elapsed_ms = (time.perf_counter() - start) * 1000.0
        counts = self.parameter_counts()
        return SyntheticStepMetrics(
            generator_total_loss=float(gen_total_loss.detach().cpu().item()),
            discriminator_loss=float(disc_loss.detach().cpu().item()),
            kl_loss=float(kl_loss.detach().cpu().item()),
            det_duration_loss=float(det_dur_loss.detach().cpu().item()),
            stoch_duration_nll=float(stoch_loss.detach().cpu().item()),
            adv_generator_loss=float(adv_g_loss.detach().cpu().item()),
            feature_matching_loss=float(fm_loss.detach().cpu().item()),
            waveform_l1_loss=float(wav_l1_loss.detach().cpu().item()),
            elapsed_ms=elapsed_ms,
            generator_params=counts["generator"],
            discriminator_params=counts["discriminator"],
        )

    @torch.no_grad()
    def synthesize_latents(
        self,
        token_ids: Tensor,
        text_lengths: Tensor,
        *,
        temperature: float = 0.0,
        noise_scale: float = 0.0,
        max_duration: int = 16,
        generator: torch.Generator | None = None,
    ) -> SyntheticInferenceOutput:
        """Run audio-free inference without the posterior encoder or discriminator."""
        text_out = self.text_encoder(token_ids, text_lengths)
        stoch_out = self.stochastic_duration(text_out.hidden_states, text_lengths)
        durations = sample_integer_durations(
            stoch_out,
            text_lengths,
            generator=generator,
            temperature=temperature,
            max_duration=max_duration,
        )
        prior_mean_exp, frame_lengths = _expand_by_durations(
            text_out.prior_mean, durations, text_lengths
        )
        prior_log_scale_exp, _ = _expand_by_durations(
            text_out.prior_log_scale, durations, text_lengths
        )
        if noise_scale > 0.0:
            eps = torch.randn(
                prior_mean_exp.shape,
                dtype=prior_mean_exp.dtype,
                device=prior_mean_exp.device,
                generator=generator,
            )
            latents = prior_mean_exp + float(noise_scale) * torch.exp(prior_log_scale_exp) * eps
            frame_mask = (
                torch.arange(latents.shape[1], device=latents.device).unsqueeze(0)
                < frame_lengths.unsqueeze(1)
            )
            latents = latents.masked_fill(~frame_mask.unsqueeze(-1), 0.0)
        else:
            latents = prior_mean_exp

        wav_out = self.vocoder(latents, frame_lengths)
        return SyntheticInferenceOutput(
            waveforms=wav_out.samples,
            waveform_lengths=wav_out.lengths,
            token_durations=durations,
            frame_lengths=frame_lengths,
        )


__all__ = [
    "PROTOTYPE_ARCHITECTURE_ID",
    "ChitraPrototypePipeline",
    "PrototypeModelConfig",
    "SyntheticInferenceOutput",
    "SyntheticStepMetrics",
]
