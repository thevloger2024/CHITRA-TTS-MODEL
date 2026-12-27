"""Architecture-neutral resource arithmetic for CHITRA planning."""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation, ROUND_CEILING
from typing import TypeAlias

DurationInput: TypeAlias = Decimal | int | str
NumericFactor: TypeAlias = Decimal | int | float | str
GIB = 1024 ** 3


@dataclass(frozen=True)
class TrainingMemoryEstimate:
    parameter_count: int
    parameter_bytes_per_parameter: int
    optimizer_state_bytes_per_parameter: int
    gradient_bytes_per_parameter: int
    gradient_defaulted_to_parameter_width: bool
    activation_memory_bytes: int | None
    activation_bytes_per_sample: int | None
    batch_size: int | None
    workspace_bytes: int
    safety_factor: str
    available_memory_bytes: int | None
    parameter_memory_bytes: int
    optimizer_state_memory_bytes: int
    gradient_memory_bytes: int
    known_floor_without_activations_bytes: int
    known_component_subtotal_bytes: int
    estimated_peak_memory_bytes: int | None
    capacity_assessment: str
    unknown_components: tuple[str, ...]


@dataclass(frozen=True)
class PcmDatasetEstimate:
    duration_seconds: str
    sample_rate_hz: int
    channels: int
    bits_per_sample: int
    sample_frames_per_channel: int
    bytes_per_sample_frame: int
    uncompressed_pcm_bytes: int
    storage_margin_factor: str
    estimated_bytes_with_margin: int


def _strict_int(name: str, value: object, *, minimum: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer.")
    if value < minimum:
        raise ValueError(f"{name} must be at least {minimum}.")
    return value


def _decimal_value(name: str, value: NumericFactor, *, minimum: Decimal) -> Decimal:
    if isinstance(value, bool):
        raise TypeError(f"{name} must be a finite decimal number.")
    try:
        result = value if isinstance(value, Decimal) else Decimal(str(value))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"{name} must be a valid decimal number.") from exc
    if not result.is_finite() or result < minimum:
        raise ValueError(f"{name} must be finite and at least {minimum}.")
    return result


def _ceil_product(*values: int | Decimal) -> int:
    product = Decimal(1)
    for value in values:
        product *= Decimal(value) if isinstance(value, int) else value
    return int(product.to_integral_value(rounding=ROUND_CEILING))


