from __future__ import annotations

import hashlib
import io
import json
import tempfile
import unittest
import wave
import zipfile
from pathlib import Path

from chitra_tts.asset007_archive import Asset007ArchiveError, validate_asset007_r5_archive

ROOT = "ASSET_007_VOICE_DATASET_STAGING_R5/"


def wav_bytes() -> bytes:
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as writer:
        writer.setnchannels(1)
        writer.setsampwidth(2)
        writer.setframerate(24_000)
        writer.writeframes((512).to_bytes(2, "little", signed=True) * 24_000)
    return buffer.getvalue()


def build_archive(
    path: Path, *, inventory_mismatch: bool = False, checksum_mismatch: bool = False,
    split_overlap: bool = False, rights_ok: bool = True, word_boundary_valid: bool = True,
    readiness_status: str = "READY", splits_assigned: bool = True,
    empty_word_label: bool = False, bad_segment_duration: bool = False,
    missing_review_file: bool = False, private_unlisted_path: str | None = None,
    consent_status: str | None = None,
) -> None:
    files: dict[str, bytes] = {
        "audio/processed/segments/seg1.wav": wav_bytes(),
        "transcripts/transcript.txt": "नमस्ते दुनिया।\n".encode("utf-8"),
        "transcripts/words.csv": (
            "segment_id,word_index_in_segment,word,start_seconds_est,end_seconds_est,verified_word_boundary\n"
            "segment-1,1," + ("" if empty_word_label else "नमस्ते") + ",0,0.5," + ("true" if word_boundary_valid else "false") + "\n"
        ).encode("utf-8"),
        "review/transcript_disagreement_review.csv": b"segment_id,status\n",
        "reports/audio_quality_R5.json": json.dumps({
            "audio/master/ASSET_007_source_master_24k_mono_pcm16.wav": {"full_scale_samples": 0}
        }).encode(),
        "consent/consent_status_user_attested.json": json.dumps({
            "status": consent_status or (
                "INDEPENDENTLY_VERIFIED" if rights_ok else "USER_ATTESTED_PERMISSION_RECORDED"
            ),
            "speaker_identity_independently_verified": rights_ok,
            "signed_consent_document_present": rights_ok,
            "training_use_authorized": rights_ok,
            "inference_use_authorized": rights_ok,
        }).encode(),
    }
    declared = [{
        "path": name, "size_bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()
    } for name, raw in files.items()]
    if inventory_mismatch:
        declared.append({"path": "audio/missing.wav", "size_bytes": 20, "sha256": "a" * 64})

    manifest = {
        "dataset_id": "ASSET_007",
        "dataset_revision": "R5",
        "inventory_scope": "All package files other than this self-referential manifest and SHA256SUMS.txt.",
        "files": declared,
        "speaker": {
            "permission_status": "INDEPENDENTLY_VERIFIED" if rights_ok else "USER_ATTESTED_PERMISSION_RECORDED",
            "permission_verified_independently": rights_ok,
        },
        "recording": {"dataset_recording_count": 3},
        "transcript": {
            "file": "transcripts/transcript.txt",
            "word_level_timestamps": "CREATED_AND_VERIFIED",
            "word_alignment": {"file": "transcripts/words.csv"},
        },
        "dataset_split": {
            "training": "ASSIGNED" if splits_assigned else "EXCLUDED",
            "validation": "ASSIGNED" if splits_assigned else "EXCLUDED",
            "test": "ASSIGNED" if splits_assigned else "EXCLUDED",
        },
        "session_splits": {
            "train": ["session-001"],
            "validation": ["session-001" if split_overlap else "session-002"],
            "test": ["session-003"],
        },
        "training_readiness": {"status": readiness_status},
        "segments": [{
            "segment_id": "segment-1", "start_seconds": 0.0, "end_seconds": 1.0,
            "audio_file": "audio/processed/segments/seg1.wav",
            "duration_seconds": "bad-duration" if bad_segment_duration else 1.0,
            "phrase_level_text_reviewed": True, "word_level_alignment_verified": word_boundary_valid,
        }],
    }
    if missing_review_file:
        files.pop("review/transcript_disagreement_review.csv")
    if private_unlisted_path:
        files[private_unlisted_path] = b"private-marker-content"
    files["metadata/dataset_manifest_R5.json"] = json.dumps(manifest, ensure_ascii=False).encode()
    checksum_lines = []
    for name, raw in sorted(files.items()):
        digest = hashlib.sha256(raw).hexdigest()
        if checksum_mismatch and name.startswith("audio/"):
            digest = "f" * 64
        checksum_lines.append(f"{digest} *{name}\n")
    files["SHA256SUMS_R5.txt"] = "".join(checksum_lines).encode()
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, raw in files.items():
            archive.writestr(ROOT + name, raw)


