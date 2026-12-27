#!/usr/bin/env python3
"""Train the CHITRA-owned custom DEC-022 Hindi TTS model locally or on Kaggle.

Supports two explicit modes:
1. ``--synthetic-smoke``: runs random-tensor steps immediately on CPU/CUDA to
   measure real trainable parameter count, step latency, and peak VRAM without
   touching any dataset or credential.
2. ``--dataset-dir <path>``: loads a validated local Hindi dataset
   (``metadata_train.csv`` and optional ``metadata_validation.csv``), saves the
   exact vocabulary JSON alongside the run, trains from random initialization,
   and persists SHA-256-verified checkpoints for safe resume.

Never prints private transcripts, never downloads models/datasets, and never
falls back silently from CUDA to CPU.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import torch

from chitra_tts.language.text_tokenizer import HindiTextTokenizer
from chitra_tts.neural.batch_collator import (
    ChitraUtteranceSample,
    build_default_hindi_vocabulary,
    load_manifest_samples,
    save_vocabulary_json,
)
from chitra_tts.neural.feature_normalization import AcousticFeatureStats
from chitra_tts.neural.trainer import ChitraTrainConfig, ChitraTrainer
from chitra_tts.neural.vits_model import ChitraFullModel, ChitraFullModelConfig


def _load_stats(path: str | None) -> AcousticFeatureStats | None:
    if not path:
        return None
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    return AcousticFeatureStats(
        mean=tuple(raw["mean"]),
        scale=tuple(raw["scale"]),
        frame_count=int(raw["frame_count"]),
    )


def _synthetic_samples(vocab_size: int, pad_id: int, sample_rate: int, hop: int) -> list[ChitraUtteranceSample]:
    gen = torch.Generator().manual_seed(20261227)
    samples: list[ChitraUtteranceSample] = []
    for idx in range(4):
        tok_len = 8 + idx * 2
        toks = tuple(int(v) for v in torch.randint(1, vocab_size, (tok_len,), generator=gen).tolist() if v != pad_id)
        if not toks:
            toks = (1,)
        wav_len = max(sample_rate // 2, (len(toks) + 4) * hop)
        wav = torch.randn((wav_len,), generator=gen) * 0.05
        samples.append(ChitraUtteranceSample(sample_id=f"synth_{idx}", token_ids=toks, waveform=wav))
    return samples


def main() -> int:
    parser = argparse.ArgumentParser(description="Train CHITRA custom DEC-022 TTS model.")
    parser.add_argument("--output-dir", required=True, help="Directory for checkpoints, vocab JSON and metrics.")
    parser.add_argument("--dataset-dir", help="Validated local Hindi dataset directory.")
    parser.add_argument("--synthetic-smoke", action="store_true", help="Run random-tensor compute/timing probe only.")
    parser.add_argument("--acoustic-stats-json", help="Optional training-split-only Welford stats JSON.")
    parser.add_argument("--resume-checkpoint", help="Checkpoint stem inside <output-dir>/checkpoints.")
    parser.add_argument("--device", choices=("cpu", "cuda"), default="cpu")
    parser.add_argument("--amp", action="store_true", help="Enable CUDA mixed precision (bf16/fp16).")
    parser.add_argument("--epochs", type=int, default=100)
    parser.add_argument("--batch-size", type=int, default=4)
    parser.add_argument("--learning-rate", type=float, default=2.0e-4)
    parser.add_argument("--max-steps", type=int)
    parser.add_argument("--checkpoint-every-steps", type=int, default=500)
    parser.add_argument("--log-every-steps", type=int, default=10)
    parser.add_argument("--seed", type=int, default=20261227)
    parser.add_argument("--hidden-channels", type=int, default=192)
    parser.add_argument("--latent-channels", type=int, default=96)
    parser.add_argument("--sample-rate-hz", type=int, default=22_050)
    parser.add_argument("--n-fft", type=int, default=1024)
    parser.add_argument("--hop-length", type=int, default=256)
    parser.add_argument("--win-length", type=int, default=1024)
    parser.add_argument("--n-mels", type=int, default=80)
    parser.add_argument(
        "--upsample-rates",
        default="8,8,4",
        help="Comma-separated vocoder upsample rates whose product equals --hop-length.",
    )
    args = parser.parse_args()

    if bool(args.synthetic_smoke) == bool(args.dataset_dir):
        raise SystemExit("Pass exactly one of --synthetic-smoke or --dataset-dir.")

    upsample_rates = tuple(int(part.strip()) for part in args.upsample_rates.split(",") if part.strip())
    if not upsample_rates:
        raise SystemExit("--upsample-rates must contain at least one integer.")

    torch.manual_seed(args.seed)
    vocab = build_default_hindi_vocabulary()
    stats = _load_stats(args.acoustic_stats_json)
    model_cfg = ChitraFullModelConfig(
        vocab_size=vocab.vocabulary_size,
        pad_token_id=vocab.pad_id,
        hidden_channels=args.hidden_channels,
        latent_channels=args.latent_channels,
        flow_hidden_channels=args.latent_channels,
        upsample_rates=upsample_rates,
        sample_rate_hz=args.sample_rate_hz,
        n_fft=args.n_fft,
        hop_length=args.hop_length,
        win_length=args.win_length,
        n_mels=args.n_mels,
    )
    model = ChitraFullModel(model_cfg, acoustic_stats=stats)
    out_dir = Path(args.output_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    vocab_path = out_dir / "vocabulary.json"
    if not vocab_path.exists():
        save_vocabulary_json(vocab, vocab_path)

    train_cfg = ChitraTrainConfig(
        output_dir=str(out_dir),
        epochs=args.epochs,
        batch_size=args.batch_size,
        learning_rate=args.learning_rate,
        checkpoint_every_steps=args.checkpoint_every_steps,
        log_every_steps=args.log_every_steps,
        max_steps=args.max_steps if args.max_steps is not None else (2 if args.synthetic_smoke else None),
        seed=args.seed,
        device=args.device,
        use_amp=args.amp,
    )
    trainer = ChitraTrainer(model, train_cfg)
    if args.resume_checkpoint:
        resumed_step = trainer.resume_from(args.resume_checkpoint)
        print(json.dumps({"event": "resumed", "step": resumed_step}))

    if args.synthetic_smoke:
        train_samples = _synthetic_samples(vocab.vocabulary_size, vocab.pad_id, args.sample_rate_hz, args.hop_length)
        val_samples = []
    else:
        tokenizer = HindiTextTokenizer(vocab)
        train_samples = load_manifest_samples(
            args.dataset_dir,
            "metadata_train.csv",
            tokenizer=tokenizer,
            sample_rate_hz=args.sample_rate_hz,
            hop_length=args.hop_length,
            skip_unalignable=True,
        )
        val_path = Path(args.dataset_dir) / "metadata_validation.csv"
        val_samples = (
            load_manifest_samples(
                args.dataset_dir,
                "metadata_validation.csv",
                tokenizer=tokenizer,
                sample_rate_hz=args.sample_rate_hz,
                hop_length=args.hop_length,
                skip_unalignable=True,
            )
            if val_path.is_file()
            else []
        )

    history = trainer.fit(train_samples, val_samples, save_final_checkpoint=not args.synthetic_smoke)
    last = history[-1]
    print(
        json.dumps(
            {
                "mode": "synthetic_smoke" if args.synthetic_smoke else "dataset_training",
                "device": args.device,
                "parameters": model.parameter_counts(),
                "final_step": last.step,
                "gen_total": round(last.gen_total, 6),
                "disc_loss": round(last.disc_loss, 6),
                "mel_l1_loss": round(last.mel_l1_loss, 6),
                "step_ms": last.step_ms,
                "peak_cuda_mib": last.peak_cuda_mib,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
