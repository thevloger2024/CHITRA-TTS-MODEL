"""Build a local-only, transcript-aware CHITRA voice dataset package.

Private audio and transcripts must remain outside Git. This module only prepares
working WAVs and local metadata; it does not perform ASR, train a model, or clone a voice.
"""
from __future__ import annotations

import hashlib
import json
import math
import shutil
import subprocess
import tempfile
import wave
from pathlib import Path, PurePosixPath
from typing import Any

TARGET_SAMPLE_RATE_HZ = 24_000
TARGET_CHANNELS = 1
TARGET_SAMPLE_WIDTH_BYTES = 2
MIN_UTTERANCE_SECONDS = 0.75
MAX_UTTERANCE_SECONDS = 20.0


class PrivateDatasetError(RuntimeError):
    """Raised when a private dataset cannot be prepared safely."""


def _require_json_integer(value: object, field: str) -> int:
    """Accept only a JSON integer; bool and coercible strings/floats are invalid."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise PrivateDatasetError(f"{field} JSON integer होना चाहिए।")
    return value


def _require_json_number(value: object, field: str) -> float:
    """Accept finite JSON numbers without silently coercing strings or booleans."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise PrivateDatasetError(f"{field} JSON number होना चाहिए।")
    try:
        number = float(value)
    except (OverflowError, ValueError) as exc:
        raise PrivateDatasetError(f"{field} finite JSON number होना चाहिए।") from exc
    if not math.isfinite(number):
        raise PrivateDatasetError(f"{field} finite JSON number होना चाहिए।")
    return number


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise PrivateDatasetError(f"JSON file पढ़ी नहीं जा सकी: {path.name}: {exc}") from exc


def load_segments_manifest(path: str | Path) -> tuple[Path, list[dict[str, Any]]]:
    """Load and validate a VAD segment manifest without accepting path traversal."""
    manifest_path = Path(path).expanduser().resolve()
    if not manifest_path.is_file():
        raise PrivateDatasetError(f"Segments manifest नहीं मिली: {manifest_path}")
    raw = _read_json(manifest_path)
    if not isinstance(raw, list) or not raw:
        raise PrivateDatasetError("Segments manifest में कम-से-कम एक segment होना चाहिए।")

    root = manifest_path.parent.resolve()
    validated: list[dict[str, Any]] = []
    seen: set[int] = set()
    for item in raw:
        if not isinstance(item, dict):
            raise PrivateDatasetError("हर segment entry JSON object होनी चाहिए।")
        number = _require_json_integer(item.get("segment"), "segment")
        relative_name = item.get("file")
        if not isinstance(relative_name, str) or not relative_name.strip():
            raise PrivateDatasetError("Segment file path non-empty JSON string होना चाहिए।")
        start = _require_json_number(item.get("start_seconds"), "start_seconds")
        end = _require_json_number(item.get("end_seconds"), "end_seconds")
        duration = _require_json_number(item.get("duration_seconds", end - start), "duration_seconds")
        if number <= 0 or number in seen:
            raise PrivateDatasetError("Segment number positive और unique होना चाहिए।")
        seen.add(number)
        relative = PurePosixPath(relative_name)
        if "\\" in relative_name or ":" in relative_name or relative.is_absolute() or ".." in relative.parts:
            raise PrivateDatasetError(f"Segment path manifest folder से बाहर जा रहा है: {relative_name}")
        source = (root / Path(*relative.parts)).resolve()
        if root not in source.parents or not source.is_file():
            raise PrivateDatasetError(f"Segment audio file नहीं मिली या manifest folder से बाहर है: {relative_name}")
        if start < 0 or end <= start or duration <= 0 or abs((end - start) - duration) > 0.10:
            raise PrivateDatasetError(f"Segment {number} का time range गलत है।")
        if not MIN_UTTERANCE_SECONDS <= duration <= MAX_UTTERANCE_SECONDS:
            raise PrivateDatasetError(
                f"Segment {number} की अवधि {duration:.2f}s है; अपेक्षित सीमा "
                f"{MIN_UTTERANCE_SECONDS:.2f}–{MAX_UTTERANCE_SECONDS:.2f}s है।"
            )
        validated.append({
            "segment": number,
            "file": source,
            "start_seconds": round(start, 3),
            "end_seconds": round(end, 3),
            "duration_seconds": round(duration, 3),
        })
    validated.sort(key=lambda entry: entry["segment"])
    return root, validated


