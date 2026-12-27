#!/usr/bin/env python3
"""Authenticated import of female, neutral Hindi Rasa speech to a private folder."""
from __future__ import annotations
import argparse
import hashlib
import io
import json
import os
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

try:
    import numpy as np
    import soundfile as sf
    from datasets import Audio, load_dataset
    from scipy.signal import resample_poly
except ImportError as exc:
    raise SystemExit("Install training/requirements-data.txt first.") from exc

from chitra_tts.training_text import normalize_hindi_training_text
from chitra_tts.local_io import write_file_exclusively
from chitra_tts.rasa_import_safety import record_rejection

DATASET = "ai4bharat/Rasa"
CONFIG = "Hindi"
REVISION = "632f55c7ac590219d41cd7adffce5b440e4604f5"
SAMPLE_RATE = 22050
_EMOTIONAL_STYLES = frozenset({
    "happy",
    "anger",
    "angry",
    "surprise",
    "fear",
    "sad",
    "disgust",
})


def normal(value: object) -> str:
    return str(value or "").strip().casefold()


def filtered(row: dict) -> bool:
    style = normal(row.get("style"))
    return (
        normal(row.get("gender")) in {"female", "f", "woman"}
        and normal(row.get("language", "Hindi")) in {"hindi", "hi", "hin"}
        and bool(style)
        and style not in _EMOTIONAL_STYLES
    )


def clean_text(value: object) -> str:
    """Normalize numbers and punctuation to spoken Hindi before writing metadata."""
    return normalize_hindi_training_text(value)


def mono_float(array) -> np.ndarray:
    x = np.asarray(array, dtype=np.float32)
    if x.ndim == 2:
        x = x.mean(axis=1) if x.shape[0] >= x.shape[1] else x.mean(axis=0)
    if x.ndim != 1 or not np.all(np.isfinite(x)):
        raise ValueError("invalid audio array")
    if x.size and float(np.max(np.abs(x))) > 1.5:
        raise ValueError("audio not normalized")
    return np.clip(x, -1, 1)


def _decode_audio(audio: object) -> tuple[np.ndarray, int]:
    if not isinstance(audio, dict):
        raise ValueError("audio missing")
    if audio.get("array") is not None:
        return mono_float(audio["array"]), int(audio.get("sampling_rate") or SAMPLE_RATE)
    raw_bytes = audio.get("bytes")
    if raw_bytes:
        samples, source_rate = sf.read(io.BytesIO(raw_bytes), dtype="float32", always_2d=False)
        return mono_float(samples), int(source_rate)
    path = audio.get("path")
    if isinstance(path, str) and path and Path(path).is_file():
        samples, source_rate = sf.read(path, dtype="float32", always_2d=False)
        return mono_float(samples), int(source_rate)
    raise ValueError("audio missing")


