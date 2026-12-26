#!/usr/bin/env python3
"""Generate a local evaluation WAV from CHITRA's separate Rasa baseline run.

This tool is intentionally separate from the ASSET-007 production adapter. It
never downloads a model, connects to a service, or changes VoiceKit routing.
"""
from __future__ import annotations

import argparse
import array
import importlib.metadata
import io
import json
import math
import sys
import wave
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path, PurePosixPath
from typing import Any, Callable

from chitra_tts.local_io import write_file_exclusively
from chitra_tts.training_compat import require_tts_022_python
from chitra_tts.language.normalization import TextNormalizer
from chitra_tts.rasa_dataset import DATASET, REVISION, LICENSE

DATASET_ID = DATASET
RESUME_STATE_FILE = "chitra_training_state.json"
TRAINING_RESULT_FILE = "training_result.json"


class BaselineRunError(ValueError):
    """The local training run is not a valid Rasa baseline artifact."""


def _read_json(path: Path, label: str) -> dict[str, Any]:
    if path.is_symlink() or not path.is_file():
        raise BaselineRunError(f"{label} is missing or unsafe.")
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise BaselineRunError(f"Cannot read {label}.") from exc
    if not isinstance(value, dict):
        raise BaselineRunError(f"{label} must contain a JSON object.")
    return value


def _resolve_checkpoint(root: Path, checkpoint: str | None) -> Path:
    if checkpoint is not None:
        relative = PurePosixPath(checkpoint.replace("\\", "/"))
        if relative.is_absolute() or ".." in relative.parts or not relative.parts:
            raise BaselineRunError("Checkpoint must be a safe relative path inside the run folder.")
        path = root.joinpath(*relative.parts)
        if path.is_symlink():
            raise BaselineRunError("Checkpoint symlinks are not accepted.")
        try:
            resolved = path.resolve(strict=True)
        except (OSError, RuntimeError) as exc:
            raise BaselineRunError("The requested checkpoint does not exist.") from exc
        if root not in resolved.parents or not resolved.is_file() or resolved.suffix != ".pth":
            raise BaselineRunError("Checkpoint must be a .pth file inside the run folder.")
        return resolved

    candidates = []
    for item in root.rglob("*.pth"):
        if not item.is_file() or item.is_symlink():
            continue
        try:
            resolved = item.resolve(strict=True)
        except (OSError, RuntimeError):
            continue
        if root in resolved.parents and resolved.suffix == ".pth":
            candidates.append(resolved)
    if not candidates:
        raise BaselineRunError("No local .pth checkpoint was found in the Rasa run.")
    # Prefer Coqui's best_model checkpoint, then the most recently modified file.
    candidates.sort(key=lambda item: (
        0 if item.name == "best_model.pth" else 1,
        -item.stat().st_mtime_ns,
        item.as_posix(),
    ))
    return candidates[0].resolve(strict=True)


