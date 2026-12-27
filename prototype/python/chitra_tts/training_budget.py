"""Architecture-neutral, exact-input resource arithmetic for CHITRA planning.

This module estimates only the components explicitly supplied by the caller.
It does not estimate peak VRAM, framework workspaces, throughput or training time.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from typing import TypeAlias

DurationInput: TypeAlias = Decimal | int | str


@dataclass(frozen=True)
class TrainingMemoryEstimate:
    """Exact byte arithmetic for user-supplied training-memory components."""

    parameter_count: int
    parameter_bytes_per_parameter: int
    optimizer_state_bytes_per_parameter: int
    gradient_bytes_per_parameter: int | None
    activation_memory_bytes: int | None
    activation_bytes_per_sample: int | None
    batch_size: int | None
    parameter_memory_bytes: int
    optimizer_state_memory_bytes: int
    gradient_memory_bytes: int | None
    known_component_subtotal_bytes: int
    unknown_components: tuple[str, ...]


@dataclass(frozen=True)
class PcmDatasetEstimate:
    """Exact uncompressed interleaved PCM storage for one supplied duration."""

    duration_seconds: str
    sample_rate_hz: int
    channels: int
    bits_per_sample: int
    sample_frames_per_channel: int
    bytes_per_sample_frame: int
    uncompressed_pcm_bytes: int


def _strict_int(name: str, value: object, *, minimum: int) -> int:
    """Require an actual int (not bool, float or a coercible string)."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer.")
    if value < minimum:
        raise ValueError(f"{name} must be at least {minimum}.")
    return value


def estimate_training_memory(
    *,
    parameter_count: int,
    parameter_bytes_per_parameter: int,
    optimizer_state_bytes_per_parameter: int,
    gradient_bytes_per_parameter: int | None = None,
    activation_memory_bytes: int | None = None,
    activation_bytes_per_sample: int | None = None,
    batch_size: int | None = None,
) -> TrainingMemoryEstimate:
    """Calculate known memory components without guessing omitted components.

    Parameter and optimizer-state byte widths are mandatory caller inputs.
    Gradient and activation storage remain unknown unless explicitly supplied.
    Activations may be supplied as a direct byte total, or as bytes per sample
    multiplied by an explicit batch size.
    """
    parameter_count = _strict_int("parameter_count", parameter_count, minimum=1)
    parameter_bytes_per_parameter = _strict_int(
        "parameter_bytes_per_parameter", parameter_bytes_per_parameter, minimum=1
    )
    optimizer_state_bytes_per_parameter = _strict_int(
        "optimizer_state_bytes_per_parameter",
        optimizer_state_bytes_per_parameter,
        minimum=0,
    )
    if gradient_bytes_per_parameter is not None:
        gradient_bytes_per_parameter = _strict_int(
            "gradient_bytes_per_parameter", gradient_bytes_per_parameter, minimum=0
        )

    if activation_memory_bytes is not None and activation_bytes_per_sample is not None:
        raise ValueError(
            "Provide activation_memory_bytes or activation_bytes_per_sample, not both."
        )
    if activation_bytes_per_sample is not None:
        activation_bytes_per_sample = _strict_int(
            "activation_bytes_per_sample", activation_bytes_per_sample, minimum=0
        )
        if batch_size is None:
            raise ValueError("batch_size is required with activation_bytes_per_sample.")
        batch_size = _strict_int("batch_size", batch_size, minimum=1)
        resolved_activation_bytes = activation_bytes_per_sample * batch_size
    else:
        if batch_size is not None:
            raise ValueError("batch_size is only valid with activation_bytes_per_sample.")
        resolved_activation_bytes = None
        if activation_memory_bytes is not None:
            resolved_activation_bytes = _strict_int(
                "activation_memory_bytes", activation_memory_bytes, minimum=0
            )

    parameter_memory_bytes = parameter_count * parameter_bytes_per_parameter
    optimizer_state_memory_bytes = parameter_count * optimizer_state_bytes_per_parameter
    gradient_memory_bytes = (
        None
        if gradient_bytes_per_parameter is None
        else parameter_count * gradient_bytes_per_parameter
    )

    subtotal = parameter_memory_bytes + optimizer_state_memory_bytes
    unknown_components: list[str] = []
    if gradient_memory_bytes is None:
        unknown_components.append("gradient_memory")
    else:
        subtotal += gradient_memory_bytes
    if resolved_activation_bytes is None:
        unknown_components.append("activation_memory")
    else:
        subtotal += resolved_activation_bytes

    return TrainingMemoryEstimate(
        parameter_count=parameter_count,
        parameter_bytes_per_parameter=parameter_bytes_per_parameter,
        optimizer_state_bytes_per_parameter=optimizer_state_bytes_per_parameter,
        gradient_bytes_per_parameter=gradient_bytes_per_parameter,
        activation_memory_bytes=resolved_activation_bytes,
        activation_bytes_per_sample=activation_bytes_per_sample,
        batch_size=batch_size,
        parameter_memory_bytes=parameter_memory_bytes,
        optimizer_state_memory_bytes=optimizer_state_memory_bytes,
        gradient_memory_bytes=gradient_memory_bytes,
        known_component_subtotal_bytes=subtotal,
        unknown_components=tuple(unknown_components),
    )


