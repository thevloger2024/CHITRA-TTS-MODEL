#!/usr/bin/env python3
"""Compute training-split-only Welford log-mel normalization stats for CHITRA.

Strictly reads ``metadata_train.csv`` only; never touches validation or held-out
test splits. Refuses to overwrite an existing output JSON file.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import torch

from chitra_tts.language.text_tokenizer import HindiTextTokenizer
from chitra_tts.neural.acoustic_frontend import (
    AcousticFrontendConfig,
    ConfigurableLogMelFrontend,
)
from chitra_tts.neural.batch_collator import (
    build_default_hindi_vocabulary,
    collate_hindi_batch,
    load_manifest_entries,
)
from chitra_tts.neural.feature_normalization import StreamingAcousticFeatureStats


def main() -> int:
    parser = argparse.ArgumentParser(description="Fit CHITRA training-split-only log-mel stats.")
    parser.add_argument("--dataset-dir", required=True, help="Local validated dataset directory.")
    parser.add_argument("--output-json", required=True, help="New output JSON path (never overwritten).")
    parser.add_argument("--sample-rate-hz", type=int, default=22_050)
    parser.add_argument("--n-fft", type=int, default=1024)
    parser.add_argument("--hop-length", type=int, default=256)
    parser.add_argument("--win-length", type=int, default=1024)
    parser.add_argument("--n-mels", type=int, default=80)
    parser.add_argument("--batch-size", type=int, default=32)
    args = parser.parse_args()

    out_path = Path(args.output_json).expanduser().resolve()
    if out_path.exists():
        raise SystemExit(f"Refusing to overwrite existing stats file: {out_path.name}")

    vocab = build_default_hindi_vocabulary()
    tokenizer = HindiTextTokenizer(vocab)
    entries = load_manifest_entries(
        args.dataset_dir,
        "metadata_train.csv",
        tokenizer=tokenizer,
        sample_rate_hz=args.sample_rate_hz,
    )
    print(f"Loaded {len(entries)} training manifest entries; streaming WAVs...", flush=True)
    frontend = ConfigurableLogMelFrontend(
        AcousticFrontendConfig(
            sample_rate_hz=args.sample_rate_hz,
            n_fft=args.n_fft,
            hop_length=args.hop_length,
            win_length=args.win_length,
            n_mels=args.n_mels,
            f_min_hz=0.0,
            f_max_hz=args.sample_rate_hz / 2.0,
            pad_mode="constant",
        )
    )
    acc = StreamingAcousticFeatureStats(num_channels=args.n_mels)
    processed = 0
    with torch.no_grad():
        for i in range(0, len(entries), args.batch_size):
            try:
                batch = collate_hindi_batch(
                    entries[i : i + args.batch_size],
                    pad_token_id=vocab.pad_id,
                    hop_length=args.hop_length,
                    skip_unalignable=True,
                )
            except ValueError:
                continue
            out = frontend(batch.waveforms, batch.sample_lengths)
            acc.update(out.features, out.lengths)
            processed += len(batch.sample_ids)
            if processed % 1000 < args.batch_size:
                print(f"Processed {processed}/{len(entries)} utterances...", flush=True)
    stats = acc.finalize()

    payload = {
        "schema_version": 1,
        "split": "train_only",
        "mean": list(stats.mean),
        "scale": list(stats.scale),
        "frame_count": stats.frame_count,
        "sample_rate_hz": args.sample_rate_hz,
        "n_fft": args.n_fft,
        "hop_length": args.hop_length,
        "win_length": args.win_length,
        "n_mels": args.n_mels,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(out_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2)
        handle.write("\n")
    print(json.dumps({"status": "ok", "utterances": processed, "frames": stats.frame_count}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