def validate_rasa_baseline_run(
    run_dir: str | Path,
    checkpoint: str | None = None,
) -> tuple[Path, Path, Path, dict[str, Any]]:
    candidate = Path(run_dir).expanduser()
    if candidate.is_symlink():
        raise BaselineRunError("Refusing to follow a symbolic-link training-run directory.")
    try:
        root = candidate.resolve(strict=True)
    except (OSError, RuntimeError) as exc:
        raise BaselineRunError("Training-run directory does not exist.") from exc
    if not root.is_dir():
        raise BaselineRunError("Training-run path must be a directory.")

    config_path = root / "config.json"
    state = _read_json(root / RESUME_STATE_FILE, "CHITRA training-state manifest")
    result = _read_json(root / TRAINING_RESULT_FILE, "training_result.json")
    config = _read_json(config_path, "Coqui config")

    if state.get("schema_version") != 1:
        raise BaselineRunError("Unsupported CHITRA run-manifest version.")
    if state.get("dataset") != DATASET_ID or result.get("dataset") != DATASET_ID:
        raise BaselineRunError("This tool accepts only the AI4Bharat Rasa baseline dataset.")
    if state.get("dataset_revision") != REVISION or result.get("dataset_revision") != REVISION:
        raise BaselineRunError("The Rasa training run does not match the pinned dataset revision.")
    if state.get("dataset_license") != LICENSE or result.get("dataset_license") != LICENSE:
        raise BaselineRunError("The Rasa training run does not match the declared dataset licence.")
    if result.get("training") != "from_random_initialization":
        raise BaselineRunError("Only the CHITRA Rasa-from-scratch baseline is accepted.")
    if "not ASSET-007" not in str(result.get("voice_identity_note", "")):
        raise BaselineRunError("The run does not explicitly preserve the non-ASSET-007 speaker boundary.")
    if "Rasa" not in str(state.get("voice_identity", "")) or "not ASSET-007" not in str(
        state.get("voice_identity", "")
    ):
        raise BaselineRunError("The run manifest does not identify the Rasa voice as separate from ASSET-007.")
    if config.get("model") != "vits" or config.get("use_phonemes") is not False:
        raise BaselineRunError("Only the local Devanagari character-input VITS baseline is accepted.")
    try:
        sample_rate = int(config["audio"]["sample_rate"])
    except (KeyError, TypeError, ValueError) as exc:
        raise BaselineRunError("Coqui config has no valid audio.sample_rate.") from exc
    if sample_rate < 8_000 or sample_rate > 96_000:
        raise BaselineRunError("The configured audio sample rate is outside the accepted range.")

    model_checkpoint = _resolve_checkpoint(root, checkpoint)
    return root, config_path, model_checkpoint, {
        "sample_rate_hz": sample_rate,
        "dataset": DATASET_ID,
        "voice_identity": "Rasa baseline (not ASSET-007)",
        "training": "from_random_initialization",
        "checkpoint": str(model_checkpoint.relative_to(root)),
    }


def _to_float_samples(output: Any) -> list[float]:
    if hasattr(output, "detach"):
        output = output.detach().cpu().tolist()
    elif hasattr(output, "tolist"):
        output = output.tolist()
    if isinstance(output, tuple):
        output = list(output)
    if not isinstance(output, (list, array.array)):
        raise BaselineRunError("Coqui returned an unsupported waveform object.")
    if output and isinstance(output[0], (list, tuple)):
        if len(output) != 1:
            raise BaselineRunError("The baseline synthesizer returned unexpected multi-channel audio.")
        output = output[0]
    samples = [float(value) for value in output]
    if not samples or not all(math.isfinite(value) for value in samples):
        raise BaselineRunError("Coqui returned empty or non-finite audio.")
    if any(value < -1.05 or value > 1.05 for value in samples):
        raise BaselineRunError("Coqui waveform samples are outside the normalized float range.")
    if max(abs(value) for value in samples) < 1e-6:
        raise BaselineRunError("Coqui returned silent audio.")
    return [max(-1.0, min(1.0, value)) for value in samples]


def _wav_bytes(samples: list[float], sample_rate: int) -> bytes:
    pcm = array.array("h", (max(-32768, min(32767, round(value * 32767))) for value in samples))
    if sys.byteorder != "little":
        pcm.byteswap()
    import io
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as writer:
        writer.setnchannels(1)
        writer.setsampwidth(2)
        writer.setframerate(sample_rate)
        writer.writeframes(pcm.tobytes())
    return buffer.getvalue()


