"""Prepare a short, unaltered PCM prompt clip for local CHITRA testing."""
from __future__ import annotations

import hashlib
import json
import math
import subprocess
from pathlib import Path

MAX_REFERENCE_SECONDS = 14.0
MIN_REFERENCE_SECONDS = 3.0
OUTPUT_SAMPLE_RATE = 24_000


def reference_selection_signature(
    source: str | Path,
    *,
    start_seconds: float,
    clip_seconds: float,
) -> tuple[str, int, int, str, int, int]:
    """Fingerprint a source recording and crop so its transcript cannot be reused after changes."""
    source_path = Path(source).expanduser().resolve()
    if not source_path.is_file():
        raise ReferenceAudioError(f"Reference file नहीं मिली: {source_path}")
    try:
        start = float(start_seconds)
        duration = float(clip_seconds)
    except (TypeError, ValueError) as exc:
        raise ReferenceAudioError("Reference clip का start और duration number होना चाहिए।") from exc
    if not math.isfinite(start) or not math.isfinite(duration):
        raise ReferenceAudioError("Reference clip का start और duration finite number होना चाहिए।")
    if start < 0:
        raise ReferenceAudioError("Start time negative नहीं हो सकता।")
    if not MIN_REFERENCE_SECONDS <= duration <= MAX_REFERENCE_SECONDS:
        raise ReferenceAudioError(
            f"Reference clip {MIN_REFERENCE_SECONDS:g} से {MAX_REFERENCE_SECONDS:g} सेकंड के बीच रखें।"
        )
    stat = source_path.stat()
    digest = hashlib.sha256()
    with source_path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return (
        str(source_path),
        stat.st_size,
        stat.st_mtime_ns,
        digest.hexdigest(),
        round(start * 1000),
        round(duration * 1000),
    )


class ReferenceAudioError(RuntimeError):
    """The private speaker reference could not be safely prepared."""


def _run(command: list[str]) -> str:
    try:
        result = subprocess.run(
            command,
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except FileNotFoundError as exc:
        raise ReferenceAudioError(
            "ffmpeg/ffprobe नहीं मिला। Windows में FFmpeg install करके PATH में जोड़ें।"
        ) from exc
    except subprocess.CalledProcessError as exc:
        detail = (exc.stderr or exc.stdout or str(exc)).strip()
        raise ReferenceAudioError(f"Audio preparation failed: {detail[-1200:]}") from exc
    return result.stdout.strip()


def probe_duration(source: str | Path) -> float:
    source_path = Path(source).expanduser().resolve()
    if not source_path.is_file():
        raise ReferenceAudioError(f"Reference file नहीं मिली: {source_path}")
    raw = _run([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "json", str(source_path),
    ])
    try:
        duration = float(json.loads(raw)["format"]["duration"])
    except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
        raise ReferenceAudioError("Audio duration पढ़ी नहीं जा सकी।") from exc
    if duration <= 0:
        raise ReferenceAudioError("Reference audio की duration गलत है।")
    return duration


def prepare_reference_clip(
    source: str | Path,
    output: str | Path,
    *,
    start_seconds: float = 0.0,
    clip_seconds: float = 10.0,
) -> Path:
    """Trim, resample to mono 24 kHz PCM WAV and add 0.25 s trailing silence.

    No pitch shift, EQ, denoise, or timbre-altering filter is applied.
    """
    source_path = Path(source).expanduser().resolve()
    output_path = Path(output).expanduser().resolve()
    if source_path == output_path:
        raise ReferenceAudioError("Output reference file, source को overwrite नहीं कर सकती।")
    if start_seconds < 0:
        raise ReferenceAudioError("Start time negative नहीं हो सकता।")
    if not MIN_REFERENCE_SECONDS <= clip_seconds <= MAX_REFERENCE_SECONDS:
        raise ReferenceAudioError(
            f"Reference clip {MIN_REFERENCE_SECONDS:g} से {MAX_REFERENCE_SECONDS:g} सेकंड के बीच रखें।"
        )
    total = probe_duration(source_path)
    if start_seconds + clip_seconds > total + 0.02:
        raise ReferenceAudioError(
            f"Selected clip source audio से बाहर है (audio duration {total:.2f}s है)।"
        )
    if output_path.exists():
        raise ReferenceAudioError(
            f"Prepared WAV पहले से मौजूद है: {output_path}\nइसे हटाएँ या नया output चुनें।"
        )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    command = [
        "ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y",
        "-ss", f"{start_seconds:.3f}", "-i", str(source_path),
        "-af", "apad=pad_dur=0.25", "-t", f"{clip_seconds + 0.25:.3f}",
        "-vn", "-ac", "1", "-ar", str(OUTPUT_SAMPLE_RATE),
        "-c:a", "pcm_s16le", "-f", "wav", str(output_path),
    ]
    try:
        _run(command)
    except Exception:
        output_path.unlink(missing_ok=True)
        raise
    if not output_path.is_file() or output_path.stat().st_size < 44:
        output_path.unlink(missing_ok=True)
        raise ReferenceAudioError("Prepared WAV सही तरह नहीं बनी।")
    return output_path
