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
) -> None:
    files: dict[str, bytes] = {
        "audio/processed/segments/seg1.wav": wav_bytes(),
        "transcripts/transcript.txt": "नमस्ते दुनिया।\n".encode("utf-8"),
        "transcripts/words.csv": (
            "segment_id,word_index_in_segment,word,start_seconds_est,end_seconds_est,verified_word_boundary\n"
            "segment-1,1,नमस्ते,0,0.5," + ("true" if word_boundary_valid else "false") + "\n"
        ).encode("utf-8"),
        "review/transcript_disagreement_review.csv": b"segment_id,status\n",
        "reports/audio_quality_R5.json": json.dumps({
            "audio/master/ASSET_007_source_master_24k_mono_pcm16.wav": {"full_scale_samples": 0}
        }).encode(),
        "consent/consent_status_user_attested.json": json.dumps({
            "status": "INDEPENDENTLY_VERIFIED",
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
        "dataset_split": {"training": "ASSIGNED", "validation": "ASSIGNED", "test": "ASSIGNED"},
        "session_splits": {
            "train": ["session-001"],
            "validation": ["session-001" if split_overlap else "session-002"],
            "test": ["session-003"],
        },
        "training_readiness": {"status": "READY"},
        "segments": [{
            "segment_id": "segment-1", "start_seconds": 0.0, "end_seconds": 1.0,
            "audio_file": "audio/processed/segments/seg1.wav", "duration_seconds": 1.0,
            "phrase_level_text_reviewed": True, "word_level_alignment_verified": word_boundary_valid,
        }],
    }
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
