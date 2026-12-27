"""Complete CHITRA-owned VITS-inspired TTS model (DEC-022 from-scratch).

Integrates:
- ``LogMelAcousticPipeline`` (CHI-111)
- ``TextEncoder`` + conditional Gaussian prior (CHI-095)
- ``AudioPosteriorEncoder`` (CHI-096)
- ``LatentNormalizingFlow`` invertible affine coupling flow (CHI-119)
- ``maximum_monotonic_path`` (CHI-096)
- ``DurationPredictor`` + ``durations_from_alignment`` (CHI-097)
- ``StochasticDurationModel`` + sampling (CHI-099)
- ``ChitraWaveformGenerator`` (CHI-096)
- ``MultiScaleWaveformDiscriminator`` + hinge & feature-matching losses (CHI-098)

During training, the forward flow maps posterior latent ``z -> u = f(z)`` for
exact change-of-variables KL divergence against the aligned text prior.
During inference (``synthesize``), NO training audio and NO posterior encoder
are required: prior latents ``u`` are expanded by predicted durations and mapped
through the inverse flow ``z = f^{-1}(u)`` into ``ChitraWaveformGenerator``.

All trainable weights are initialized locally from random values (zero
pretrained weights, zero third-party TTS source).
"""
from __future__ import annotations

import array
import io
import math
import sys
import wave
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
from .coupling_flow import LatentNormalizingFlow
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

FULL_MODEL_ARCHITECTURE_ID = "chitra.vits-inspired.full-custom.v1"


