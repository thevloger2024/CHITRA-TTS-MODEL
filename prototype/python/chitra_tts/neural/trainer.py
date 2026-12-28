"""Reproducible training loop, resume engine, and metrics logger for CHITRA.

Supports:
- Seeded random initialization (DEC-022).
- Gradient clipping (`clip_grad_norm_`).
- Optional CUDA mixed precision (`bf16`/`fp16` via `torch.amp.autocast`).
- SHA-256-verified checkpoint save & seamless resume (`checkpoint.py`).
- Privacy-safe JSONL metrics logging (never writes transcripts or sample IDs).
- Bounded `--max-steps` smoke runs and step-rate / memory probes.
"""
from __future__ import annotations

import json
import math
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Sequence

import torch
from torch.nn.utils import clip_grad_norm_

from .batch_collator import ChitraUtteranceSample, collate_hindi_batch
from .checkpoint import load_prototype_checkpoint, save_prototype_checkpoint
from .vits_model import ChitraFullModel


@dataclass(frozen=True, slots=True)
class ChitraTrainConfig:
    """Explicit training hyperparameters (no hidden defaults or cloud fetches)."""

    output_dir: str
    epochs: int = 100
    batch_size: int = 8
    learning_rate: float = 2.0e-4
    betas: tuple[float, float] = (0.8, 0.99)
    weight_decay: float = 0.0
    grad_clip_norm: float = 5.0
    checkpoint_every_steps: int = 500
    log_every_steps: int = 10
    max_steps: int | None = None
    seed: int = 20261227
    device: str = "cpu"
    use_amp: bool = False


@dataclass(frozen=True, slots=True)
class ChitraStepRecord:
    """Aggregated, privacy-safe record for one optimizer step."""

    step: int
    epoch: int
    gen_total: float
    disc_loss: float
    kl_loss: float
    mel_l1_loss: float
    det_dur_loss: float
    stoch_dur_nll: float
    adv_g_loss: float
    fm_loss: float
    wav_l1_loss: float
    step_ms: float
    peak_cuda_mib: float | None


def _batch_slices(
    samples: Sequence[ChitraUtteranceSample],
    batch_size: int,
    *,
    epoch: int,
    seed: int,
) -> list[list[ChitraUtteranceSample]]:
    gen = torch.Generator().manual_seed(seed + epoch)
    order = torch.randperm(len(samples), generator=gen).tolist()
    ordered = [samples[i] for i in order]
    return [ordered[i : i + batch_size] for i in range(0, len(ordered), batch_size)]


def _append_jsonl(path: Path, payload: dict[str, Any]) -> None:
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, sort_keys=True) + "\n")