def estimate_training_memory(
    *,
    parameter_count: int,
    parameter_bytes_per_parameter: int = 4,
    optimizer_state_bytes_per_parameter: int = 8,
    gradient_bytes_per_parameter: int | None = None,
    activation_memory_bytes: int | None = None,
    activation_bytes_per_sample: int | None = None,
    batch_size: int | None = None,
    workspace_bytes: int = 0,
    safety_factor: NumericFactor = "1.25",
    available_memory_bytes: int | None = None,
) -> TrainingMemoryEstimate:
    """Estimate memory components from explicit assumptions only.

    Defaults are FP32 parameters, same-width FP32 gradients, and two FP32
    Adam moments (16 bytes/parameter total). This is not a framework guarantee.
    Peak/capacity estimates are withheld unless activation memory is supplied.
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
    gradient_defaulted = gradient_bytes_per_parameter is None
    if gradient_defaulted:
        gradient_bytes_per_parameter = parameter_bytes_per_parameter
    gradient_bytes_per_parameter = _strict_int(
        "gradient_bytes_per_parameter", gradient_bytes_per_parameter, minimum=0
    )
    workspace_bytes = _strict_int("workspace_bytes", workspace_bytes, minimum=0)
    factor = _decimal_value("safety_factor", safety_factor, minimum=Decimal(1))
    if available_memory_bytes is not None:
        available_memory_bytes = _strict_int(
            "available_memory_bytes", available_memory_bytes, minimum=0
        )

    if activation_memory_bytes is not None and activation_bytes_per_sample is not None:
        raise ValueError("Provide activation_memory_bytes or activation_bytes_per_sample, not both.")
    if activation_bytes_per_sample is not None:
        activation_bytes_per_sample = _strict_int(
            "activation_bytes_per_sample", activation_bytes_per_sample, minimum=0
        )
        if batch_size is None:
            raise ValueError("batch_size is required with activation_bytes_per_sample.")
        batch_size = _strict_int("batch_size", batch_size, minimum=1)
        resolved_activation_bytes = activation_bytes_per_sample * batch_size
    else:
        resolved_activation_bytes = None
        if activation_memory_bytes is not None:
            resolved_activation_bytes = _strict_int(
                "activation_memory_bytes", activation_memory_bytes, minimum=0
            )
        if batch_size is not None:
            raise ValueError("batch_size is only valid with activation_bytes_per_sample.")

    parameter_memory_bytes = parameter_count * parameter_bytes_per_parameter
    optimizer_state_memory_bytes = parameter_count * optimizer_state_bytes_per_parameter
    gradient_memory_bytes = parameter_count * gradient_bytes_per_parameter
    known_floor = (
        parameter_memory_bytes + optimizer_state_memory_bytes
        + gradient_memory_bytes + workspace_bytes
    )
    unknown_components: list[str] = []
    if resolved_activation_bytes is None:
        unknown_components.append("activation_memory")
        subtotal = known_floor
        estimated_peak = None
        capacity = "UNKNOWN"
    else:
        subtotal = known_floor + resolved_activation_bytes
        estimated_peak = _ceil_product(subtotal, factor)
        if available_memory_bytes is None:
            capacity = "UNKNOWN"
        else:
            capacity = (
                "WITHIN_REPORTED_MEMORY"
                if estimated_peak <= available_memory_bytes
                else "EXCEEDS_REPORTED_MEMORY"
            )

    return TrainingMemoryEstimate(
        parameter_count=parameter_count,
        parameter_bytes_per_parameter=parameter_bytes_per_parameter,
        optimizer_state_bytes_per_parameter=optimizer_state_bytes_per_parameter,
        gradient_bytes_per_parameter=gradient_bytes_per_parameter,
        gradient_defaulted_to_parameter_width=gradient_defaulted,
        activation_memory_bytes=resolved_activation_bytes,
        activation_bytes_per_sample=activation_bytes_per_sample,
        batch_size=batch_size,
        workspace_bytes=workspace_bytes,
        safety_factor=str(factor),
        available_memory_bytes=available_memory_bytes,
        parameter_memory_bytes=parameter_memory_bytes,
        optimizer_state_memory_bytes=optimizer_state_memory_bytes,
        gradient_memory_bytes=gradient_memory_bytes,
        known_floor_without_activations_bytes=known_floor,
        known_component_subtotal_bytes=subtotal,
        estimated_peak_memory_bytes=estimated_peak,
        capacity_assessment=capacity,
        unknown_components=tuple(unknown_components),
    )


def _decimal_duration(value: DurationInput) -> Decimal:
    if isinstance(value, bool) or isinstance(value, float):
        raise TypeError("duration_seconds must be Decimal, int or decimal string; floats are rejected.")
    if not isinstance(value, (Decimal, int, str)):
        raise TypeError("duration_seconds must be Decimal, int or decimal string.")
    try:
        duration = value if isinstance(value, Decimal) else Decimal(value)
    except (InvalidOperation, ValueError) as exc:
        raise ValueError("duration_seconds must be a valid decimal value.") from exc
    if not duration.is_finite() or duration <= 0:
        raise ValueError("duration_seconds must be finite and positive.")
    return duration


def estimate_pcm_dataset_storage(
    *,
    duration_seconds: DurationInput,
    sample_rate_hz: int,
    channels: int = 1,
    bits_per_sample: int = 16,
    storage_margin_factor: NumericFactor = "1.10",
) -> PcmDatasetEstimate:
    """Calculate uncompressed PCM bytes; partial sample frames round upward."""
    duration = _decimal_duration(duration_seconds)
    sample_rate_hz = _strict_int("sample_rate_hz", sample_rate_hz, minimum=1)
    channels = _strict_int("channels", channels, minimum=1)
    bits_per_sample = _strict_int("bits_per_sample", bits_per_sample, minimum=8)
    if bits_per_sample % 8:
        raise ValueError("bits_per_sample must be a whole number of bytes (a multiple of 8).")
    margin = _decimal_value("storage_margin_factor", storage_margin_factor, minimum=Decimal(1))

    numerator, denominator = duration.as_integer_ratio()
    frame_numerator = numerator * sample_rate_hz
    sample_frames = (frame_numerator + denominator - 1) // denominator
    bytes_per_sample_frame = channels * (bits_per_sample // 8)
    pcm_bytes = sample_frames * bytes_per_sample_frame
    return PcmDatasetEstimate(
        duration_seconds=str(duration),
        sample_rate_hz=sample_rate_hz,
        channels=channels,
        bits_per_sample=bits_per_sample,
        sample_frames_per_channel=sample_frames,
        bytes_per_sample_frame=bytes_per_sample_frame,
        uncompressed_pcm_bytes=pcm_bytes,
        storage_margin_factor=str(margin),
        estimated_bytes_with_margin=_ceil_product(pcm_bytes, margin),
    )


def format_bytes(byte_count: int) -> str:
    remaining = _strict_int("byte_count", byte_count, minimum=0)
    units = ("B", "KiB", "MiB", "GiB", "TiB", "PiB")
    if remaining < 1024:
        return f"{remaining} B"
    value = Decimal(remaining)
    index = 0
    while value >= 1024 and index < len(units) - 1:
        value /= Decimal(1024)
        index += 1
    return f"{value.quantize(Decimal('0.01'))} {units[index]}"