def synthesize_rasa_baseline(
    run_dir: str | Path,
    text: str,
    output_path: str | Path,
    *,
    device: str = "cpu",
    checkpoint: str | None = None,
    synthesizer_factory: Callable[..., Any] | None = None,
) -> dict[str, Any]:
    """Synthesize one offline Rasa-baseline sample; never route it as ASSET-007."""
    if device not in {"cpu", "cuda"}:
        raise ValueError("device must be 'cpu' or 'cuda'.")
    normalized = TextNormalizer().normalize(text, language="hi-IN").normalized_text
    root, config_path, checkpoint_path, metadata = validate_rasa_baseline_run(run_dir, checkpoint)

    if synthesizer_factory is None:
        require_tts_022_python(sys.version_info)
        try:
            installed = importlib.metadata.version("TTS")
        except importlib.metadata.PackageNotFoundError as exc:
            raise BaselineRunError("Pinned Coqui TTS 0.22.0 is not installed in this environment.") from exc
        if installed != "0.22.0":
            raise BaselineRunError(f"Expected TTS==0.22.0; found TTS=={installed}.")
        if device == "cuda":
            try:
                import torch
            except ImportError as exc:
                raise BaselineRunError("PyTorch is not installed for CUDA synthesis.") from exc
            if not torch.cuda.is_available():
                raise BaselineRunError("CUDA is unavailable; no CPU fallback was used.")
        try:
            from TTS.utils.synthesizer import Synthesizer
        except ImportError as exc:
            raise BaselineRunError("The local Coqui Synthesizer could not be imported.") from exc
        synthesizer_factory = Synthesizer

    try:
        synthesizer = synthesizer_factory(
            tts_checkpoint=str(checkpoint_path),
            tts_config_path=str(config_path),
            use_cuda=(device == "cuda"),
        )
        if int(getattr(synthesizer, "output_sample_rate", 0)) != metadata["sample_rate_hz"]:
            raise BaselineRunError("Loaded output sample rate does not match the saved training config.")
        # Coqui 0.22.0 prints the sentence list from Synthesizer.tts().
        # Keep private evaluation text out of terminal and CI logs.
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            raw_audio = synthesizer.tts(text=normalized, split_sentences=False)
        samples = _to_float_samples(raw_audio)
        if len(samples) > metadata["sample_rate_hz"] * 15 * 60:
            raise BaselineRunError("The requested baseline output exceeds the 15-minute safety limit.")
        audio_data = _wav_bytes(samples, metadata["sample_rate_hz"])
    except BaselineRunError:
        raise
    except Exception as exc:
        raise BaselineRunError(f"Local Rasa baseline synthesis failed: {exc}") from exc

    destination = Path(output_path).expanduser()
    if destination.suffix.casefold() != ".wav":
        raise ValueError("Output filename must end in .wav.")
    write_file_exclusively(destination, lambda stream: stream.write(audio_data))
    return {
        "status": "generated",
        "model": "VITS",
        "dataset": DATASET_ID,
        "voice_identity": "Rasa baseline (not ASSET-007)",
        "language": "hi-IN",
        "output": str(destination.resolve()),
        "checkpoint": metadata["checkpoint"],
        "sample_rate_hz": metadata["sample_rate_hz"],
        "channels": 1,
        "duration_seconds": round(len(samples) / metadata["sample_rate_hz"], 3),
        "network_required": False,
        "production_voice_provider": False,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, required=True, help="Exact Coqui Trainer run folder.")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--text", help="Hindi Devanagari text to synthesize.")
    source.add_argument("--text-file", type=Path, help="UTF-8 file containing Hindi Devanagari text.")
    parser.add_argument("--output", type=Path, required=True, help="New WAV path; existing files are never overwritten.")
    parser.add_argument("--checkpoint", help="Optional .pth checkpoint path relative to --run-dir.")
    parser.add_argument("--device", choices=("cpu", "cuda"), default="cpu")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.text_file is not None:
        try:
            text = args.text_file.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as exc:
            print(f"CHITRA Rasa baseline unavailable: cannot read text file: {exc}", file=sys.stderr)
            return 2
    else:
        text = args.text or ""
    try:
        result = synthesize_rasa_baseline(
            args.run_dir, text, args.output, device=args.device, checkpoint=args.checkpoint
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, BaselineRunError, RuntimeError) as exc:
        print(f"CHITRA Rasa baseline unavailable: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
