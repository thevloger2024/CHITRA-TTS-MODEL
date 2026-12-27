#!/usr/bin/env python3
"""Separate offline 12-case evaluator for a DEC-022 Rasa baseline checkpoint.

Strictly isolated from ASSET-007, VoiceKit, and production adapters.
Every report is labelled "Rasa baseline (not ASSET-007)". Never prints
transcripts to stdout/stderr or overwrites an existing output directory.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import torch

from chitra_tts.audio_diagnostics import analyze_wav
from chitra_tts.evaluation import DEFAULT_CORPUS_PATH, _load_cases
from chitra_tts.language.text_tokenizer import HindiTextTokenizer
from chitra_tts.local_io import write_wav_atomically
from chitra_tts.neural.batch_collator import load_vocabulary_json
from chitra_tts.neural.checkpoint import _read_and_verify_metadata, load_prototype_checkpoint
from chitra_tts.neural.vits_model import (
    FULL_MODEL_ARCHITECTURE_ID,
    ChitraFullModel,
    ChitraFullModelConfig,
    encode_pcm16_wav_bytes,
)

BASELINE_LABEL = "Rasa baseline (not ASSET-007)"


def evaluate_rasa_custom_baseline(
    *,
    checkpoint_dir: str | Path,
    checkpoint_name: str,
    vocabulary_json: str | Path,
    output_dir: str | Path,
    corpus_path: str | Path = DEFAULT_CORPUS_PATH,
    device: str = "cpu",
    duration_temperature: float = 0.0,
    noise_scale: float = 0.0,
    seed: int = 20261227,
) -> dict[str, Any]:
    if device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA requested but unavailable; no CPU fallback used.")

    out_root = Path(output_dir).expanduser().resolve()
    if out_root.exists():
        raise FileExistsError(f"Refusing to overwrite existing output directory: {out_root}")

    language, cases = _load_cases(corpus_path)
    vocab = load_vocabulary_json(vocabulary_json)
    tokenizer = HindiTextTokenizer(vocab)

    ckpt_dir = Path(checkpoint_dir).expanduser().resolve()
    _, meta = _read_and_verify_metadata(
        ckpt_dir,
        checkpoint_name,
        expected_architecture_id=FULL_MODEL_ARCHITECTURE_ID,
    )
    model_cfg = ChitraFullModelConfig.from_dict(meta.config["model"])
    model = ChitraFullModel(model_cfg).to(device)
    load_prototype_checkpoint(
        ckpt_dir,
        checkpoint_name,
        expected_architecture_id=FULL_MODEL_ARCHITECTURE_ID,
        modules=model.checkpoint_modules(),
        map_location=device,
    )
    model.eval()

    out_root.mkdir(parents=True, exist_ok=False)
    results: list[dict[str, Any]] = []
    for case in cases:
        wav_path = out_root / f"{case['id']}.wav"
        try:
            tokenized = tokenizer.tokenize(case["text"], language)
            if tokenized.token_count < 1:
                raise ValueError("Tokenized Hindi input is empty.")
            tokens = torch.tensor([tokenized.token_ids], dtype=torch.long, device=device)
            lengths = torch.tensor([tokenized.token_count], dtype=torch.long, device=device)
            gen = torch.Generator(device=device).manual_seed(seed)
            out = model.synthesize(
                tokens,
                lengths,
                duration_temperature=duration_temperature,
                noise_scale=noise_scale,
                generator=gen,
            )
            valid_len = int(out.waveform_lengths[0].item())
            wav_bytes = encode_pcm16_wav_bytes(out.waveforms[0, 0, :valid_len], out.sample_rate_hz)
            write_wav_atomically(wav_path, wav_bytes)
            diagnostics = analyze_wav(wav_path, required_sample_rate_hz=out.sample_rate_hz).to_dict()
            results.append(
                {
                    "case_id": case["id"],
                    "category": case["category"],
                    "status": "pass_file_checks",
                    "output_file": wav_path.name,
                    "diagnostics": diagnostics,
                }
            )
        except Exception as exc:
            results.append(
                {
                    "case_id": case["id"],
                    "category": case["category"],
                    "status": "failed",
                    "error_type": type(exc).__name__,
                }
            )

    passed = sum(1 for item in results if item["status"] == "pass_file_checks")
    report = {
        "schema_version": 1,
        "speaker_label": BASELINE_LABEL,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "language": language,
        "checkpoint_step": meta.step,
        "sample_rate_hz": model_cfg.sample_rate_hz,
        "offline_only": True,
        "case_count": len(results),
        "file_check_passed": passed,
        "failed": len(results) - passed,
        "results": results,
        "review_warning": (
            "Rasa baseline (not ASSET-007). File checks are not speech-quality or "
            "speaker-similarity scores; perform human listening review separately."
        ),
    }
    (out_root / "baseline_evaluation_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return report


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Evaluate a local DEC-022 Rasa baseline checkpoint on the 12-case Hindi corpus."
    )
    parser.add_argument("--checkpoint-dir", required=True)
    parser.add_argument("--checkpoint-name", required=True)
    parser.add_argument("--vocabulary-json", required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--corpus-path", default=str(DEFAULT_CORPUS_PATH))
    parser.add_argument("--device", choices=("cpu", "cuda"), default="cpu")
    parser.add_argument("--duration-temperature", type=float, default=0.0)
    parser.add_argument("--noise-scale", type=float, default=0.0)
    parser.add_argument("--seed", type=int, default=20261227)
    args = parser.parse_args()

    report = evaluate_rasa_custom_baseline(
        checkpoint_dir=args.checkpoint_dir,
        checkpoint_name=args.checkpoint_name,
        vocabulary_json=args.vocabulary_json,
        output_dir=args.output_dir,
        corpus_path=args.corpus_path,
        device=args.device,
        duration_temperature=args.duration_temperature,
        noise_scale=args.noise_scale,
        seed=args.seed,
    )
    print(
        json.dumps(
            {
                "status": "ok",
                "speaker_label": report["speaker_label"],
                "checkpoint_step": report["checkpoint_step"],
                "case_count": report["case_count"],
                "file_check_passed": report["file_check_passed"],
                "failed": report["failed"],
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
