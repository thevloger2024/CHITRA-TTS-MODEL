from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from chitra_tts.private_dataset import (
    PrivateDatasetError,
    load_segments_manifest,
    load_transcript_annotations,
    load_verified_transcripts,
)


class PrivateDatasetManifestTests(unittest.TestCase):
    def test_loads_valid_segments_and_sorts_by_number(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "a.wav").write_bytes(b"placeholder")
            (root / "b.wav").write_bytes(b"placeholder")
            manifest = root / "segments.json"
            manifest.write_text(json.dumps([
                {"segment": 2, "file": "b.wav", "start_seconds": 2.0, "end_seconds": 4.0},
                {"segment": 1, "file": "a.wav", "start_seconds": 0.0, "end_seconds": 1.5},
            ]), encoding="utf-8")
            _, entries = load_segments_manifest(manifest)
            self.assertEqual([entry["segment"] for entry in entries], [1, 2])

    def test_rejects_path_traversal(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            outside = root.parent / "outside.wav"
            outside.write_bytes(b"not audio")
            manifest = root / "segments.json"
            manifest.write_text(json.dumps([
                {"segment": 1, "file": "../outside.wav", "start_seconds": 0, "end_seconds": 2},
            ]), encoding="utf-8")
            with self.assertRaises(PrivateDatasetError):
                load_segments_manifest(manifest)
            outside.unlink(missing_ok=True)

    def test_rejects_boolean_fractional_and_string_segment_ids(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "a.wav").write_bytes(b"placeholder")
            manifest = root / "segments.json"
            for invalid_id in (True, 1.5, "1"):
                with self.subTest(segment=invalid_id):
                    manifest.write_text(json.dumps([
                        {
                            "segment": invalid_id,
                            "file": "a.wav",
                            "start_seconds": 0,
                            "end_seconds": 1.5,
                        }
                    ]), encoding="utf-8")
                    with self.assertRaises(PrivateDatasetError):
                        load_segments_manifest(manifest)

    def test_rejects_boolean_non_numeric_and_non_finite_segment_times(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "a.wav").write_bytes(b"placeholder")
            manifest = root / "segments.json"
            invalid_fields = (
                ("start_seconds", True),
                ("start_seconds", float("nan")),
                ("end_seconds", float("inf")),
                ("start_seconds", "0"),
                ("duration_seconds", False),
            )
            for field, invalid_value in invalid_fields:
                with self.subTest(field=field, value=invalid_value):
                    entry = {
                        "segment": 1,
                        "file": "a.wav",
                        "start_seconds": 0.0,
                        "end_seconds": 1.5,
                    }
                    entry[field] = invalid_value
                    manifest.write_text(json.dumps([entry]), encoding="utf-8")
                    with self.assertRaises(PrivateDatasetError):
                        load_segments_manifest(manifest)

    def test_rejects_coercible_transcript_segment_ids(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "transcripts.json"
            for invalid_id in (True, 1.5, "1"):
                with self.subTest(segment=invalid_id):
                    path.write_text(json.dumps([
                        {"segment": invalid_id, "text": "नमस्ते", "verified": True}
                    ], ensure_ascii=False), encoding="utf-8")
                    with self.assertRaises(PrivateDatasetError):
                        load_transcript_annotations(path, {1})

    def test_rejects_duplicate_segment_numbers(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name in ("a.wav", "b.wav"):
                (root / name).write_bytes(b"placeholder")
            manifest = root / "segments.json"
            manifest.write_text(json.dumps([
                {"segment": 1, "file": "a.wav", "start_seconds": 0, "end_seconds": 1.5},
                {"segment": 1, "file": "b.wav", "start_seconds": 2, "end_seconds": 3.5},
            ]), encoding="utf-8")
            with self.assertRaises(PrivateDatasetError):
                load_segments_manifest(manifest)

    def test_transcripts_only_accept_human_verified_entries(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "transcripts.json"
            path.write_text(json.dumps([
                {"segment": 1, "text": "नमस्ते", "verified": True},
                {"segment": 2, "text": "draft text", "verified": False},
            ], ensure_ascii=False), encoding="utf-8")
            result = load_verified_transcripts(path, {1, 2})
            self.assertEqual(result, {1: "नमस्ते"})

    def test_unverified_transcript_draft_is_preserved_but_not_promoted(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "transcripts.json"
            path.write_text(json.dumps([
                {
                    "segment": 1,
                    "text": "यह provisional draft है",
                    "verified": False,
                    "transcript_source": "owner_supplied",
                }
            ], ensure_ascii=False), encoding="utf-8")
            annotations = load_transcript_annotations(path, {1})
            verified = load_verified_transcripts(path, {1})
            self.assertEqual(annotations[1]["text"], "यह provisional draft है")
            self.assertFalse(annotations[1]["verified"])
            self.assertEqual(verified, {})

    def test_rejects_unknown_transcript_segment(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "transcripts.json"
            path.write_text(json.dumps([{"segment": 9, "text": "text", "verified": True}]), encoding="utf-8")
            with self.assertRaises(PrivateDatasetError):
                load_verified_transcripts(path, {1, 2})


if __name__ == "__main__":
    unittest.main()