def stream(split: str, token: str):
    try:
        ds = load_dataset(DATASET, CONFIG, split=split, revision=REVISION,
                          streaming=True, token=token)
        return ds.cast_column("audio", Audio(decode=False))
    except Exception as exc:
        if any(word in str(exc).casefold() for word in ("401", "403", "gated", "access")):
            raise RuntimeError(
                "Rasa files are gated. Open https://huggingface.co/datasets/ai4bharat/Rasa, "
                "accept the terms in your own account, set HF_TOKEN locally, then rerun."
            ) from exc
        raise


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output-dir", type=Path, default=Path("private_voice/rasa_hindi_female"))
    p.add_argument("--max-samples", type=int, default=0, help="Partial smoke test only; cannot be trained.")
    args = p.parse_args()
    token = os.environ.get("HF_TOKEN", "").strip()
    if not token:
        raise SystemExit("HF_TOKEN missing. Accept dataset terms in Hugging Face and set token locally; never share it.")
    if args.max_samples < 0:
        raise SystemExit("--max-samples must be >= 0")
    if args.output_dir.exists() and any(args.output_dir.iterdir()):
        raise SystemExit("Output directory is non-empty; choose a fresh folder.")
    wav_dir = args.output_dir / "wavs"
    wav_dir.mkdir(parents=True, exist_ok=True)
    rows = {"train": [], "validation": [], "test": []}
    rejected, counts = Counter(), Counter()
    limit = args.max_samples or None
    manifest_path = args.output_dir / "manifest.jsonl"
    seen_sample_ids: set[str] = set()
    seen_source_audio: set[tuple[str, str]] = set()
    seen_audio_hashes: set[str] = set()

    def import_split(source_split: str, target_split: str, manifest) -> None:
        for index, row in enumerate(stream(source_split, token)):
            if not filtered(row):
                rejected["gender_language_or_style"] += 1
                continue
            wav_path: Path | None = None
            wav_created = False
            try:
                text = clean_text(row.get("text"))
                samples, source_rate = _decode_audio(row.get("audio"))
                if source_rate != SAMPLE_RATE:
                    import math
                    gcd = math.gcd(source_rate, SAMPLE_RATE)
                    samples = resample_poly(samples, SAMPLE_RATE // gcd, source_rate // gcd).astype(np.float32)
                if len(samples) < int(SAMPLE_RATE * 0.35):
                    raise ValueError("clip shorter than 350ms")
                source_name = str(row.get("filename") or row.get("wav_path") or index)
                source_key = (source_split, source_name)
                uid = hashlib.sha256((source_name + chr(0) + text).encode("utf-8")).hexdigest()[:20]
                sample_id = "rasa_hi_f_" + uid
                if source_key in seen_source_audio:
                    rejected["duplicate_source_audio"] += 1
                    continue
                if sample_id in seen_sample_ids:
                    rejected["duplicate_sample_id"] += 1
                    continue
                wav_path = wav_dir / (sample_id + ".wav")
                write_file_exclusively(
                    wav_path,
                    lambda output: sf.write(output, samples, SAMPLE_RATE, subtype="PCM_16"),
                )
                wav_created = True
                sha = hashlib.sha256(wav_path.read_bytes()).hexdigest()
                if sha in seen_audio_hashes:
                    wav_path.unlink(missing_ok=True)
                    wav_created = False
                    rejected["duplicate_audio_content"] += 1
                    continue
                final_split = target_split
                if source_split == "train":
                    final_split = "validation" if int(uid[:4], 16) % 20 == 0 else "train"
                manifest.write(json.dumps({
                    "id": sample_id, "text": text, "audio_path": "wavs/" + wav_path.name,
                    "audio_sha256": sha, "split": final_split, "source_split": source_split,
                    "source_filename": source_name, "speaker_gender": "female",
                    "language": "Hindi", "style": "neutral", "sample_rate": SAMPLE_RATE,
                    "dataset": DATASET, "revision": REVISION, "license": "CC-BY-4.0",
                }, ensure_ascii=False) + chr(10))
                rows[final_split].append((sample_id, text))
                counts[final_split] += 1
                seen_sample_ids.add(sample_id)
                seen_source_audio.add(source_key)
                seen_audio_hashes.add(sha)
            except (ValueError, TypeError, OSError) as exc:
                if wav_created and wav_path is not None:
                    try:
                        wav_path.unlink(missing_ok=True)
                    except OSError:
                        pass
                record_rejection(rejected, exc)
                continue
            if limit and sum(counts.values()) >= limit:
                return

    with manifest_path.open("w", encoding="utf-8", newline="") as manifest:
        import_split("train", "train", manifest)
        if not limit or sum(counts.values()) < limit:
            import_split("test", "test", manifest)

    for split_name, entries in rows.items():
        with (args.output_dir / ("metadata_" + split_name + ".csv")).open(
            "w", encoding="utf-8", newline=""
        ) as f:
            for sample_id, text in entries:
                f.write(sample_id + "|" + text + "|" + text + chr(10))

    complete = (limit is None and all(rows[key] for key in ("train", "validation", "test")))
    summary = {
        "dataset": DATASET, "config": CONFIG, "revision": REVISION, "license": "CC-BY-4.0",
        "language_filter": "Hindi", "speaker_gender_filter": "female", "style_filter": "neutral",
        "sample_rate": SAMPLE_RATE, "audio_format": "mono PCM-16 WAV",
        "counts": dict(counts), "metadata_rows": {k: len(v) for k, v in rows.items()},
        "rejected": dict(rejected), "complete_import": bool(complete),
        "test_split_used_for_training": False, "imported_at_utc": datetime.now(timezone.utc).isoformat(),
    }
    (args.output_dir / "import_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + chr(10), encoding="utf-8"
    )
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    if not complete:
        print("IMPORT PARTIAL/BLOCKED; trainer will refuse it.", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