def _decimal_duration(value: DurationInput) -> Decimal:
    if isinstance(value, bool) or isinstance(value, float):
        raise TypeError(
            "duration_seconds must be Decimal, int or decimal string; floats are not accepted."
        )
    if not isinstance(value, (Decimal, int, str)):
        raise TypeError("duration_seconds must be Decimal, int or decimal string.")
    try:
        duration = value if isinstance(value, Decimal) else Decimal(value)
    except (InvalidOperation, ValueError) as exc:
        raise ValueError("duration_seconds must be a valid decimal value.") from exc
    if not duration.is_finite():
        raise ValueError("duration_seconds must be finite.")
    if duration < 0:
        raise ValueError("duration_seconds must not be negative.")
    return duration


def estimate_pcm_dataset_storage(
    *,
    duration_seconds: DurationInput,
    sample_rate_hz: int,
    channels: int,
    bits_per_sample: int,
) -> PcmDatasetEstimate:
    """Calculate raw uncompressed PCM bytes for an exact duration and format.

    Duration × sample rate must yield a whole sample-frame count. This is raw
    PCM payload size only; container headers, compression and filesystem
    overhead are excluded.
    """
    duration = _decimal_duration(duration_seconds)
    sample_rate_hz = _strict_int("sample_rate_hz", sample_rate_hz, minimum=1)
    channels = _strict_int("channels", channels, minimum=1)
    bits_per_sample = _strict_int("bits_per_sample", bits_per_sample, minimum=8)
    if bits_per_sample % 8 != 0:
        raise ValueError("bits_per_sample must be a whole number of bytes (a multiple of 8).")

    # Decimal.as_integer_ratio avoids context-precision rounding even for long
    # decimal durations: sample-frame calculation remains exact integer math.
    duration_numerator, duration_denominator = duration.as_integer_ratio()
    frame_numerator = duration_numerator * sample_rate_hz
    if frame_numerator % duration_denominator != 0:
        raise ValueError(
            "duration_seconds × sample_rate_hz must produce a whole number of sample frames."
        )
    sample_frames = frame_numerator // duration_denominator
    bytes_per_sample_frame = channels * (bits_per_sample // 8)
    return PcmDatasetEstimate(
        duration_seconds=str(duration),
        sample_rate_hz=sample_rate_hz,
        channels=channels,
        bits_per_sample=bits_per_sample,
        sample_frames_per_channel=sample_frames,
        bytes_per_sample_frame=bytes_per_sample_frame,
        uncompressed_pcm_bytes=sample_frames * bytes_per_sample_frame,
    )


def format_bytes(byte_count: int) -> str:
    """Format an exact non-negative byte count using binary units."""
    remaining = _strict_int("byte_count", byte_count, minimum=0)
    units = ("B", "KiB", "MiB", "GiB", "TiB", "PiB")
    if remaining < 1024:
        return f"{remaining} B"
    value = Decimal(remaining)
    unit_index = 0
    while value >= 1024 and unit_index < len(units) - 1:
        value /= Decimal(1024)
        unit_index += 1
    return f"{value.quantize(Decimal('0.01'))} {units[unit_index]}"
