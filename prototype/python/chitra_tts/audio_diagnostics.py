"""Objective PCM WAV diagnostics for locally generated CHITRA speech.

These measurements catch malformed, clipped, silent, or badly padded files.
They do not measure intelligibility, naturalness, or speaker identity.
"""
from __future__ import annotations

import array
import math
import sys
import wave
from dataclasses import asdict, dataclass
from pathlib import Path


class AudioDiagnosticsError(ValueError):
    """The WAV file is malformed or violates the CHITRA output contract."""


@dataclass(frozen=True)
class WavDiagnostics:
    sample_rate_hz: int
    channels: int
    sample_width_bytes: int
    frame_count: int
    sample_count: int
    duration_seconds: float
    peak_dbfs: float
    rms_dbfs: float
    dc_offset: float
    clipping_fraction: float
    silence_fraction: float
    warnings: tuple[str, ...]

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-compatible report, encoding negative infinity as null."""
        result = asdict(self)
        for key in ("peak_dbfs", "rms_dbfs"):
            value = result[key]
            if isinstance(value, float) and not math.isfinite(value):
                result[key] = None
        result["warnings"] = list(self.warnings)
        return result


def _dbfs(amplitude: float) -> float:
    if amplitude <= 0.0:
        return float("-inf")
    return 20.0 * math.log10(amplitude)


def analyze_wav(
    path: str | Path,
    *,
    required_sample_rate_hz: int = 24_000,
    required_channels: int = 1,
    required_sample_width_bytes: int = 2,
) -> WavDiagnostics:
    """Analyze one local PCM WAV and enforce the CHITRA 24 kHz mono PCM_16 contract."""
    wav_path = Path(path).expanduser()
    if not wav_path.is_file():
        raise FileNotFoundError(f"WAV file not found: {wav_path}")

    try:
        with wave.open(str(wav_path), "rb") as reader:
            sample_rate = reader.getframerate()
            channels = reader.getnchannels()
            sample_width = reader.getsampwidth()
            frame_count = reader.getnframes()
            compression = reader.getcomptype()
            raw = reader.readframes(frame_count)
    except (wave.Error, EOFError, OSError) as exc:
        raise AudioDiagnosticsError(f"Could not read WAV file: {exc}") from exc

    if compression != "NONE":
        raise AudioDiagnosticsError(f"Unsupported WAV compression: {compression}")
    if sample_rate != required_sample_rate_hz:
        raise AudioDiagnosticsError(
            f"Expected {required_sample_rate_hz} Hz audio; received {sample_rate} Hz."
        )
    if channels != required_channels:
        raise AudioDiagnosticsError(
            f"Expected {required_channels} channel(s); received {channels}."
        )
    if sample_width != required_sample_width_bytes:
        raise AudioDiagnosticsError(
            f"Expected {required_sample_width_bytes * 8}-bit PCM; received {sample_width * 8}-bit."
        )
    if frame_count <= 0 or not raw:
        raise AudioDiagnosticsError("WAV contains no audio frames.")

    samples = array.array("h")
    try:
        samples.frombytes(raw)
    except ValueError as exc:
        raise AudioDiagnosticsError("WAV PCM payload is not valid signed 16-bit data.") from exc
    if sys.byteorder != "little":
        samples.byteswap()
    if len(samples) != frame_count * channels:
        raise AudioDiagnosticsError("WAV frame count does not match the PCM payload.")
    if not samples:
        raise AudioDiagnosticsError("WAV contains no audio samples.")

    if samples.itemsize != 2:
        raise AudioDiagnosticsError("This runtime cannot decode signed 16-bit PCM samples safely.")

    scale = 32768.0
    peak_sample = 0
    sum_squares = 0
    sum_samples = 0
    clipping_count = 0
    silence_count = 0
    for sample in samples:
        magnitude = abs(sample)
        peak_sample = max(peak_sample, magnitude)
        sum_squares += sample * sample
        sum_samples += sample
        if magnitude >= 32760:
            clipping_count += 1
        if magnitude <= 32:
            silence_count += 1

    sample_count = len(samples)
    peak = peak_sample / scale
    mean_square = sum_squares / sample_count
    rms = math.sqrt(mean_square) / scale
    dc_offset = (sum_samples / sample_count) / scale
    clipping_fraction = clipping_count / sample_count
    silence_fraction = silence_count / sample_count
    duration = frame_count / sample_rate

    warnings: list[str] = []
    if clipping_fraction > 0.001:
        warnings.append("Possible clipping: more than 0.1% of samples are near full scale.")
    if silence_fraction > 0.50:
        warnings.append("More than half of the samples are near digital silence.")
    if abs(dc_offset) > 0.02:
        warnings.append("DC offset is above 0.02 full scale.")
    if duration < 0.50:
        warnings.append("Audio is shorter than 0.5 seconds.")

    return WavDiagnostics(
        sample_rate_hz=sample_rate,
        channels=channels,
        sample_width_bytes=sample_width,
        frame_count=frame_count,
        sample_count=len(samples),
        duration_seconds=duration,
        peak_dbfs=_dbfs(peak),
        rms_dbfs=_dbfs(rms),
        dc_offset=dc_offset,
        clipping_fraction=clipping_fraction,
        silence_fraction=silence_fraction,
        warnings=tuple(warnings),
    )
