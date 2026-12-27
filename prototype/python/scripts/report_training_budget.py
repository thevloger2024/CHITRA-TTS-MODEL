#!/usr/bin/env python3
"""Print architecture-neutral CHITRA training-memory and PCM-storage estimates."""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

from chitra_tts.training_budget import GIB, estimate_pcm_dataset_storage, estimate_training_memory


def _gib_to_bytes(value: float | None) -> int | None:
    if value is None:
        return None
    if isinstance(value, bool) or not math.isfinite(value) or value < 0:
        raise ValueError("available-memory-gib must be a finite non-negative number")
    return math.floor(value * GIB)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parameters", type=int, required=True, help="Trainable parameter count (planning input).")
    parser.add_argument("--batch-size", type=int, required=True, help="Micro-batch size.")
    parser.add_argument("--parameter-bytes", type=int, default=4, help="Bytes per parameter; default 4 (FP32).")
    parser.add_argument("--gradient-bytes", type=int, help="Bytes per gradient parameter; defaults to parameter bytes.")
    parser.add_argument("--optimizer-state-bytes", type=int, default=8, help="Optimizer state bytes per parameter; default 8 (two FP32 Adam moments).")
    parser.add_argument("--activation-bytes-per-sample", type=int, help="Measured/supplied activation bytes for one sample; required for a peak estimate.")
    parser.add_argument("--workspace-bytes", type=int, default=0, help="Additional measured/supplied workspace bytes.")
    parser.add_argument("--safety-factor", type=float, default=1.25, help="Peak-memory planning margin; must be >= 1.")
    parser.add_argument("--available-memory-gib", type=float, help="Caller-supplied free accelerator/host memory capacity.")
    parser.add_argument("--audio-duration-seconds", type=float, help="Optional aggregate duration of an uncompressed PCM dataset.")
    parser.add_argument("--sample-rate-hz", type=int, default=24000)
    parser.add_argument("--channels", type=int, default=1)
    parser.add_argument("--bits-per-sample", type=int, default=16)
    parser.add_argument("--json-report", type=Path, help="Optional new JSON report path; existing files are never overwritten.")
    args = parser.parse_args(argv)

    try:
        memory = estimate_training_memory(
            parameter_count=args.parameters,
            batch_size=args.batch_size,
            parameter_bytes_per_parameter=args.parameter_bytes,
            gradient_bytes_per_parameter=args.gradient_bytes,
            optimizer_state_bytes_per_parameter=args.optimizer_state_bytes,
            activation_bytes_per_sample=args.activation_bytes_per_sample,
            workspace_bytes=args.workspace_bytes,
            safety_factor=args.safety_factor,
            available_memory_bytes=_gib_to_bytes(args.available_memory_gib),
        )
        dataset = None
        if args.audio_duration_seconds is not None:
            dataset = estimate_pcm_dataset_storage(
                duration_seconds=args.audio_duration_seconds,
                sample_rate_hz=args.sample_rate_hz,
                channels=args.channels,
                bits_per_sample=args.bits_per_sample,
            )
    except ValueError as exc:
        print(f"Invalid estimate input: {exc}", file=sys.stderr)
        return 2

    report = {
        "scope": "Input-driven planning estimate only; no model, dataset, hardware probe, runtime install or training is performed.",
        "training_memory": memory,
        "dataset_storage": dataset,
    }
    rendered = json.dumps(report, indent=2, sort_keys=True)
    print(rendered)

    if args.json_report is not None:
        destination = args.json_report.expanduser()
        if destination.exists():
            print("Report path already exists; no overwrite was performed.", file=sys.stderr)
            return 2
        if not destination.parent.is_dir():
            print("Report folder must already exist.", file=sys.stderr)
            return 2
        try:
            with destination.open("x", encoding="utf-8", newline="") as stream:
                stream.write(rendered + chr(10))
        except OSError as exc:
            print("JSON report write failed: " + type(exc).__name__, file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
