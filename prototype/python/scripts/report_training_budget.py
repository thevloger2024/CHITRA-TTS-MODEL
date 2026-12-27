#!/usr/bin/env python3
"""Report caller-supplied CHITRA memory and optional raw-PCM arithmetic."""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict

from chitra_tts.training_budget import (
    estimate_pcm_dataset_storage,
    estimate_training_memory,
    format_bytes,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parameter-count", type=int, required=True)
    parser.add_argument("--parameter-bytes-per-parameter", type=int, required=True)
    parser.add_argument("--optimizer-state-bytes-per-parameter", type=int, required=True)
    parser.add_argument("--gradient-bytes-per-parameter", type=int)

    activation = parser.add_mutually_exclusive_group()
    activation.add_argument("--activation-memory-bytes", type=int)
    activation.add_argument("--activation-bytes-per-sample", type=int)
    parser.add_argument("--batch-size", type=int)

    parser.add_argument("--duration-seconds", help="Optional decimal duration for raw PCM arithmetic.")
    parser.add_argument("--sample-rate-hz", type=int)
    parser.add_argument("--channels", type=int)
    parser.add_argument("--bits-per-sample", type=int)
    parser.add_argument("--format", choices=("text", "json"), default="text")
    return parser


def render_text(memory: object, pcm: object | None) -> str:
    lines = [
        "Training memory (exact arithmetic from supplied inputs; not peak VRAM):",
        f"  Parameters: {format_bytes(memory.parameter_memory_bytes)}",
        f"  Optimizer state: {format_bytes(memory.optimizer_state_memory_bytes)}",
    ]
    if memory.gradient_memory_bytes is None:
        lines.append("  Gradients: unknown (bytes per parameter not supplied)")
    else:
        lines.append(f"  Gradients: {format_bytes(memory.gradient_memory_bytes)}")
    if memory.activation_memory_bytes is None:
        lines.append("  Activations: unknown (activation memory not supplied)")
    else:
        lines.append(f"  Activations: {format_bytes(memory.activation_memory_bytes)}")
    lines.append(f"  Known component subtotal: {format_bytes(memory.known_component_subtotal_bytes)}")
    if memory.unknown_components:
        lines.append("  Unknown components: " + ", ".join(memory.unknown_components))

    if pcm is None:
        lines.append("Raw PCM dataset storage: not requested")
    else:
        lines.extend([
            "Raw uncompressed PCM payload (container/compression overhead excluded):",
            f"  Sample frames per channel: {pcm.sample_frames_per_channel}",
            f"  Bytes per sample frame: {pcm.bytes_per_sample_frame}",
            f"  PCM bytes: {format_bytes(pcm.uncompressed_pcm_bytes)}",
        ])
    lines.extend([
        "Limitations:",
        "  The memory subtotal includes only components explicitly supplied.",
        "  It is not peak RAM/VRAM; framework, CUDA, workspace, allocator fragmentation",
        "  and temporary buffers are excluded. Throughput/training time are unknown.",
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
            batch_size=args.batch_size,
        )

        pcm_values = (
            args.duration_seconds, args.sample_rate_hz, args.channels, args.bits_per_sample
        )
        pcm = None
        if any(value is not None for value in pcm_values):
            if any(value is None for value in pcm_values):
                raise ValueError(
                    "Raw PCM arithmetic requires --duration-seconds, --sample-rate-hz, "
                    "--channels and --bits-per-sample together."
                )
            pcm = estimate_pcm_dataset_storage(
                duration_seconds=args.duration_seconds,
                sample_rate_hz=args.sample_rate_hz,
                channels=args.channels,
                bits_per_sample=args.bits_per_sample,
            )

        if args.format == "json":
            report = {
                "training_memory": asdict(memory),
                "raw_pcm_dataset": None if pcm is None else asdict(pcm),
                "limitations": [
                    "Known memory subtotal includes only explicitly supplied components.",
                    "Not peak RAM/VRAM; excludes framework, CUDA, workspace, allocator fragmentation and temporary buffers.",
                    "Training throughput and duration are unknown and are not estimated.",
                    "Raw PCM excludes container headers, compression and filesystem overhead.",
                ],
            }
            print(json.dumps(report, indent=2))
        else:
            print(render_text(memory, pcm))
        return 0
    except (TypeError, ValueError) as exc:
        parser.error(str(exc))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
