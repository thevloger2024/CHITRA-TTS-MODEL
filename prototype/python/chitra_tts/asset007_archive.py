"""Fail-closed, local-only validation of the private ASSET-007 R5 archive.

This module inspects a ZIP in place. It does not extract, upload, print, or return
private transcript/audio content. ZIP integrity and training readiness are
reported as separate gates.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import math
import re
import stat
import wave
import zipfile
from pathlib import PurePosixPath
from typing import Any

class Asset007ArchiveError(ValueError):
    """The private ASSET-007 archive is malformed or unsafe to inspect."""

_SHA256 = re.compile(r"^[0-9a-fA-F]{64}$")
_CHECKSUM_LINE = re.compile(r"^([0-9a-fA-F]{64})[ \t]+\*?(.+?)\s*$")
_LATIN_TOKEN = re.compile(r"[A-Za-z]+")
_MAX_ARCHIVE_BYTES = 512 * 1024 * 1024
_MAX_UNCOMPRESSED_BYTES = 512 * 1024 * 1024
_MAX_MEMBER_BYTES = 128 * 1024 * 1024
_MAX_MEMBERS = 2048
_MIN_SPLIT_SESSIONS = 3


def _safe_path(value: object) -> PurePosixPath:
    if not isinstance(value, str) or not value or "\\" in value:
        raise Asset007ArchiveError("ZIP में unsafe या खाली relative path मिला।")
    parts = value.split("/")
    path = PurePosixPath(value)
    if value.startswith("/") or path.is_absolute() or (parts and ":" in parts[0]):
        raise Asset007ArchiveError("ZIP में absolute/drive-qualified path स्वीकार नहीं है।")
    if any(part in ("", ".", "..") for part in parts):
        raise Asset007ArchiveError("ZIP में path traversal या non-canonical path मिला।")
    return path


def _json(raw: bytes, label: str) -> Any:
    try:
        return json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise Asset007ArchiveError(label + " वैध UTF-8 JSON नहीं है।") from exc


def _read_checksums(raw: bytes, files: dict[str, zipfile.ZipInfo], zf: zipfile.ZipFile, root: str) -> dict[str, Any]:
    try:
        lines = raw.decode("utf-8-sig").splitlines()
    except UnicodeDecodeError as exc:
        raise Asset007ArchiveError("SHA256SUMS_R5.txt UTF-8 नहीं है।") from exc
    expected: dict[str, str] = {}
    seen_folded: set[str] = set()
    for line_no, raw_line in enumerate(lines, 1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        match = _CHECKSUM_LINE.fullmatch(line)
        if not match:
            raise Asset007ArchiveError("SHA256SUMS_R5.txt की line " + str(line_no) + " गलत format में है।")
        digest, relative = match.groups()
        normalized = _safe_path(relative).as_posix()
        folded = normalized.casefold()
        if folded in seen_folded:
            raise Asset007ArchiveError("SHA256SUMS_R5.txt में case-insensitive duplicate path मिला।")
        seen_folded.add(folded)
        expected[normalized] = digest.lower()

    archive_paths = {
        name[len(root):] for name in files
        if name.startswith(root) and name != root + "SHA256SUMS_R5.txt"
    }
    missing = sorted(archive_paths - set(expected))
    extra = sorted(set(expected) - archive_paths)
    mismatches: list[str] = []
    checked = 0
    for relative, digest in expected.items():
        name = root + relative
        if name not in files:
            continue
        checked += 1
        if hashlib.sha256(zf.read(name)).hexdigest() != digest:
            mismatches.append(relative)
    ok = not (missing or extra or mismatches)
    return {
        "status": "PASS" if ok else "FAIL",
        "entries_checked": checked,
        "archive_files_without_checksum_count": len(missing),
        "checksum_paths_not_in_archive_count": len(extra),
        "hash_mismatch_count": len(mismatches),
    }


def _wav_info(raw: bytes) -> dict[str, Any]:
    try:
        with wave.open(io.BytesIO(raw), "rb") as reader:
            info = {
                "sample_rate_hz": reader.getframerate(),
                "channels": reader.getnchannels(),
                "sample_width_bytes": reader.getsampwidth(),
                "frames": reader.getnframes(),
                "duration_seconds": round(reader.getnframes() / reader.getframerate(), 3) if reader.getframerate() else 0.0,
                "compression": reader.getcomptype(),
                "payload_bytes": len(reader.readframes(reader.getnframes())),
            }
    except (wave.Error, EOFError, OSError) as exc:
        raise Asset007ArchiveError("Archive के WAV header/payload को पढ़ा नहीं जा सका।") from exc
    if info["frames"] <= 0 or info["compression"] != "NONE":
        raise Asset007ArchiveError("Archive में खाली या compressed WAV मिला।")
    if info["payload_bytes"] != info["frames"] * info["channels"] * info["sample_width_bytes"]:
        raise Asset007ArchiveError("WAV payload अधूरा है।")
    return info


def _word_alignment_info(raw: bytes, manifest: dict[str, Any]) -> dict[str, int]:
    counts = {
        "rows": 0, "verified": 0, "time_errors": 0,
        "segment_errors": 0, "index_errors": 0, "empty_word_labels": 0,
        "segments_without_word_rows": 0,
    }
    try:
        reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig")))
        required = {"segment_id", "word_index_in_segment", "word", "start_seconds_est", "end_seconds_est", "verified_word_boundary"}
        if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
            raise Asset007ArchiveError("Word timestamp CSV में आवश्यक columns नहीं हैं।")
        rows = list(reader)
    except Asset007ArchiveError:
        raise
    except (UnicodeDecodeError, csv.Error):
        raise Asset007ArchiveError("Word timestamp CSV पढ़ी नहीं जा सकी।") from None
    counts["rows"] = len(rows)
    bounds: dict[str, tuple[float, float]] = {}
    segments = manifest.get("segments")
    if not isinstance(segments, list):
        counts["segment_errors"] += 1
        segments = []
    for item in segments:
        if not isinstance(item, dict) or not isinstance(item.get("segment_id"), str):
            counts["segment_errors"] += 1
            continue
        try:
            start_bound = float(item.get("start_seconds"))
            end_bound = float(item.get("end_seconds"))
            segment_id = item["segment_id"].strip()
            if not segment_id or segment_id in bounds or not (math.isfinite(start_bound) and math.isfinite(end_bound) and 0 <= start_bound < end_bound):
                raise ValueError
            bounds[segment_id] = (start_bound, end_bound)
        except (TypeError, ValueError, OverflowError):
            counts["segment_errors"] += 1
    indexes: dict[str, list[int]] = {}
    for row in rows:
        flag = str(row.get("verified_word_boundary", "")).strip().casefold()
        counts["verified"] += int(flag in {"true", "1", "yes"})
        word = row.get("word")
        if not isinstance(word, str) or not word.strip():
            counts["empty_word_labels"] += 1
        segment_id = str(row.get("segment_id", "")).strip()
        if not segment_id:
            counts["segment_errors"] += 1
        try:
            index = int(row.get("word_index_in_segment", ""))
            start = float(row.get("start_seconds_est", ""))
            end = float(row.get("end_seconds_est", ""))
            if index <= 0 or not (math.isfinite(start) and math.isfinite(end) and 0 <= start < end):
                counts["time_errors"] += 1
            if segment_id:
                indexes.setdefault(segment_id, []).append(index)
            segment_bounds = bounds.get(segment_id)
            if segment_bounds is None or start < segment_bounds[0] - 0.05 or end > segment_bounds[1] + 0.05:
                counts["segment_errors"] += 1
        except (TypeError, ValueError, OverflowError):
            counts["time_errors"] += 1
    for values in indexes.values():
        if values != list(range(1, len(values) + 1)):
            counts["index_errors"] += 1
    counts["segments_without_word_rows"] = sum(1 for segment_id in bounds if segment_id not in indexes)
    return counts


def _validate_asset007_r5_archive_impl(archive_path: str) -> dict[str, Any]:
    """Return a sanitized integrity/readiness report for a private ASSET-007 R5 ZIP."""
    from pathlib import Path

    path = Path(archive_path).expanduser()
    if not path.is_file():
        raise Asset007ArchiveError("दिया गया R5 ZIP archive नहीं मिला।")
    if path.stat().st_size <= 0 or path.stat().st_size > _MAX_ARCHIVE_BYTES:
        raise Asset007ArchiveError("ZIP का आकार अनुमत सीमा से बाहर है।")
    try:
        zf = zipfile.ZipFile(path, "r")
    except (OSError, zipfile.BadZipFile) as exc:
        raise Asset007ArchiveError("R5 ZIP खोला नहीं जा सका।") from exc

    with zf:
        infos = zf.infolist()
        if not infos or len(infos) > _MAX_MEMBERS:
            raise Asset007ArchiveError("ZIP entries की संख्या अनुमत सीमा से बाहर है।")
        if sum(item.file_size for item in infos) > _MAX_UNCOMPRESSED_BYTES or any(item.file_size > _MAX_MEMBER_BYTES for item in infos):
            raise Asset007ArchiveError("ZIP का uncompressed आकार अनुमत सीमा से बाहर है।")

        files: dict[str, zipfile.ZipInfo] = {}
        roots: set[str] = set()
        seen_paths: set[str] = set()
        for item in infos:
            is_directory = item.is_dir()
            raw_name = item.filename[:-1] if is_directory and item.filename.endswith("/") else item.filename
            safe = _safe_path(raw_name)
            folded_path = safe.as_posix().casefold()
            if folded_path in seen_paths:
                raise Asset007ArchiveError("ZIP में case-insensitive duplicate path मिला।")
            seen_paths.add(folded_path)
            if item.flag_bits & 0x1:
                raise Asset007ArchiveError("Encrypted ZIP entries स्वीकार नहीं हैं।")
            mode = (item.external_attr >> 16) & 0xFFFF
            file_type = stat.S_IFMT(mode)
            if stat.S_ISLNK(mode):
                raise Asset007ArchiveError("ZIP में symbolic link स्वीकार नहीं है।")
            if is_directory:
                if file_type not in (0, stat.S_IFDIR):
                    raise Asset007ArchiveError("ZIP directory entry का file type गलत है।")
                continue
            if file_type not in (0, stat.S_IFREG):
                raise Asset007ArchiveError("ZIP में non-regular file स्वीकार नहीं है।")
            if item.filename in files:
                raise Asset007ArchiveError("ZIP में duplicate file path मिला।")
            if len(safe.parts) < 2:
                raise Asset007ArchiveError("हर ZIP file एक dataset root folder में होनी चाहिए।")
            roots.add(safe.parts[0] + "/")
            files[item.filename] = item
        if len(roots) != 1:
            raise Asset007ArchiveError("ZIP में एक ही dataset root folder अपेक्षित है।")
        root = next(iter(roots))
        if zf.testzip() is not None:
            raise Asset007ArchiveError("ZIP CRC integrity check failed.")

        manifest_name = root + "metadata/dataset_manifest_R5.json"
        checksum_name = root + "SHA256SUMS_R5.txt"
        consent_name = root + "consent/consent_status_user_attested.json"
        if not {manifest_name, checksum_name, consent_name}.issubset(files):
            raise Asset007ArchiveError("R5 archive में required manifest/checksum/permission files नहीं मिलीं।")

        checksum_report = _read_checksums(zf.read(checksum_name), files, zf, root)
        manifest = _json(zf.read(manifest_name), "dataset_manifest_R5.json")
        if not isinstance(manifest, dict) or manifest.get("dataset_id") != "ASSET_007" or manifest.get("dataset_revision") != "R5":
            raise Asset007ArchiveError("Dataset manifest ASSET_007 R5 पहचान से मेल नहीं खाता।")
        if manifest.get("inventory_scope") != "All package files other than this self-referential manifest and SHA256SUMS.txt.":
            raise Asset007ArchiveError("Dataset manifest inventory scope अस्पष्ट है; inventory verification रोकी गई।")

        records = manifest.get("files")
        if not isinstance(records, list):
            raise Asset007ArchiveError("Dataset manifest में files सूची नहीं है।")
        declared: dict[str, dict[str, Any]] = {}
        for record in records:
            if not isinstance(record, dict):
                raise Asset007ArchiveError("Dataset manifest में गलत file entry है।")
            name = _safe_path(record.get("path")).as_posix()
            if name in declared:
                raise Asset007ArchiveError("Dataset manifest में duplicate file path है।")
            declared[name] = record

        archive_paths = {
            name[len(root):] for name in files
            if name not in (manifest_name, checksum_name)
        }
        declared_paths = set(declared)
        missing = sorted(declared_paths - archive_paths)
        unlisted = sorted(archive_paths - declared_paths)
        size_errors: list[str] = []
        hash_errors: list[str] = []
        checked = 0
        for relative in sorted(declared_paths & archive_paths):
            record = declared[relative]
            raw = zf.read(root + relative)
            expected_size = record.get("size_bytes")
            expected_hash = record.get("sha256")
            if isinstance(expected_size, bool) or not isinstance(expected_size, int) or expected_size != len(raw):
                size_errors.append(relative)
            if not isinstance(expected_hash, str) or not _SHA256.fullmatch(expected_hash) or hashlib.sha256(raw).hexdigest() != expected_hash.lower():
                hash_errors.append(relative)
            checked += 1
        inventory_report = {
            "status": "PASS" if not (missing or unlisted or size_errors or hash_errors) else "FAIL",
            "declared_file_count": len(declared),
            "archive_file_count_excluding_control_files": len(archive_paths),
            "matching_files_checked": checked,
            "declared_but_missing_count": len(missing),
            "unlisted_archive_file_count": len(unlisted),
            "size_mismatch_count": len(size_errors),
            "sha256_mismatch_count": len(hash_errors),
            "declared_but_missing_files_count": len(missing),
            "unlisted_archive_files_count": len(unlisted),
            "size_mismatch_files_count": len(size_errors),
            "sha256_mismatch_files_count": len(hash_errors),
        }

        consent = _json(zf.read(consent_name), "consent declaration")
        if not isinstance(consent, dict):
            raise Asset007ArchiveError("Permission declaration JSON object नहीं है।")
        speaker = manifest.get("speaker") if isinstance(manifest.get("speaker"), dict) else {}
        transcript = manifest.get("transcript") if isinstance(manifest.get("transcript"), dict) else {}
        word_alignment = transcript.get("word_alignment") if isinstance(transcript.get("word_alignment"), dict) else {}
        readiness = manifest.get("training_readiness") if isinstance(manifest.get("training_readiness"), dict) else {}
        recording = manifest.get("recording") if isinstance(manifest.get("recording"), dict) else {}
        source_recording_count = recording.get("dataset_recording_count", 0)
        if isinstance(source_recording_count, bool) or not isinstance(source_recording_count, int):
            source_recording_count = 0

        session_splits = manifest.get("session_splits")
        split_counts = {"train": 0, "validation": 0, "test": 0}
        split_valid = False
        if isinstance(session_splits, dict):
            sets: dict[str, set[str]] = {}
            duplicate_split_ids = False
            for split_name in split_counts:
                values = session_splits.get(split_name)
                if isinstance(values, list) and all(isinstance(v, str) and v.strip() for v in values):
                    sets[split_name] = {v.strip() for v in values}
                    split_counts[split_name] = len(sets[split_name])
                    if len(sets[split_name]) != len(values):
                        duplicate_split_ids = True
            if len(sets) == 3 and all(split_counts[k] for k in split_counts):
                combined = set().union(*sets.values())
                split_valid = (
                    not duplicate_split_ids
                    and sum(len(x) for x in sets.values()) == len(combined)
                    and len(combined) >= _MIN_SPLIT_SESSIONS
                )

        word_stats = {"rows": 0, "verified": 0, "time_errors": 0, "segment_errors": 0, "index_errors": 0}
        word_file = word_alignment.get("file")
        if isinstance(word_file, str):
            word_name = root + _safe_path(word_file).as_posix()
            if word_name in files:
                word_stats = _word_alignment_info(zf.read(word_name), manifest)

        disagreement_count = 0
        disagreement_review_error = False
        disagreement_name = root + "review/transcript_disagreement_review.csv"
        if disagreement_name not in files:
            disagreement_review_error = True
        else:
            try:
                disagreement_count = len(list(csv.DictReader(io.StringIO(zf.read(disagreement_name).decode("utf-8-sig")))))
            except (UnicodeDecodeError, csv.Error):
                disagreement_review_error = True

        latin_token_count = 0
        transcript_error = False
        transcript_empty = False
        transcript_file = transcript.get("file")
        if not isinstance(transcript_file, str):
            transcript_error = True
        else:
            transcript_name = root + _safe_path(transcript_file).as_posix()
            if transcript_name not in files:
                transcript_error = True
            else:
                try:
                    transcript_text = zf.read(transcript_name).decode("utf-8-sig")
                    transcript_empty = not bool(transcript_text.strip())
                    latin_token_count = len(_LATIN_TOKEN.findall(transcript_text))
                except UnicodeDecodeError:
                    transcript_error = True

        segment_items = manifest.get("segments")
        segments = segment_items if isinstance(segment_items, list) else []
        segment_metadata_error = not isinstance(segment_items, list) or not segments
        segment_seconds = 0.0
        phrase_reviewed = 0
        segment_word_verified = 0
        seen_segment_ids: set[str] = set()
        for item in segments:
            if not isinstance(item, dict):
                segment_metadata_error = True
                continue
            segment_id = item.get("segment_id")
            if not isinstance(segment_id, str) or not segment_id.strip() or segment_id.strip() in seen_segment_ids:
                segment_metadata_error = True
            else:
                seen_segment_ids.add(segment_id.strip())
            try:
                duration = float(item.get("duration_seconds"))
                start_value = float(item.get("start_seconds"))
                end_value = float(item.get("end_seconds"))
                if (
                    not (math.isfinite(duration) and math.isfinite(start_value) and math.isfinite(end_value))
                    or duration <= 0
                    or start_value < 0
                    or end_value <= start_value
                    or abs((end_value - start_value) - duration) > 0.10
                ):
                    segment_metadata_error = True
                else:
                    segment_seconds += duration
            except (TypeError, ValueError, OverflowError):
                segment_metadata_error = True
            phrase_reviewed += int(item.get("phrase_level_text_reviewed") is True)
            segment_word_verified += int(item.get("word_level_alignment_verified") is True)
        segment_seconds = round(segment_seconds, 3)

        wav_errors: list[str] = []
        wav_checked = 0
        actual_audio_seconds = 0.0
        for item in segments:
            if not isinstance(item, dict) or not isinstance(item.get("audio_file"), str):
                wav_errors.append("malformed_segment_audio_path")
                continue
            wav_name = root + _safe_path(item["audio_file"]).as_posix()
            if wav_name not in files:
                wav_errors.append("missing_segment_audio")
                continue
            try:
                info = _wav_info(zf.read(wav_name))
                wav_checked += 1
                actual_audio_seconds += info["duration_seconds"]
                if (info["sample_rate_hz"], info["channels"], info["sample_width_bytes"]) != (24_000, 1, 2):
                    wav_errors.append("segment_audio_format_mismatch")
                try:
                    declared_duration = float(item.get("duration_seconds"))
                    if not math.isfinite(declared_duration) or abs(info["duration_seconds"] - declared_duration) > 0.05:
                        wav_errors.append("segment_duration_mismatch")
                except (TypeError, ValueError, OverflowError):
                    wav_errors.append("segment_duration_metadata_invalid")
            except Asset007ArchiveError:
                wav_errors.append("corrupt_segment_audio")

        quality = {}
        quality_name = root + "reports/audio_quality_R5.json"
        if quality_name in files:
            quality = _json(zf.read(quality_name), "audio quality report")
        source_master = quality.get("audio/master/ASSET_007_source_master_24k_mono_pcm16.wav", {}) if isinstance(quality, dict) else {}

        blockers: list[str] = []
        if checksum_report["status"] != "PASS":
            blockers.append("archive_sha256_manifest_failed")
        if inventory_report["status"] != "PASS":
            blockers.append("dataset_manifest_inventory_mismatch")
        if wav_errors:
            blockers.append("segment_wav_validation_failed")
        if phrase_reviewed < len(segments):
            blockers.append("phrase_level_transcript_review_incomplete")
        if (consent.get("status") != "INDEPENDENTLY_VERIFIED"
                or consent.get("speaker_identity_independently_verified") is not True
                or consent.get("signed_consent_document_present") is not True):
            blockers.append("speaker_identity_or_signed_rights_evidence_missing")
        if speaker.get("permission_status") != "INDEPENDENTLY_VERIFIED" or speaker.get("permission_verified_independently") is not True:
            blockers.append("speaker_permission_not_independently_verified")
        if (consent.get("training_use_authorized") is not True
                or consent.get("inference_use_authorized") is not True):
            blockers.append("training_and_inference_rights_not_explicitly_verified")
        if (
            word_stats["rows"] == 0
            or word_stats["verified"] < word_stats["rows"]
            or word_stats["empty_word_labels"] > 0
            or word_stats["segments_without_word_rows"] > 0
            or segment_word_verified < len(segments)
            or not str(transcript.get("word_level_timestamps", "")).startswith("CREATED_AND_VERIFIED")
        ):
            blockers.append("true_word_level_alignment_missing")
        if any(word_stats[k] for k in ("time_errors", "segment_errors", "index_errors", "empty_word_labels", "segments_without_word_rows")):
            blockers.append("word_timestamp_structure_invalid")
        if disagreement_review_error:
            blockers.append("transcript_disagreement_review_missing_or_unreadable")
        if disagreement_count:
            blockers.append("transcript_disagreement_review_pending")
        if transcript_error or transcript_empty:
            blockers.append("verified_transcript_file_missing_or_unreadable")
        if latin_token_count:
            blockers.append("latin_script_tokens_conflict_with_hindi_only_training_contract")
        if segment_metadata_error:
            blockers.append("segment_manifest_metadata_missing_or_invalid")
        if source_recording_count < _MIN_SPLIT_SESSIONS:
            blockers.append("too_few_recording_sessions_for_session_disjoint_splits")
        if not split_valid:
            blockers.append("session_disjoint_split_evidence_missing_or_invalid")
        dataset_split = manifest.get("dataset_split")
        assigned_splits = (
            isinstance(dataset_split, dict)
            and all(dataset_split.get(key) == "ASSIGNED" for key in ("training", "validation", "test"))
        )
        if not assigned_splits:
            blockers.append("train_validation_test_splits_not_explicitly_assigned")
        if readiness.get("status") != "READY":
            blockers.append("manifest_training_readiness_not_explicitly_ready")

        return {
            "schema_version": 1,
            "dataset_id": "ASSET_007",
            "dataset_revision": "R5",
            "archive_crc": "PASS",
            "archive_member_count": len(files),
            "archive_size_bytes": path.stat().st_size,
            "checksum_manifest": checksum_report,
            "dataset_manifest_inventory": inventory_report,
            "speaker": {
                "permission_status": (
                    consent.get("status")
                    if consent.get("status") in {
                        "INDEPENDENTLY_VERIFIED",
                        "USER_ATTESTED_PERMISSION_RECORDED",
                    }
                    else "UNRECOGNIZED"
                ),
                "speaker_identity_independently_verified": consent.get("speaker_identity_independently_verified") is True,
                "signed_consent_document_present": consent.get("signed_consent_document_present") is True,
            },
            "transcript": {
                "phrase_reviewed_segments": phrase_reviewed,
                "segment_count": len(segments),
                "word_timestamp_rows": word_stats["rows"],
                "verified_word_boundaries": word_stats["verified"],
                "segments_with_verified_word_alignment": segment_word_verified,
                "estimated_time_range_errors": word_stats["time_errors"],
                "outside_segment_time_range_count": word_stats["segment_errors"],
                "word_index_sequence_errors": word_stats["index_errors"],
                "empty_word_labels": word_stats["empty_word_labels"],
                "segments_without_word_rows": word_stats["segments_without_word_rows"],
                "transcript_disagreement_rows": disagreement_count,
                "transcript_file_error": transcript_error,
                "transcript_file_empty": transcript_empty,
                "disagreement_review_error": disagreement_review_error,
                "latin_script_token_count": latin_token_count,
            },
            "recording": {
                "source_recording_count": source_recording_count,
                "session_split_evidence": "PASS" if split_valid else "MISSING_OR_INVALID",
                "session_split_counts": split_counts,
                "speech_segment_seconds_declared": segment_seconds,
                "speech_segment_seconds_measured_from_wavs": round(actual_audio_seconds, 3),
            },
            "audio": {
                "segments_validated": wav_checked,
                "segment_wav_errors": sorted(set(wav_errors)),
                "training_resample_required_hz": 22_050,
                "source_master_full_scale_samples": (
                    source_master.get("full_scale_samples")
                    if isinstance(source_master, dict)
                    and isinstance(source_master.get("full_scale_samples"), int)
                    and not isinstance(source_master.get("full_scale_samples"), bool)
                    and source_master.get("full_scale_samples") >= 0
                    else None
                ),
            },
            "training_readiness": {
                "ready": not blockers,
                "status": "READY" if not blockers else "BLOCKED",
                "blockers": sorted(set(blockers)),
            },
            "training_authorized": False,
            "training_authorization_note": "Archive preflight is not owner authorization to import data, train, adapt or publish a speaker model.",
            "rights_human_review_required": True,
            "private_content_emitted": False,
        }


def validate_asset007_r5_archive(archive_path: str) -> dict[str, Any]:
    """Return a sanitized report; convert malformed ZIP/manifest failures to a closed error."""
    try:
        return _validate_asset007_r5_archive_impl(archive_path)
    except Asset007ArchiveError:
        raise
    except (OSError, zipfile.BadZipFile, EOFError, RuntimeError, ValueError, TypeError, KeyError, IndexError, OverflowError):
        raise Asset007ArchiveError(
            "R5 archive metadata या payload malformed है; कोई private content जारी नहीं किया गया।"
        ) from None