def load_transcript_annotations(
    path: str | Path | None, segment_numbers: set[int]
) -> dict[int, dict[str, Any]]:
    """Load transcript text and preserve its verification state without promoting drafts."""
    if path is None:
        return {}
    transcript_path = Path(path).expanduser().resolve()
    if not transcript_path.is_file():
        raise PrivateDatasetError(f"Transcript file नहीं मिली: {transcript_path}")
    raw = _read_json(transcript_path)
    if not isinstance(raw, list):
        raise PrivateDatasetError("Transcript file JSON array होनी चाहिए।")
    annotations: dict[int, dict[str, Any]] = {}
    for item in raw:
        if not isinstance(item, dict):
            raise PrivateDatasetError("हर transcript entry JSON object होनी चाहिए।")
        number = _require_json_integer(item.get("segment"), "transcript segment")
        if number not in segment_numbers:
            raise PrivateDatasetError(f"Transcript में अनजान segment number है: {number}")
        if number in annotations:
            raise PrivateDatasetError(f"Segment {number} के duplicate transcript entries हैं।")
        text = item.get("text")
        verified = item.get("verified") is True
        if text is not None and (not isinstance(text, str) or not text.strip()):
            raise PrivateDatasetError(f"Segment {number} का draft text खाली या गलत प्रकार का है।")
        if verified and not isinstance(text, str):
            raise PrivateDatasetError(f"Verified segment {number} का text खाली नहीं हो सकता।")
        if isinstance(text, str) and text.strip():
            annotations[number] = {
                "text": text.strip(),
                "verified": verified,
                "source": str(item.get("transcript_source", "owner_supplied")),
            }
    return annotations


def load_verified_transcripts(path: str | Path | None, segment_numbers: set[int]) -> dict[int, str]:
    """Return only human-marked verified text; drafts are intentionally excluded."""
    annotations = load_transcript_annotations(path, segment_numbers)
    return {
        number: item["text"]
        for number, item in annotations.items()
        if item["verified"] is True
    }


def _inspect_wav(path: Path) -> dict[str, Any]:
    try:
        with wave.open(str(path), "rb") as reader:
            sample_rate = reader.getframerate()
            channels = reader.getnchannels()
            sample_width = reader.getsampwidth()
            frames = reader.getnframes()
            compression = reader.getcomptype()
    except (wave.Error, OSError) as exc:
        raise PrivateDatasetError(f"तैयार WAV पढ़ी नहीं जा सकी: {path.name}: {exc}") from exc
    if compression != "NONE" or sample_rate != TARGET_SAMPLE_RATE_HZ or channels != TARGET_CHANNELS or sample_width != TARGET_SAMPLE_WIDTH_BYTES or frames <= 0:
        raise PrivateDatasetError(f"WAV contract गलत है: {path.name}; 24 kHz mono PCM-16 अपेक्षित है।")
    return {
        "sample_rate_hz": sample_rate,
        "channels": channels,
        "sample_width_bytes": sample_width,
        "duration_seconds": round(frames / sample_rate, 3),
    }