class Asset007ArchiveTests(unittest.TestCase):
    def test_complete_synthetic_archive_passes_all_preflight_gates(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "r5.zip"
            build_archive(archive)
            result = validate_asset007_r5_archive(str(archive))
            self.assertTrue(result["training_readiness"]["ready"])
            self.assertEqual(result["checksum_manifest"]["entries_checked"], 7)
            self.assertEqual(result["transcript"]["word_timestamp_rows"], 1)
            self.assertFalse(result["private_content_emitted"])

    def test_inventory_mismatch_blocks_even_when_zip_checksums_pass(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "r5.zip"
            build_archive(archive, inventory_mismatch=True)
            result = validate_asset007_r5_archive(str(archive))
            self.assertEqual(result["checksum_manifest"]["status"], "PASS")
            self.assertEqual(result["dataset_manifest_inventory"]["status"], "FAIL")
            self.assertIn("dataset_manifest_inventory_mismatch", result["training_readiness"]["blockers"])
            self.assertFalse(result["training_readiness"]["ready"])

    def test_sha256_checksum_mismatch_blocks_training(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "r5.zip"
            build_archive(archive, checksum_mismatch=True)
            result = validate_asset007_r5_archive(str(archive))
            self.assertEqual(result["checksum_manifest"]["status"], "FAIL")
            self.assertIn("archive_sha256_manifest_failed", result["training_readiness"]["blockers"])

    def test_corrupt_zip_or_invalid_member_path_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "unsafe.zip"
            with zipfile.ZipFile(archive, "w") as writer:
                writer.writestr(ROOT + "../outside.txt", b"bad")
            with self.assertRaises(Asset007ArchiveError):
                validate_asset007_r5_archive(str(archive))

    def test_overlapping_recording_sessions_across_splits_are_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "r5.zip"
            build_archive(archive, split_overlap=True)
            result = validate_asset007_r5_archive(str(archive))
            self.assertIn("session_disjoint_split_evidence_missing_or_invalid", result["training_readiness"]["blockers"])

    def test_unrecognized_consent_status_never_passes_rights_gate(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "r5.zip"
            build_archive(archive, consent_status="UNRECOGNIZED")
            result = validate_asset007_r5_archive(str(archive))
            self.assertIn("speaker_identity_or_signed_rights_evidence_missing", result["training_readiness"]["blockers"])
            self.assertEqual(result["speaker"]["permission_status"], "UNRECOGNIZED")
            self.assertFalse(result["training_readiness"]["ready"])

    def test_segment_without_word_rows_blocks_alignment(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "r5.zip"
            build_archive(archive)
            with zipfile.ZipFile(archive, "r") as source:
                entries = {name: source.read(name) for name in source.namelist()}
            words_name = ROOT + "transcripts/words.csv"
            entries[words_name] = (
                "segment_id,word_index_in_segment,word,start_seconds_est,end_seconds_est,verified_word_boundary\n"
                "unknown-segment,1,शब्द,0,0.5,true\n"
            ).encode()
            checksum_name = ROOT + "SHA256SUMS_R5.txt"
            lines = []
            for name, raw in sorted(entries.items()):
                if name == checksum_name:
                    continue
                lines.append(f"{hashlib.sha256(raw).hexdigest()} *{name[len(ROOT):]}\\n")
            entries[checksum_name] = "".join(lines).encode()
            with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as writer:
                for name, raw in entries.items():
                    writer.writestr(name, raw)
            result = validate_asset007_r5_archive(str(archive))
            self.assertGreater(result["transcript"]["segments_without_word_rows"], 0)
            self.assertIn("word_timestamp_structure_invalid", result["training_readiness"]["blockers"])

    def test_user_attested_rights_do_not_pass_independent_rights_gate(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "r5.zip"
            build_archive(archive, rights_ok=False)
            result = validate_asset007_r5_archive(str(archive))
            blockers = result["training_readiness"]["blockers"]
            self.assertIn("speaker_permission_not_independently_verified", blockers)
            self.assertIn("training_and_inference_rights_not_explicitly_verified", blockers)

    def test_estimated_word_boundaries_are_not_treated_as_verified(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "r5.zip"
            build_archive(archive, word_boundary_valid=False)
            result = validate_asset007_r5_archive(str(archive))
            self.assertIn("true_word_level_alignment_missing", result["training_readiness"]["blockers"])

    def test_manifest_readiness_must_be_explicitly_ready(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "r5.zip"
            build_archive(archive, readiness_status="BLOCKED")
            result = validate_asset007_r5_archive(str(archive))
            self.assertIn("manifest_training_readiness_not_explicitly_ready", result["training_readiness"]["blockers"])
            self.assertFalse(result["training_readiness"]["ready"])

    def test_all_three_dataset_splits_must_be_assigned(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "r5.zip"
            build_archive(archive, splits_assigned=False)
            result = validate_asset007_r5_archive(str(archive))
            self.assertIn("train_validation_test_splits_not_explicitly_assigned", result["training_readiness"]["blockers"])

    def test_empty_word_label_blocks_even_when_boundary_flag_is_true(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "r5.zip"
            build_archive(archive, empty_word_label=True, word_boundary_valid=True)
            result = validate_asset007_r5_archive(str(archive))
            self.assertGreater(result["transcript"]["empty_word_labels"], 0)
            self.assertIn("word_timestamp_structure_invalid", result["training_readiness"]["blockers"])

    def test_missing_transcript_disagreement_review_file_blocks(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "r5.zip"
            build_archive(archive, missing_review_file=True)
            result = validate_asset007_r5_archive(str(archive))
            self.assertIn("transcript_disagreement_review_missing_or_unreadable", result["training_readiness"]["blockers"])

    def test_malformed_segment_duration_is_a_sanitized_blocker(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "r5.zip"
            build_archive(archive, bad_segment_duration=True)
            result = validate_asset007_r5_archive(str(archive))
            self.assertIn("segment_manifest_metadata_missing_or_invalid", result["training_readiness"]["blockers"])
            self.assertIn("segment_duration_metadata_invalid", result["audio"]["segment_wav_errors"])

    def test_case_insensitive_duplicate_zip_paths_are_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "case-duplicate.zip"
            with zipfile.ZipFile(archive, "w") as writer:
                writer.writestr(ROOT + "metadata/Readme.txt", b"a")
                writer.writestr(ROOT + "metadata/README.TXT", b"b")
            with self.assertRaises(Asset007ArchiveError):
                validate_asset007_r5_archive(str(archive))

    def test_symlink_directory_entry_is_rejected(self):
        import stat
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "symlink-dir.zip"
            info = zipfile.ZipInfo(ROOT + "linked/")
            info.create_system = 3
            info.external_attr = (stat.S_IFLNK | 0o777) << 16
            with zipfile.ZipFile(archive, "w") as writer:
                writer.writestr(info, b"target")
            with self.assertRaises(Asset007ArchiveError):
                validate_asset007_r5_archive(str(archive))

    def test_traversal_directory_entry_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "unsafe-dir.zip"
            with zipfile.ZipFile(archive, "w") as writer:
                writer.writestr(ROOT + "../outside/", b"")
            with self.assertRaises(Asset007ArchiveError):
                validate_asset007_r5_archive(str(archive))

    def test_preflight_never_authorizes_training(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "r5.zip"
            build_archive(archive)
            result = validate_asset007_r5_archive(str(archive))
            self.assertTrue(result["training_readiness"]["ready"])
            self.assertFalse(result["training_authorized"])
            self.assertTrue(result["rights_human_review_required"])

    def test_report_never_returns_private_paths_or_unrecognized_consent_labels(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "r5.zip"
            secret_path = "transcripts/PRIVATE_IDENTIFIER_SENTINEL.txt"
            secret_status = "PRIVATE_CONSENT_LABEL_SENTINEL"
            build_archive(
                archive,
                private_unlisted_path=secret_path,
                consent_status=secret_status,
            )
            result = validate_asset007_r5_archive(str(archive))
            rendered = json.dumps(result, ensure_ascii=False)
            self.assertNotIn(secret_path, rendered)
            self.assertNotIn(secret_status, rendered)
            self.assertNotIn("archive_name", result)
            self.assertNotIn("declared_but_missing_files", result["dataset_manifest_inventory"])
            self.assertNotIn("unlisted_archive_files", result["dataset_manifest_inventory"])
            self.assertNotIn("hash_mismatch_files", result["checksum_manifest"])
            self.assertEqual(result["speaker"]["permission_status"], "UNRECOGNIZED")

    def test_missing_transcript_file_blocks_and_never_echoes_archive_text(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "r5.zip"
            build_archive(archive)
            # Rebuild the manifest with a non-existent transcript path while keeping the ZIP valid.
            with zipfile.ZipFile(archive, "r") as source:
                entries = {name: source.read(name) for name in source.namelist()}
            manifest_name = ROOT + "metadata/dataset_manifest_R5.json"
            manifest = json.loads(entries[manifest_name])
            manifest["transcript"]["file"] = "transcripts/PRIVATE_MISSING_SENTINEL.txt"
            entries[manifest_name] = json.dumps(manifest, ensure_ascii=False).encode()
            # Update the self-referential checksum list entry set exactly as stored by the package format.
            checksum_name = ROOT + "SHA256SUMS_R5.txt"
            checksum_lines = []
            for name, raw in sorted(entries.items()):
                if name == checksum_name:
                    continue
                checksum_lines.append(f"{hashlib.sha256(raw).hexdigest()} *{name[len(ROOT):]}\\n")
            entries[checksum_name] = "".join(checksum_lines).encode()
            with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as writer:
                for name, raw in entries.items():
                    writer.writestr(name, raw)
            result = validate_asset007_r5_archive(str(archive))
            rendered = json.dumps(result, ensure_ascii=False)
            self.assertIn("verified_transcript_file_missing_or_unreadable", result["training_readiness"]["blockers"])
            self.assertNotIn("PRIVATE_MISSING_SENTINEL", rendered)
            self.assertFalse(result["training_readiness"]["ready"])

    def test_report_never_returns_private_transcript_content(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "r5.zip"
            build_archive(archive)
            result = validate_asset007_r5_archive(str(archive))
            rendered = json.dumps(result, ensure_ascii=False)
            self.assertNotIn("नमस्ते", rendered)
            self.assertNotIn("दुनिया", rendered)
            self.assertFalse(result["private_content_emitted"])


if __name__ == "__main__":
    unittest.main()
