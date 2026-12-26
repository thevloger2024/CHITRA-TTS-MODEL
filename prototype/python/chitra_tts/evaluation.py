"""Local, repeatable Hindi TTS corpus runner.

All generated audio and reports are written to the ignored local output folder.
No reference transcript, source audio, embedding, or model weights are copied.
"""
from __future__ import annotations

import json
import os
import re
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .audio_diagnostics import analyze_wav
from .contracts import VoiceRequest
from .demo import enable_local_only_mode, write_wav_atomically
from .kit import VoiceKit

PYTHON_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CORPUS_PATH = PYTHON_ROOT / "evaluation" / "hindi_baseline_corpus.json"
DEFAULT_OUTPUT_ROOT = PYTHON_ROOT / "output" / "hindi-evaluation"
_MAX_CASES = 100
_MAX_TEXT_CHARS = 5_000
_CASE_ID_PATTERN = re.compile(r"^[A-Za-z0-9_-]{1,64}$")


class EvaluationCorpusError(ValueError):
    """The local Hindi evaluation corpus is invalid."""


def _load_cases(corpus_path: str | Path) -> tuple[str, list[dict[str, str]]]:
    path = Path(corpus_path).expanduser()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise EvaluationCorpusError(f"Could not read the Hindi evaluation corpus: {type(exc).__name__}") from exc

    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise EvaluationCorpusError("Unsupported Hindi evaluation corpus schema.")
    language = data.get("language")
    if language != "hi-IN":
        raise EvaluationCorpusError("The current evaluation runner accepts only hi-IN corpus text.")
    raw_cases = data.get("cases")
    if not isinstance(raw_cases, list) or not 1 <= len(raw_cases) <= _MAX_CASES:
        raise EvaluationCorpusError(f"Corpus must contain between 1 and {_MAX_CASES} cases.")

    cases: list[dict[str, str]] = []
    seen_ids: set[str] = set()
    for index, item in enumerate(raw_cases):
        if not isinstance(item, dict):
            raise EvaluationCorpusError(f"Corpus case {index + 1} must be an object.")
        case_id = item.get("id")
        text = item.get("text")
        category = item.get("category", "uncategorized")
        if not isinstance(case_id, str) or not _CASE_ID_PATTERN.fullmatch(case_id):
            raise EvaluationCorpusError(f"Corpus case {index + 1} has an invalid id.")
        if case_id in seen_ids:
            raise EvaluationCorpusError(f"Duplicate corpus case id: {case_id}")
        if not isinstance(text, str) or not text.strip() or len(text) > _MAX_TEXT_CHARS:
            raise EvaluationCorpusError(f"Corpus case {case_id} has empty or oversized text.")
        if not isinstance(category, str) or not category.strip():
            raise EvaluationCorpusError(f"Corpus case {case_id} has an invalid category.")
        seen_ids.add(case_id)
        cases.append({"id": case_id, "category": category, "text": text.strip()})
    return language, cases


def _write_json_atomically(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            prefix=f".{path.name}.",
            suffix=".tmp",
            dir=str(path.parent),
            delete=False,
        ) as handle:
            temporary_path = Path(handle.name)
            json.dump(data, handle, ensure_ascii=False, indent=2, allow_nan=False)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_path, path)
    except Exception:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)
        raise


def run_hindi_evaluation(
    voice: VoiceKit,
    *,
    corpus_path: str | Path = DEFAULT_CORPUS_PATH,
    output_root: str | Path = DEFAULT_OUTPUT_ROOT,
) -> dict[str, Any]:
    """Generate every corpus item offline and save technical WAV diagnostics.

    The result is a private local report. It does not grade pronunciation,
    naturalness, intelligibility, or similarity to the target speaker.
    """
    enable_local_only_mode()
    status = voice.status()
    if not status.ready:
        raise RuntimeError(status.message or "Selected voice is not ready for evaluation.")
    if not status.offline_only:
        raise RuntimeError("Evaluation is blocked because the provider is not offline-only.")

    language, cases = _load_cases(corpus_path)
    started_at = datetime.now(timezone.utc).isoformat()
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S") + "-" + uuid.uuid4().hex[:8]
    run_dir = Path(output_root).expanduser() / run_id
    run_dir.mkdir(parents=True, exist_ok=False)

    results: list[dict[str, Any]] = []
    for case in cases:
        wav_path = run_dir / f"{case['id']}.wav"
        try:
            audio = voice.synthesize(VoiceRequest(case["text"], language=language))
            write_wav_atomically(wav_path, audio.data)
            diagnostics = analyze_wav(wav_path).to_dict()
            results.append({
                "case_id": case["id"],
                "category": case["category"],
                "status": "pass_file_checks",
                "output_file": wav_path.name,
                "diagnostics": diagnostics,
            })
        except Exception as exc:
            results.append({
                "case_id": case["id"],
                "category": case["category"],
                "status": "failed",
                "error_type": type(exc).__name__,
            })

    passed = sum(item["status"] == "pass_file_checks" for item in results)
    failed = len(results) - passed
    report: dict[str, Any] = {
        "schema_version": 1,
        "created_at_utc": started_at,
        "language": language,
        "voice_asset_id": status.voice_asset_id,
        "offline_only": status.offline_only,
        "case_count": len(results),
        "file_check_passed": passed,
        "failed": failed,
        "results": results,
        "review_warning": (
            "File checks are not speech-quality or speaker-similarity scores. "
            "Listen to every WAV and review pronunciation, intelligibility, naturalness, "
            "and ASSET-007 similarity separately."
        ),
    }
    report_path = run_dir / "evaluation_report.json"
    _write_json_atomically(report_path, report)
    report["report_file"] = report_path.name
    report["output_directory"] = str(run_dir)
    return report