def prepare_private_dataset(
    segments_manifest: str | Path,
    output_dir: str | Path,
    *,
    speaker_id: str = "ASSET-007",
    transcripts_path: str | Path | None = None,
    master_wav: str | Path | None = None,
    ffmpeg: str = "ffmpeg",
) -> Path:
    """Create a private dataset with resampled VAD clips and a transcript template.

    Output is never written into Git-tracked files by this function. The caller
    should choose prototype/python/private_voice/<dataset-name> inside the repo;
    that folder is ignored by .gitignore.
    """
    if not speaker_id or not speaker_id[0].isalnum() or any(not (ch.isalnum() or ch in "_-") for ch in speaker_id):
        raise PrivateDatasetError("speaker_id केवल अक्षर, अंक, underscore और hyphen से बनना चाहिए।")
    root, segments = load_segments_manifest(segments_manifest)
    annotations = load_transcript_annotations(transcripts_path, {item["segment"] for item in segments})
    transcripts = {number: item["text"] for number, item in annotations.items() if item["verified"]}
    ffmpeg_path = shutil.which(ffmpeg)
    if not ffmpeg_path:
        raise PrivateDatasetError(f"FFmpeg नहीं मिला: {ffmpeg}")

    target = Path(output_dir).expanduser().resolve()
    if target.exists():
        raise PrivateDatasetError(f"Output पहले से मौजूद है; overwrite नहीं किया गया: {target}")
    target.parent.mkdir(parents=True, exist_ok=True)
    temp_dir = Path(tempfile.mkdtemp(prefix=f".{target.name}-", dir=str(target.parent)))
    try:
        audio_dir = temp_dir / "audio"
        audio_dir.mkdir()
        records: list[dict[str, Any]] = []
        template: list[dict[str, Any]] = []
        for item in segments:
            number = item["segment"]
            utterance_id = f"{speaker_id.lower().replace('-', '_')}_utt_{number:04d}"
            relative_output = Path("audio") / f"{utterance_id}.wav"
            output_audio = temp_dir / relative_output
            command = [
                ffmpeg_path, "-nostdin", "-hide_banner", "-loglevel", "error", "-y",
                "-i", str(item["file"]), "-vn", "-ac", str(TARGET_CHANNELS),
                "-ar", str(TARGET_SAMPLE_RATE_HZ), "-c:a", "pcm_s16le", str(output_audio),
            ]
            try:
                subprocess.run(command, check=True, capture_output=True, text=True)
            except (OSError, subprocess.CalledProcessError) as exc:
                detail = getattr(exc, "stderr", "") or str(exc)
                raise PrivateDatasetError(f"FFmpeg segment {number} convert नहीं कर सका: {detail[-1000:]}") from exc
            audio_info = _inspect_wav(output_audio)
            annotation = annotations.get(number)
            text = transcripts.get(number)
            draft = annotation["text"] if annotation and not annotation["verified"] else None
            records.append({
                "utterance_id": utterance_id,
                "speaker_id": speaker_id,
                "audio_filepath": relative_output.as_posix(),
                "text": text,
                "transcript_draft": draft,
                "transcript_status": (
                    "verified" if text else
                    "owner_supplied_draft_pending_audio_verification" if draft else
                    "pending_human_transcription"
                ),
                "transcript_source": annotation["source"] if annotation else None,
                "language": "hi" if annotation else "und",
                "code_switching_languages": ["en"] if annotation else [],
                "source_start_seconds": item["start_seconds"],
                "source_end_seconds": item["end_seconds"],
                "duration_seconds": audio_info["duration_seconds"],
                "sample_rate_hz": audio_info["sample_rate_hz"],
                "channels": audio_info["channels"],
                "sample_width_bytes": audio_info["sample_width_bytes"],
                "sha256": sha256_file(output_audio),
                "split": "unassigned",
                "source_segmentation": "voice_activity_detection_not_sentence_alignment",
            })
            template.append({
                "segment": number,
                "utterance_id": utterance_id,
                "text": annotation["text"] if annotation else "",
                "verified": bool(annotation and annotation["verified"]),
                "transcript_source": annotation["source"] if annotation else None,
            })

        master_digest = None
        if master_wav is not None:
            master_path = Path(master_wav).expanduser().resolve()
            if not master_path.is_file():
                raise PrivateDatasetError(f"Master WAV नहीं मिली: {master_path}")
            source_dir = temp_dir / "source"
            source_dir.mkdir()
            private_master = source_dir / "cleaned_master.wav"
            shutil.copy2(master_path, private_master)
            master_digest = sha256_file(private_master)

        (temp_dir / "dataset_manifest.jsonl").write_text(
            "".join(json.dumps(record, ensure_ascii=False) + "\n" for record in records),
            encoding="utf-8",
        )
        (temp_dir / "transcript_template.json").write_text(
            json.dumps(template, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        transcript_complete = len(transcripts) == len(segments)
        transcript_draft_count = sum(1 for item in annotations.values() if not item["verified"])
        metadata = {
            "dataset_id": target.name,
            "dataset_version": "0.1.0",
            "speaker_id": speaker_id,
            "status": "prepared_unannotated" if not transcript_complete else "transcribed_requires_review",
            "sample_count": len(records),
            "total_utterance_seconds": round(sum(r["duration_seconds"] for r in records), 3),
            "audio_format": "WAV / PCM signed 16-bit / mono / 24000 Hz",
            "transcript_complete": transcript_complete,
            "transcript_draft_count": transcript_draft_count,
            "transcript_verified_count": len(transcripts),
            "split_status": "unassigned; one recording session is insufficient for leakage-safe train/validation/test splits",
            "training_ready": False,
            "training_authorized": False,
            "speaker_permission_review_required": True,
            "model_candidate": None,
            "master_cleaned_wav_sha256": master_digest,
            "privacy": "PRIVATE_LOCAL_ONLY; do not commit or upload audio, transcript, embeddings or generated speech",
        }
        (temp_dir / "dataset_metadata.json").write_text(
            json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        (temp_dir / "README.md").write_text(
            "# Private CHITRA voice dataset\n\n"
            "This is a local-only working dataset. It contains private speech audio and must never be committed or uploaded.\n\n"
            f"- Speaker reference: `{speaker_id}`\n"
            f"- Utterances: {len(records)}\n"
            "- Format: mono 24 kHz PCM-16 WAV (compatible with the current local reference helper)\n"
            "- Segmentation: VAD windows, not sentence-aligned labels\n"
            "- Transcripts: see `transcript_template.json`; enter exact spoken words and set `verified` only after human listening\n"
            "- Split: unassigned; do not train/evaluate on this one-session pilot\n"
            "- Training: blocked; no backend/model is selected and this preparation is not training authorization\n\n"
            "Keep the source recording immutable. Do not infer or auto-fill transcript text. Re-run preparation to a new output folder rather than overwriting an existing dataset.\n",
            encoding="utf-8",
        )
        target.parent.mkdir(parents=True, exist_ok=True)
        temp_dir.rename(target)
    except Exception:
        shutil.rmtree(temp_dir, ignore_errors=True)
        raise
    return target