@dataclass(frozen=True, slots=True)
class ChitraFullModelConfig:
    """Explicit hyperparameters for the full CHITRA custom model.

    Defaults provide a practical small-to-medium starting configuration matching
    a 22,050 Hz / 256-hop log-mel acoustic representation (``prod(upsample_rates) == hop_length``).
    Caller may override any dimension for synthetic tests or GPU runs.
    """

    vocab_size: int
    pad_token_id: int = 0
    hidden_channels: int = 192
    latent_channels: int = 96
    text_layers: int = 4
    text_heads: int = 4
    posterior_layers: int = 4
    flow_layers: int = 4
    flow_hidden_channels: int = 96
    duration_layers: int = 2
    vocoder_initial_channels: int = 128
    upsample_rates: tuple[int, ...] = (8, 8, 4)
    discriminator_scales: tuple[int, ...] = (1, 2, 4)
    discriminator_channels: tuple[int, ...] = (32, 64, 128)
    sample_rate_hz: int = 22_050
    n_fft: int = 1024
    hop_length: int = 256
    win_length: int = 1024
    n_mels: int = 80
    f_min_hz: float = 0.0
    f_max_hz: float = 11_025.0
    dropout: float = 0.1
    mel_loss_weight: float = 10.0
    kl_loss_weight: float = 1.0
    dur_loss_weight: float = 1.0
    fm_loss_weight: float = 2.0
    wav_l1_weight: float = 1.0

    def __post_init__(self) -> None:
        if self.latent_channels % 2 != 0:
            raise ValueError("latent_channels must be even for invertible coupling flow.")
        product = 1
        for rate in self.upsample_rates:
            product *= rate
        if product != self.hop_length:
            raise ValueError(
                f"prod(upsample_rates)={product} must equal hop_length={self.hop_length}."
            )

    def to_dict(self) -> dict[str, Any]:
        return {
            "vocab_size": self.vocab_size,
            "pad_token_id": self.pad_token_id,
            "hidden_channels": self.hidden_channels,
            "latent_channels": self.latent_channels,
            "text_layers": self.text_layers,
            "text_heads": self.text_heads,
            "posterior_layers": self.posterior_layers,
            "flow_layers": self.flow_layers,
            "flow_hidden_channels": self.flow_hidden_channels,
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
            "mel_loss_weight": self.mel_loss_weight,
            "kl_loss_weight": self.kl_loss_weight,
            "dur_loss_weight": self.dur_loss_weight,
            "fm_loss_weight": self.fm_loss_weight,
            "wav_l1_weight": self.wav_l1_weight,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ChitraFullModelConfig":
        kwargs = dict(data)
        for key in ("upsample_rates", "discriminator_scales", "discriminator_channels"):
            if key in kwargs:
                kwargs[key] = tuple(kwargs[key])
        return cls(**kwargs)


@dataclass(frozen=True, slots=True)
class ChitraLossBreakdown:
    """Scalar loss values returned by one forward training computation."""

    generator_total: Tensor
    discriminator_loss: Tensor
    kl_loss: Tensor
    mel_l1_loss: Tensor
    det_duration_loss: Tensor
    stoch_duration_nll: Tensor
    adv_generator_loss: Tensor
    feature_matching_loss: Tensor
    waveform_l1_loss: Tensor


@dataclass(frozen=True, slots=True)
class ChitraSynthesisOutput:
    """Inference waveform output generated without training audio or posterior."""

    waveforms: Tensor  # [B, 1, S] in [-1, 1]
    waveform_lengths: Tensor  # [B]
    token_durations: Tensor  # [B, T_text]
    frame_lengths: Tensor  # [B]
    sample_rate_hz: int


def _flow_kl_loss(
    flow_u: Tensor,
    post_log_scale: Tensor,
    aligned_prior_mean: Tensor,
    aligned_prior_log_scale: Tensor,
    log_det_jacobian: Tensor,
    valid_mask: Tensor,
) -> Tensor:
    """Exact change-of-variables KL(q(z|y) || p(f^{-1}(u)|x)) on valid frames.

    KL = E_q [ log q(z|y) - log p_prior(u|x) - log |det df/dz| ].
    Dropped constant terms cancel cleanly between both diagonal Gaussians.
    """
    prior_var = torch.exp(2.0 * aligned_prior_log_scale)
    per_channel = (
        aligned_prior_log_scale
        - post_log_scale
        - 0.5
        + 0.5 * (flow_u - aligned_prior_mean).square() / prior_var
    )
    frame_kl = per_channel.sum(dim=-1) - log_det_jacobian
    masked = frame_kl.masked_select(valid_mask)
    return masked.mean() / float(flow_u.shape[-1])


def _expand_by_durations(values: Tensor, durations: Tensor, text_lengths: Tensor) -> tuple[Tensor, Tensor]:
    batch, _, channels = values.shape
    rows: list[Tensor] = []
    frame_lengths: list[int] = []
    for b in range(batch):
        t_len = int(text_lengths[b].item())
        expanded = torch.repeat_interleave(values[b, :t_len, :], durations[b, :t_len], dim=0)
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
    shared_lengths = torch.minimum(real_lengths, fake_lengths)
    max_shared = int(shared_lengths.max().item())
    real_out = real_waveforms.new_zeros((real_waveforms.shape[0], 1, max_shared))
    fake_out = fake_waveforms.new_zeros((fake_waveforms.shape[0], 1, max_shared))
    for b in range(real_waveforms.shape[0]):
        length = int(shared_lengths[b].item())
        real_out[b, :, :length] = real_waveforms[b, :, :length]
        fake_out[b, :, :length] = fake_waveforms[b, :, :length]
    return real_out, fake_out, shared_lengths


def encode_pcm16_wav_bytes(waveform: Tensor, sample_rate_hz: int) -> bytes:
    """Encode a 1D waveform tensor ``[-1, 1]`` to mono PCM-16 WAV bytes."""
    if waveform.ndim != 1:
        raise ValueError("waveform must be a 1D mono tensor.")
    if not torch.isfinite(waveform).all().item():
        raise ValueError("Cannot encode non-finite waveform samples.")
    clamped = waveform.detach().cpu().clamp(-1.0, 1.0)
    int_samples = (clamped * 32767.0).round().to(torch.int16).tolist()
    pcm = array.array("h", int_samples)
    if sys.byteorder != "little":
        pcm.byteswap()
    buf = io.BytesIO()
    with wave.open(buf, "wb") as writer:
        writer.setnchannels(1)
        writer.setsampwidth(2)
        writer.setframerate(int(sample_rate_hz))
        writer.writeframes(pcm.tobytes())
    return buf.getvalue()


class ChitraFullModel(nn.Module):
    """Full CHITRA-owned custom neural TTS model (random init only)."""

    architecture_id = FULL_MODEL_ARCHITECTURE_ID

    def __init__(
        self,
        config: ChitraFullModelConfig,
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
        self.flow = LatentNormalizingFlow(
            channels=config.latent_channels,
            hidden_channels=config.flow_hidden_channels,
            num_layers=config.flow_layers,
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
            "flow": self.flow,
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
        flow_u: Tensor,
        prior_mean: Tensor,
        prior_log_scale: Tensor,
    ) -> Tensor:
        inv_var = torch.exp(-2.0 * prior_log_scale).unsqueeze(2)
        diff = flow_u.unsqueeze(1) - prior_mean.unsqueeze(2)
        log_prob = -0.5 * (
            diff.square() * inv_var
            + 2.0 * prior_log_scale.unsqueeze(2)
            + math.log(2.0 * math.pi)
        )
        return log_prob.sum(dim=-1)

    def _forward_shared_training(
        self,
        token_ids: Tensor,
        text_lengths: Tensor,
        waveforms: Tensor,
        sample_lengths: Tensor,
        *,
        generator: torch.Generator | None = None,
    ) -> dict[str, Any]:
        acoustic_out = self.acoustic_pipeline(waveforms.float(), sample_lengths)
        text_out = self.text_encoder(token_ids, text_lengths)
        post_out = self.posterior_encoder(
            acoustic_out.features.to(dtype=text_out.hidden_states.dtype),
            acoustic_out.lengths,
            sample=True,
            generator=generator,
        )
        flow_u, log_det = self.flow(post_out.latent, acoustic_out.lengths)

        with torch.no_grad():
            scores = self._alignment_scores(flow_u, text_out.prior_mean, text_out.prior_log_scale)
            alignment = maximum_monotonic_path(scores, text_lengths, acoustic_out.lengths)
            target_durations = durations_from_alignment(alignment, text_lengths, acoustic_out.lengths)

        aligned_prior_mean = torch.bmm(alignment.transpose(1, 2), text_out.prior_mean)
        aligned_prior_log_scale = torch.bmm(alignment.transpose(1, 2), text_out.prior_log_scale)

        fake_out = self.vocoder(post_out.latent, acoustic_out.lengths)
        real_aligned, fake_aligned, shared_lengths = _align_waveform_pair(
            waveforms.unsqueeze(1).to(dtype=fake_out.samples.dtype),
            sample_lengths,
            fake_out.samples,
            fake_out.lengths,
        )
        return {
            "acoustic_out": acoustic_out,
            "text_out": text_out,
            "post_out": post_out,
            "flow_u": flow_u,
            "log_det": log_det,
            "target_durations": target_durations,
            "aligned_prior_mean": aligned_prior_mean,
            "aligned_prior_log_scale": aligned_prior_log_scale,
            "real_aligned": real_aligned,
            "fake_aligned": fake_aligned,
            "shared_lengths": shared_lengths,
            "text_lengths": text_lengths,
        }

    def compute_discriminator_and_generator_losses(
        self,
        token_ids: Tensor,
        text_lengths: Tensor,
        waveforms: Tensor,
        sample_lengths: Tensor,
        *,
        generator: torch.Generator | None = None,
    ) -> tuple[Tensor, ChitraLossBreakdown]:
        """Compute both discriminator and generator losses (read-only / eval)."""
        state = self._forward_shared_training(
            token_ids, text_lengths, waveforms, sample_lengths, generator=generator
        )
        real_disc_d = self.discriminator(state["real_aligned"], state["shared_lengths"])
        fake_disc_d = self.discriminator(state["fake_aligned"].detach(), state["shared_lengths"])
        disc_loss = discriminator_hinge_loss(real_disc_d, fake_disc_d)
        losses = self._compute_generator_losses_from_state(state, disc_loss.detach())
        return disc_loss, losses

    def _compute_generator_losses_from_state(
        self,
        state: dict[str, Any],
        detached_disc_loss: Tensor,
    ) -> ChitraLossBreakdown:
        acoustic_out = state["acoustic_out"]
        text_out = state["text_out"]
        post_out = state["post_out"]
        real_aligned = state["real_aligned"]
        fake_aligned = state["fake_aligned"]
        shared_lengths = state["shared_lengths"]
        target_durations = state["target_durations"]
        text_lengths = state["text_lengths"]

        kl_loss = _flow_kl_loss(
            state["flow_u"],
            post_out.posterior_log_scale,
            state["aligned_prior_mean"],
            state["aligned_prior_log_scale"],
            state["log_det"],
            acoustic_out.valid_mask,
        )
        det_out = self.duration_predictor(text_out.hidden_states, text_lengths)
        det_dur_loss = duration_prediction_loss(det_out.log_durations, target_durations, text_lengths)
        stoch_out = self.stochastic_duration(text_out.hidden_states, text_lengths)
        stoch_loss = stochastic_duration_nll(stoch_out, target_durations, text_lengths)

        # Mel-spectrogram reconstruction loss (STFT requires float32 under AMP).
        real_mel_out = self.acoustic_pipeline(real_aligned.squeeze(1).float(), shared_lengths)
        fake_mel_out = self.acoustic_pipeline(fake_aligned.squeeze(1).float(), shared_lengths)
        shared_mel_frames = torch.minimum(real_mel_out.lengths, fake_mel_out.lengths)
        max_mel = int(shared_mel_frames.max().item())
        mel_pos = torch.arange(max_mel, device=real_mel_out.features.device).unsqueeze(0)
        mel_mask = (mel_pos < shared_mel_frames.unsqueeze(1)).unsqueeze(-1)
        mel_l1 = F.l1_loss(
            fake_mel_out.features[:, :max_mel, :].masked_select(mel_mask),
            real_mel_out.features[:, :max_mel, :].masked_select(mel_mask),
        )

        real_disc_g = self.discriminator(real_aligned, shared_lengths)
        fake_disc_g = self.discriminator(fake_aligned, shared_lengths)
        adv_g_loss = generator_hinge_loss(fake_disc_g)
        fm_loss = feature_matching_loss(real_disc_g, fake_disc_g)

        wav_pos = torch.arange(real_aligned.shape[-1], device=real_aligned.device).unsqueeze(0)
        wav_mask = (wav_pos < shared_lengths.unsqueeze(1)).unsqueeze(1)
        wav_l1 = F.l1_loss(
            fake_aligned.masked_select(wav_mask),
            real_aligned.masked_select(wav_mask),
        )

        cfg = self.config
        gen_total = (
            cfg.kl_loss_weight * kl_loss
            + cfg.mel_loss_weight * mel_l1
            + cfg.dur_loss_weight * (det_dur_loss + stoch_loss)
            + adv_g_loss
            + cfg.fm_loss_weight * fm_loss
            + cfg.wav_l1_weight * wav_l1
        )
        return ChitraLossBreakdown(
            generator_total=gen_total,
            discriminator_loss=detached_disc_loss,
            kl_loss=kl_loss.detach(),
            mel_l1_loss=mel_l1.detach(),
            det_duration_loss=det_dur_loss.detach(),
            stoch_duration_nll=stoch_loss.detach(),
            adv_generator_loss=adv_g_loss.detach(),
            feature_matching_loss=fm_loss.detach(),
            waveform_l1_loss=wav_l1.detach(),
        )

    @torch.no_grad()
    def synthesize(
        self,
        token_ids: Tensor,
        text_lengths: Tensor,
        *,
        duration_temperature: float = 0.0,
        noise_scale: float = 0.0,
        max_duration: int = 32,
        generator: torch.Generator | None = None,
    ) -> ChitraSynthesisOutput:
        """Generate waveforms strictly from text tokens via inverse coupling flow."""
        text_out = self.text_encoder(token_ids, text_lengths)
        stoch_out = self.stochastic_duration(text_out.hidden_states, text_lengths)
        durations = sample_integer_durations(
            stoch_out,
            text_lengths,
            generator=generator,
            temperature=duration_temperature,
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
            frame_mask = (
                torch.arange(prior_mean_exp.shape[1], device=prior_mean_exp.device).unsqueeze(0)
                < frame_lengths.unsqueeze(1)
            )
            prior_u = (prior_mean_exp + float(noise_scale) * torch.exp(prior_log_scale_exp) * eps).masked_fill(
                ~frame_mask.unsqueeze(-1), 0.0
            )
        else:
            prior_u = prior_mean_exp

        # Inverse normalizing flow maps prior space u -> acoustic latent space z.
        latents = self.flow.inverse(prior_u, frame_lengths)
        wav_out = self.vocoder(latents, frame_lengths)
        return ChitraSynthesisOutput(
            waveforms=wav_out.samples,
            waveform_lengths=wav_out.lengths,
            token_durations=durations,
            frame_lengths=frame_lengths,
            sample_rate_hz=self.config.sample_rate_hz,
        )


__all__ = [
    "FULL_MODEL_ARCHITECTURE_ID",
    "ChitraFullModel",
    "ChitraFullModelConfig",
    "ChitraLossBreakdown",
    "ChitraSynthesisOutput",
    "encode_pcm16_wav_bytes",
]
