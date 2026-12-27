"""Architecture-neutral resource estimates for CHITRA training experiments.

All estimates are driven by explicit numeric inputs. This module does not inspect
private datasets, choose a model architecture, install a runtime, or start training.
"""
from __future__ import annotations

import math
from decimal import Decimal, ROUND_CEILING
from typing import Any


GIB = 1024 ** 3


def _positive_int(name: str, value: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError(f"{name} must be a positive integer")
    return value


def _non_negative_int(name: str, value: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(f"{name} must be a non-negative integer")
    return value


def _safety_factor(value: float) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("safety_factor must be a finite number >= 1.0")
    factor = float(value)
    if not math.isfinite(factor) or factor < 1.0:
        raise ValueError("safety_factor must be a finite number >= 1.0")
    return factor


def _ceil_product(*values: int | float) -> int:
    """Multiply decimal representations of numeric inputs without float drift."""
    product = Decimal(1)
    for value in values:
        product *= Decimal(str(value))
    return int(product.to_integral_value(rounding=ROUND_CEILING))


def estimate_training_memory(
    *,
    parameter_count: int,
    batch_size: int,
    parameter_bytes_per_parameter: int = 4,
    gradient_bytes_per_parameter: int | None = None,
    optimizer_state_bytes_per_parameter: int = 8,
    activation_bytes_per_sample: int | None = None,
    workspace_bytes: int = 0,
    safety_factor: float = 1.25,
    available_memory_bytes: int | None = None,
) -> dict[str, Any]:
    """Estimate known training-state memory and, when supplied, peak memory.

    The default 16 bytes/parameter is a planning assumption for FP32 parameters
    (4 B), FP32 gradients (4 B), and two FP32 Adam moments (8 B). It is not a
    framework guarantee. Activation memory must be measured or supplied by the
    caller; without it, a complete peak estimate and capacity verdict are omitted.
    """
    count = _positive_int("parameter_count", parameter_count)
    batch = _positive_int("batch_size", batch_size)
    parameter_bytes = _positive_int(
        "parameter_bytes_per_parameter", parameter_bytes_per_parameter
    )
    gradient_bytes = (
        parameter_bytes
        if gradient_bytes_per_parameter is None
        else _positive_int("gradient_bytes_per_parameter", gradient_bytes_per_parameter)
    )
    optimizer_bytes = _non_negative_int(
        "optimizer_state_bytes_per_parameter", optimizer_state_bytes_per_parameter
    )
    activation_per_sample = (
        None
        if activation_bytes_per_sample is None
        else _non_negative_int("activation_bytes_per_sample", activation_bytes_per_sample)
    )
    workspace = _non_negative_int("workspace_bytes", workspace_bytes)
    factor = _safety_factor(safety_factor)
    available = (
        None
        if available_memory_bytes is None
        else _non_negative_int("available_memory_bytes", available_memory_bytes)
    )

    parameter_memory = count * parameter_bytes
    gradient_memory = count * gradient_bytes
    optimizer_memory = count * optimizer_bytes
    activation_memory = (
        None if activation_per_sample is None else activation_per_sample * batch
    )
    known_floor = parameter_memory + gradient_memory + optimizer_memory + workspace

    estimated_peak = None
    capacity = "UNKNOWN"
    if activation_memory is not None:
        estimated_peak = _ceil_product(known_floor + activation_memory, factor)
        if available is not None:
            capacity = (
                "WITHIN_REPORTED_MEMORY"
                if estimated_peak <= available
                else "EXCEEDS_REPORTED_MEMORY"
            )

    return {
        "assumptions": {
            "parameter_count": count,
            "batch_size": batch,
            "parameter_bytes_per_parameter": parameter_bytes,
            "gradient_bytes_per_parameter": gradient_bytes,
            "optimizer_state_bytes_per_parameter": optimizer_bytes,
            "activation_bytes_per_sample": activation_per_sample,
            "workspace_bytes": workspace,
            "safety_factor": factor,
            "available_memory_bytes": available,
        },
        "memory_bytes": {
            "parameters": parameter_memory,
            "gradients": gradient_memory,
            "optimizer_state": optimizer_memory,
            "activations": activation_memory,
            "workspace": workspace,
            "known_floor_without_activations": known_floor,
            "estimated_peak_with_safety_factor": estimated_peak,
        },
        "capacity_assessment": capacity,
        "limitations": [
            "Parameter and optimizer memory are arithmetic estimates from caller-supplied assumptions.",
            "The default 16 bytes/parameter assumes FP32 parameters, FP32 gradients and two FP32 Adam moments.",
            "Peak memory is unavailable unless activation bytes per sample are supplied.",
            "Framework workspaces, fragmentation, mixed-precision master weights and other buffers may differ.",
            "A memory estimate is not evidence that a model will train successfully or quickly.",
        ],
    }


def estimate_pcm_dataset_storage(
    *,
    duration_seconds: float,
    sample_rate_hz: int,
    channels: int = 1,
    bits_per_sample: int = 16,
    storage_margin_factor: float = 1.10,
) -> dict[str, Any]:
    """Estimate uncompressed PCM payload storage from aggregate audio duration."""
    if isinstance(duration_seconds, bool) or not isinstance(duration_seconds, (int, float)):
        raise ValueError("duration_seconds must be a finite positive number")
    duration = float(duration_seconds)
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("duration_seconds must be a finite positive number")

    rate = _positive_int("sample_rate_hz", sample_rate_hz)
    channel_count = _positive_int("channels", channels)
    bit_depth = _positive_int("bits_per_sample", bits_per_sample)
    if bit_depth % 8:
        raise ValueError("bits_per_sample must be divisible by 8")
    margin = _safety_factor(storage_margin_factor)

    payload = _ceil_product(duration, rate, channel_count, bit_depth // 8)
    return {
        "assumptions": {
            "duration_seconds": duration,
            "sample_rate_hz": rate,
            "channels": channel_count,
            "bits_per_sample": bit_depth,
            "storage_margin_factor": margin,
        },
        "uncompressed_pcm_payload_bytes": payload,
        "estimated_bytes_with_margin": _ceil_product(payload, margin),
        "format_assumption": "Uncompressed PCM payload; container, filesystem and compression effects are not measured.",
        "limitations": [
            "This estimates storage only, not dataset quality, transcript accuracy, licensing, speaker permission or training suitability.",
            "Compressed formats and file-system overhead are not modelled.",
            "Aggregate duration does not imply sufficient phonetic or speaker coverage.",
        ],
    }
