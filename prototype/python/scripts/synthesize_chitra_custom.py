#!/usr/bin/env python3
"""Offline Devanagari Hindi inference CLI for a local CHITRA custom checkpoint.

Strictly enforces:
- Devanagari Hindi (``hi-IN``) input only via ``HindiTextTokenizer``.
- SHA-256-verified local checkpoint loading (``weights_only=True``).
- Exclusive-create WAV output (refuses to overwrite existing files).
- No transcript text printed to stdout/stderr.
- No network access, downloads, or fallback voices.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import torch

from chitra_tts.language.text_tokenizer import HindiTextTokenizer
from chitra_tts.neural.batch_collator import load_vocabulary_json
from chitra_tts.neural.checkpoint import _read_and_verify_metadata, load_prototype_checkpoint
from chitra_tts.neural.vits_model import (
    FULL_MODEL_ARCHITECTURE_ID,
    ChitraFullModel,
    ChitraFullModelConfig,
    encode_pcm16_wav_bytes,
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Synthesize Hindi WAV from a local CHITRA checkpoint.")
    parser.add_argument("--checkpoint-dir", required=True, help="Directory holding <name>.pt and <name>.meta.json.")
    parser.add_argument("--checkpoint-name", required=True, help="Checkpoint stem name.")
    parser.add_argument("--vocabulary-json", required=True, help="Saved vocabulary.json from the training run.")
    text_group = parser.add_mutually_exclusive_group(required=True)
    text_group.add_argument("--text", help="Devanagari Hindi text to synthesize.")
    text_group.add_argument("--text-file", help="UTF-8 file containing Devanagari Hindi text.")
    parser.add_argument("--output-wav", required=True, help="New output WAV path (never overwritten).")
    parser.add_argument("--device", choices=("cpu", "cuda"), default="cpu")
    parser.add_argument("--duration-temperature", type=float, default=0.0)
    parser.add_argument("--noise-scale", type=float, default=0.0)
    parser.add_argument("--seed", type=int, default=20261227)
    args = parser.parse_args()

    if args.device == "cuda" and not torch.cuda.is_available():
        raise SystemExit("CUDA requested but unavailable; no CPU fallback used.")

    out_wav = Path(args.output_wav).expanduser().resolve()
    if out_wav.exists():
        raise SystemExit(f"Refusing to overwrite existing output WAV: {out_wav.name}")

    raw_text = args.text if args.text is not None else Path(args.text_file).read_text(encoding="utf-8").strip()
    vocab = load_vocabulary_json(args.vocabulary_json)
    tokenizer = HindiTextTokenizer(vocab)
    tokenized = tokenizer.tokenize(raw_text, "hi-IN")
    if tokenized.token_count < 1:
        raise SystemExit("Tokenized Hindi input is empty.")

    ckpt_dir = Path(args.checkpoint_dir).expanduser().resolve()
    _, meta = _read_and_verify_metadata(
        ckpt_dir,
        args.checkpoint_name,
        expected_architecture_id=FULL_MODEL_ARCHITECTURE_ID,
    )
    model_cfg = ChitraFullModelConfig.from_dict(meta.config["model"])
    model = ChitraFullModel(model_cfg).to(args.device)
    load_prototype_checkpoint(
        ckpt_dir,
        args.checkpoint_name,
        expected_architecture_id=FULL_MODEL_ARCHITECTURE_ID,
        modules=model.checkpoint_modules(),
        map_location=args.device,
    )
    model.eval()

    tokens = torch.tensor([tokenized.token_ids], dtype=torch.long, device=args.device)
    lengths = torch.tensor([tokenized.token_count], dtype=torch.long, device=args.device)
    gen = torch.Generator(device=tokens.device).manual_seed(args.seed)
    output = model.synthesize(
        tokens,
        lengths,
        duration_temperature=args.duration_temperature,
        noise_scale=args.noise_scale,
        generator=gen,
    )
    valid_len = int(output.waveform_lengths[0].item())
    wav_1d = output.waveforms[0, 0, :valid_len]
    wav_bytes = encode_pcm16_wav_bytes(wav_1d, output.sample_rate_hz)

    out_wav.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(out_wav, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as handle:
        handle.write(wav_bytes)

    print(
        json.dumps(
            {
                "status": "ok",
                "output_wav": out_wav.name,
                "sample_rate_hz": output.sample_rate_hz,
                "duration_seconds": round(valid_len / float(output.sample_rate_hz), 3),
                "checkpoint_step": meta.step,
            }
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