class ChitraTrainer:
    """Train and resume a ``ChitraFullModel`` locally or on Kaggle GPU."""

    def __init__(self, model: ChitraFullModel, config: ChitraTrainConfig) -> None:
        if config.device == "cuda" and not torch.cuda.is_available():
            raise RuntimeError("CUDA requested but PyTorch reports CUDA unavailable; no CPU fallback.")
        if config.device not in ("cpu", "cuda"):
            raise ValueError("device must be 'cpu' or 'cuda'.")
        self.device = torch.device(config.device)
        self.config = config
        self.model = model.to(self.device)
        self.output_dir = Path(config.output_dir).expanduser().resolve()
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.ckpt_dir = self.output_dir / "checkpoints"
        self.ckpt_dir.mkdir(parents=True, exist_ok=True)
        self.metrics_path = self.output_dir / "metrics.jsonl"

        self.gen_params = [
            p for m in self.model.generator_modules().values() for p in m.parameters()
        ]
        self.disc_params = list(self.model.discriminator.parameters())
        self.opt_generator = torch.optim.AdamW(
            self.gen_params,
            lr=config.learning_rate,
            betas=config.betas,
            weight_decay=config.weight_decay,
        )
        self.opt_discriminator = torch.optim.AdamW(
            self.disc_params,
            lr=config.learning_rate,
            betas=config.betas,
            weight_decay=config.weight_decay,
        )
        self.step = 0
        self.epoch = 0
        self.batch_cursor = 0
        self._sample_generator: torch.Generator | None = None
        self._pending_sample_rng_state: str | None = None

    @staticmethod
    def _encode_rng_state(state: torch.Tensor) -> str:
        return bytes(int(v) for v in state.detach().cpu().to(torch.uint8).tolist()).hex()

    @staticmethod
    def _decode_rng_state(encoded: str) -> torch.Tensor:
        return torch.tensor(list(bytes.fromhex(encoded)), dtype=torch.uint8)

    def save_checkpoint(self, name: str | None = None, *, notes: str = "") -> str:
        ckpt_name = name or f"step-{self.step:07d}"
        cfg: dict[str, Any] = {
            "model": self.model.config.to_dict(),
            "epoch": self.epoch,
            "batch_cursor": self.batch_cursor,
            "batch_size": self.config.batch_size,
            "seed": self.config.seed,
            "learning_rate": self.config.learning_rate,
            "torch_rng_state": self._encode_rng_state(torch.get_rng_state()),
        }
        if self.device.type == "cuda":
            cfg["cuda_rng_state"] = self._encode_rng_state(torch.cuda.get_rng_state(self.device))
        if self._sample_generator is not None:
            cfg["sample_rng_state"] = self._encode_rng_state(self._sample_generator.get_state())

        meta = save_prototype_checkpoint(
            self.ckpt_dir,
            ckpt_name,
            architecture_id=self.model.architecture_id,
            step=self.step,
            config=cfg,
            modules=self.model.checkpoint_modules(),
            optimizers={
                "generator": self.opt_generator,
                "discriminator": self.opt_discriminator,
            },
            notes=notes,
        )
        return meta.weights_sha256

    def resume_from(self, checkpoint_name: str, *, checkpoint_dir: str | Path | None = None) -> int:
        meta = load_prototype_checkpoint(
            checkpoint_dir or self.ckpt_dir,
            checkpoint_name,
            expected_architecture_id=self.model.architecture_id,
            modules=self.model.checkpoint_modules(),
            optimizers={
                "generator": self.opt_generator,
                "discriminator": self.opt_discriminator,
            },
            map_location=self.device,
        )
        saved_batch_size = meta.config.get("batch_size")
        if saved_batch_size is not None and int(saved_batch_size) != self.config.batch_size:
            raise ValueError(
                f"Checkpoint batch_size ({saved_batch_size}) does not match trainer batch_size ({self.config.batch_size})."
            )
        self.step = meta.step
        self.epoch = int(meta.config.get("epoch", 0))
        self.batch_cursor = int(meta.config.get("batch_cursor", 0))
        if isinstance(meta.config.get("torch_rng_state"), str):
            torch.set_rng_state(self._decode_rng_state(meta.config["torch_rng_state"]))
        if self.device.type == "cuda" and isinstance(meta.config.get("cuda_rng_state"), str):
            torch.cuda.set_rng_state(self._decode_rng_state(meta.config["cuda_rng_state"]), self.device)
        sample_rng = meta.config.get("sample_rng_state")
        self._pending_sample_rng_state = sample_rng if isinstance(sample_rng, str) else None
        return self.step

    def train_one_batch(
        self,
        token_ids: torch.Tensor,
        text_lengths: torch.Tensor,
        waveforms: torch.Tensor,
        sample_lengths: torch.Tensor,
        *,
        sample_generator: torch.Generator | None = None,
    ) -> ChitraStepRecord:
        self.model.train()
        start = time.perf_counter()
        if self.device.type == "cuda":
            torch.cuda.reset_peak_memory_stats(self.device)

        amp_enabled = self.config.use_amp and self.device.type == "cuda"
        amp_dtype = torch.bfloat16 if (amp_enabled and torch.cuda.is_bf16_supported()) else torch.float16

        from .adversarial_losses import discriminator_hinge_loss

        with torch.amp.autocast(device_type=self.device.type, dtype=amp_dtype, enabled=amp_enabled):
            state = self.model._forward_shared_training(
                token_ids,
                text_lengths,
                waveforms,
                sample_lengths,
                generator=sample_generator,
            )
            # Step 1: update discriminator using detached fake waveforms.
            real_disc_d = self.model.discriminator(state["real_aligned"], state["shared_lengths"])
            fake_disc_d = self.model.discriminator(state["fake_aligned"].detach(), state["shared_lengths"])
            disc_loss = discriminator_hinge_loss(real_disc_d, fake_disc_d)

        self.opt_discriminator.zero_grad(set_to_none=True)
        disc_loss.backward()
        if self.config.grad_clip_norm > 0:
            clip_grad_norm_(self.disc_params, self.config.grad_clip_norm)
        self.opt_discriminator.step()

        # Step 2: compute generator losses AFTER discriminator weights stepped.
        with torch.amp.autocast(device_type=self.device.type, dtype=amp_dtype, enabled=amp_enabled):
            losses = self.model._compute_generator_losses_from_state(state, disc_loss.detach())

        self.opt_generator.zero_grad(set_to_none=True)
        losses.generator_total.backward()
        if self.config.grad_clip_norm > 0:
            clip_grad_norm_(self.gen_params, self.config.grad_clip_norm)
        self.opt_generator.step()

        if self.device.type == "cuda":
            torch.cuda.synchronize(self.device)
            peak_mib: float | None = round(
                torch.cuda.max_memory_allocated(self.device) / (1024 ** 2), 2
            )
        else:
            peak_mib = None

        self.step += 1
        step_ms = (time.perf_counter() - start) * 1000.0
        record = ChitraStepRecord(
            step=self.step,
            epoch=self.epoch,
            gen_total=float(losses.generator_total.detach().cpu().item()),
            disc_loss=float(losses.discriminator_loss.detach().cpu().item()),
            kl_loss=float(losses.kl_loss.detach().cpu().item()),
            mel_l1_loss=float(losses.mel_l1_loss.detach().cpu().item()),
            det_dur_loss=float(losses.det_duration_loss.detach().cpu().item()),
            stoch_dur_nll=float(losses.stoch_duration_nll.detach().cpu().item()),
            adv_g_loss=float(losses.adv_generator_loss.detach().cpu().item()),
            fm_loss=float(losses.feature_matching_loss.detach().cpu().item()),
            wav_l1_loss=float(losses.waveform_l1_loss.detach().cpu().item()),
            step_ms=round(step_ms, 2),
            peak_cuda_mib=peak_mib,
        )
        for val in (record.gen_total, record.disc_loss, record.kl_loss, record.mel_l1_loss):
            if not math.isfinite(val):
                raise RuntimeError(f"Non-finite loss encountered at step {self.step}.")
        return record

    @torch.no_grad()
    def evaluate(self, val_samples: Sequence[Any]) -> dict[str, float]:
        if not val_samples:
            return {}
        self.model.eval()
        totals = {"val_gen_total": 0.0, "val_disc_loss": 0.0, "val_mel_l1": 0.0, "val_kl": 0.0}
        batches = [
            val_samples[i : i + self.config.batch_size]
            for i in range(0, len(val_samples), self.config.batch_size)
        ]
        used = 0
        for group in batches:
            try:
                batch = collate_hindi_batch(
                    group,
                    pad_token_id=self.model.config.pad_token_id,
                    hop_length=self.model.config.hop_length,
                    device=self.device,
                    skip_unalignable=True,
                    max_token_length=self.model.text_encoder.config.max_sequence_length,
                )
            except ValueError:
                continue
            _, losses = self.model.compute_discriminator_and_generator_losses(
                batch.token_ids,
                batch.text_lengths,
                batch.waveforms,
                batch.sample_lengths,
            )
            totals["val_gen_total"] += float(losses.generator_total.detach().cpu().item())
            totals["val_disc_loss"] += float(losses.discriminator_loss.detach().cpu().item())
            totals["val_mel_l1"] += float(losses.mel_l1_loss.detach().cpu().item())
            totals["val_kl"] += float(losses.kl_loss.detach().cpu().item())
            used += 1
        if used == 0:
            return {}
        count = float(used)
        return {key: round(val / count, 6) for key, val in totals.items()}

    def fit(
        self,
        train_samples: Sequence[Any],
        val_samples: Sequence[Any] = (),
        *,
        save_final_checkpoint: bool = True,
    ) -> list[ChitraStepRecord]:
        if not train_samples:
            raise ValueError("train_samples cannot be empty.")
        history: list[ChitraStepRecord] = []
        if self.config.max_steps is not None and self.step >= self.config.max_steps:
            return history
        model_device = next(self.model.parameters()).device
        rng = torch.Generator(device=model_device).manual_seed(self.config.seed)
        if self._pending_sample_rng_state is not None:
            rng.set_state(self._decode_rng_state(self._pending_sample_rng_state))
            self._pending_sample_rng_state = None
        self._sample_generator = rng
        start_epoch = self.epoch

        for epoch in range(start_epoch, self.config.epochs):
            self.epoch = epoch
            slices = _batch_slices(train_samples, self.config.batch_size, epoch=epoch, seed=self.config.seed)
            start_batch = self.batch_cursor if epoch == start_epoch else 0
            for batch_idx in range(start_batch, len(slices)):
                group = slices[batch_idx]
                self.batch_cursor = batch_idx + 1
                try:
                    batch = collate_hindi_batch(
                        group,
                        pad_token_id=self.model.config.pad_token_id,
                        hop_length=self.model.config.hop_length,
                        device=self.device,
                        skip_unalignable=True,
                        max_token_length=self.model.text_encoder.config.max_sequence_length,
                    )
                except ValueError:
                    continue
                rec = self.train_one_batch(
                    batch.token_ids,
                    batch.text_lengths,
                    batch.waveforms,
                    batch.sample_lengths,
                    sample_generator=rng,
                )
                history.append(rec)
                if self.config.log_every_steps > 0 and rec.step % self.config.log_every_steps == 0:
                    payload = {
                        "event": "train_step",
                        "step": rec.step,
                        "epoch": rec.epoch,
                        "gen_total": round(rec.gen_total, 6),
                        "disc_loss": round(rec.disc_loss, 6),
                        "kl_loss": round(rec.kl_loss, 6),
                        "mel_l1_loss": round(rec.mel_l1_loss, 6),
                        "det_dur_loss": round(rec.det_dur_loss, 6),
                        "stoch_dur_nll": round(rec.stoch_dur_nll, 6),
                        "adv_g_loss": round(rec.adv_g_loss, 6),
                        "fm_loss": round(rec.fm_loss, 6),
                        "wav_l1_loss": round(rec.wav_l1_loss, 6),
                        "step_ms": rec.step_ms,
                        "peak_cuda_mib": rec.peak_cuda_mib,
                    }
                    _append_jsonl(self.metrics_path, payload)
                    print(json.dumps(payload), flush=True)
                if (
                    self.config.checkpoint_every_steps > 0
                    and rec.step % self.config.checkpoint_every_steps == 0
                ):
                    sha = self.save_checkpoint(notes=f"periodic step {rec.step}")
                    print(json.dumps({"event": "checkpoint_saved", "step": rec.step, "sha256": sha[:12]}), flush=True)
                if self.config.max_steps is not None and self.step >= self.config.max_steps:
                    if val_samples:
                        ev = self.evaluate(val_samples)
                        if ev:
                            _append_jsonl(self.metrics_path, {"event": "eval", "step": self.step, **ev})
                    if save_final_checkpoint:
                        self.save_checkpoint(name=f"step-{self.step:07d}-final", notes="max_steps reached")
                    return history
            self.batch_cursor = 0
            if val_samples:
                ev = self.evaluate(val_samples)
                if ev:
                    _append_jsonl(self.metrics_path, {"event": "eval", "step": self.step, **ev})
        self.epoch = self.config.epochs
        self.batch_cursor = 0
        if save_final_checkpoint:
            self.save_checkpoint(name=f"step-{self.step:07d}-final", notes="training complete")
        return history


__all__ = [
    "ChitraStepRecord",
    "ChitraTrainConfig",
    "ChitraTrainer",
]
