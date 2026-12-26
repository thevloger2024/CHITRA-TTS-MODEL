#!/usr/bin/env python3
"""Generate a local Hindi WAV using an approved CHITRA ASSET-007 VITS pack."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from chitra_tts import InferenceEngine, InferenceRequest, VoiceUnavailableError
from chitra_tts.backends import CoquiVitsBackend


def read_input_text(text: str | None, text_file: Path | None) -> str:
    if (text is None) == (text_file is None):
        raise ValueError("Provide exactly one of --text or --text-file.")
    if text_file is not None:
        try:
            return text_file.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as exc:
            raise ValueError(f"Cannot read Hindi text file: {exc}") from exc
    return text or ""


def save_wav_exclusive(data: bytes, output: Path) -> Path:
    """Create a new WAV without ever overwriting an existing path."""
    destination = output.expanduser()
    if destination.suffix.casefold() != ".wav":
        raise ValueError("Output filename must end in .wav.")
    parent = destination.parent.resolve()
    if not parent.is_dir():
        raise ValueError("Output directory must already exist.")
    destination = parent / destination.name
    try:
        with destination.open("xb") as stream:
            stream.write(data)
            stream.flush()
    except FileExistsError as exc:
        raise ValueError(f"Output already exists; choose a new filename: {destination}") from exc
    except OSError:
        try:
            destination.unlink(missing_ok=True)
        except OSError:
            pass
        raise
    return destination.resolve()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model-dir", type=Path, required=True, help="Private local ASSET-007 VITS model-pack directory.")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--text", help="Hindi Devanagari text to synthesize.")
    source.add_argument("--text-file", type=Path, help="UTF-8 file containing Hindi Devanagari text.")
    parser.add_argument("--output", type=Path, default=Path("chitra-output.wav"))
    parser.add_argument("--device", choices=("cpu", "cuda"), default="cpu")
    parser.add_argument("--rate", type=float, default=1.0, help="Speech rate from 0.6 to 1.6.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    engine: InferenceEngine | None = None
    try:
        hindi_text = read_input_text(args.text, args.text_file)
        backend = CoquiVitsBackend(args.model_dir, device=args.device)
        engine = InferenceEngine(backend, voice_asset_id="ASSET-007")
        runtime = engine.load()
        result = engine.generate(InferenceRequest(hindi_text, rate=args.rate))
        output = save_wav_exclusive(result.audio.data, args.output)
        print(json.dumps({
            "status": "generated",
            "model_id": runtime.model_id,
            "model_revision": runtime.model_revision,
            "voice_asset_id": "ASSET-007",
            "language": "hi-IN",
            "output": str(output),
            "sample_rate_hz": result.audio.sample_rate_hz,
            "channels": result.audio.channels,
            "duration_ms": round(result.metrics.audio_duration_ms, 2),
            "synthesis_ms": round(result.metrics.synthesis_ms, 2),
            "real_time_factor": round(result.metrics.real_time_factor, 4),
            "network_required": False,
        }, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, VoiceUnavailableError) as exc:
        print(f"CHITRA synthesis unavailable: {exc}", file=sys.stderr)
        return 2
    finally:
        if engine is not None:
            engine.close()


if __name__ == "__main__":
    raise SystemExit(main())
