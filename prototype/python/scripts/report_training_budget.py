#!/usr/bin/env python3
"""Report architecture-neutral CHITRA memory and raw-PCM storage estimates."""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from decimal import Decimal, InvalidOperation, ROUND_FLOOR
from pathlib import Path

from chitra_tts.training_budget import (
    GIB,
    estimate_pcm_dataset_storage,
    estimate_training_memory,
    format_bytes,
)


def _gib_to_bytes(value: str | None) -> int | None:
    if value is None:
        return None
    try:
        gib = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError("available-memory-gib must be a decimal number.") from exc
    if not gib.is_finite() or gib < 0:
        raise ValueError("available-memory-gib must be finite and non-negative.")
    return int((gib * GIB).to_integral_value(rounding=ROUND_FLOOR))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parameter-count", "--parameters", dest="parameter_count", type=int, required=True)
    parser.add_argument("--parameter-bytes-per-parameter", "--parameter-bytes", dest="parameter_bytes_per_parameter", type=int, default=4)
    parser.add_argument("--optimizer-state-bytes-per-parameter", "--optimizer-state-bytes", dest="optimizer_state_bytes_per_parameter", type=int, default=8)
    parser.add_argument("--gradient-bytes-per-parameter", "--gradient-bytes", dest="gradient_bytes_per_parameter", type=int)
    activation = parser.add_mutually_exclusive_group()
    activation.add_argument("--activation-memory-bytes", type=int)
    activation.add_argument("--activation-bytes-per-sample", type=int)
    parser.add_argument("--batch-size", type=int, default=1)
    parser.add_argument("--workspace-bytes", type=int, default=0)
    parser.add_argument("--safety-factor", default="1.25")
    parser.add_argument("--available-memory-gib", help="Caller-supplied capacity; hardware is not probed.")
    parser.add_argument("--duration-seconds", "--audio-duration-seconds", dest="duration_seconds")
    parser.add_argument("--sample-rate-hz", type=int, default=24_000)
    parser.add_argument("--channels", type=int, default=1)
    parser.add_argument("--bits-per-sample", type=int, default=16)
    parser.add_argument("--storage-margin-factor", default="1.10")
    parser.add_argument("--format", choices=("text", "json"), default="json")
    parser.add_argument("--json-report", type=Path, help="New JSON file only; an existing file is never overwritten.")
    return parser


def render_text(memory: object, pcm: object | None) -> str:
    lines = [
        "Training-memory planning estimate (not a peak hardware requirement):",
        f"  Parameters: {format_bytes(memory.parameter_memory_bytes)}",
        f"  Gradients: {format_bytes(memory.gradient_memory_bytes)}",
        f"  Optimizer state: {format_bytes(memory.optimizer_state_memory_bytes)}",
        f"  Workspace: {format_bytes(memory.workspace_bytes)}",
    ]
    if memory.activation_memory_bytes is None:
        lines.append("  Activations: unknown (not supplied)")
    else:
        lines.append(f"  Activations: {format_bytes(memory.activation_memory_bytes)}")
    lines.append(f"  Known component subtotal: {format_bytes(memory.known_component_subtotal_bytes)}")
    if memory.estimated_peak_memory_bytes is None:
        lines.append("  Peak estimate: unknown (activation memory not supplied)")
    else:
        lines.append(f"  Estimated peak with safety factor: {format_bytes(memory.estimated_peak_memory_bytes)}")
    lines.append(f"  Capacity assessment: {memory.capacity_assessment}")

    if pcm is None:
        lines.append("Raw PCM dataset storage: not requested")
    else:
        lines.extend([
            "Raw uncompressed PCM payload:",
            f"  Sample frames per channel: {pcm.sample_frames_per_channel}",
            f"  Bytes per sample frame: {pcm.bytes_per_sample_frame}",
            f"  PCM payload: {format_bytes(pcm.uncompressed_pcm_bytes)}",
            f"  With storage margin: {format_bytes(pcm.estimated_bytes_with_margin)}",
        ])
    lines.extend([
        "Limitations:",
        "  Capacity comparison uses only caller-supplied free memory; it does not guarantee training success.",
        "  Framework/CUDA contexts, extra workspaces, fragmentation and temporary buffers may be absent.",
        "  No hardware probe, private dataset inspection, throughput or training-time estimate is performed.",
    ])
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        memory = estimate_training_memory(
            parameter_count=args.parameter_count,
            parameter_bytes_per_parameter=args.parameter_bytes_per_parameter,
            optimizer_state_bytes_per_parameter=args.optimizer_state_bytes_per_parameter,
            gradient_bytes_per_parameter=args.gradient_bytes_per_parameter,
            activation_memory_bytes=args.activation_memory_bytes,
            activation_bytes_per_sample=args.activation_bytes_per_sample,
            batch_size=args.batch_size if args.activation_bytes_per_sample is not None else None,
            workspace_bytes=args.workspace_bytes,
            safety_factor=args.safety_factor,
            available_memory_bytes=_gib_to_bytes(args.available_memory_gib),
        )
        pcm = None
        if args.duration_seconds is not None:
            pcm = estimate_pcm_dataset_storage(
                duration_seconds=args.duration_seconds,
                sample_rate_hz=args.sample_rate_hz,
                channels=args.channels,
                bits_per_sample=args.bits_per_sample,
                storage_margin_factor=args.storage_margin_factor,
            )
        report = {
            "training_memory": asdict(memory),
            "raw_pcm_dataset": None if pcm is None else asdict(pcm),
            "limitations": [
                "Known component subtotal is arithmetic from supplied assumptions only.",
                "Peak estimate is withheld without activation memory (not peak RAM/VRAM); framework/runtime allocations may differ.",
                "Capacity assessment is a comparison with caller-supplied memory, not a training-success guarantee.",
                "Raw PCM excludes container headers, compression and filesystem overhead.",
                "No hardware probe, private data inspection, model download, training or synthesis is performed.",
            ],
        }
        rendered = json.dumps(report, indent=2, sort_keys=True)
        print(rendered if args.format == "json" else render_text(memory, pcm))

        if args.json_report is not None:
            destination = args.json_report.expanduser()
            if destination.exists():
                print("Report path already exists; the existing report was not overwritten.", file=sys.stderr)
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
    except (TypeError, ValueError) as exc:
        parser.error(str(exc))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
