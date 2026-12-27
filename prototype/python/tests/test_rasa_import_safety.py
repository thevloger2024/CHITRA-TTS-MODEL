from __future__ import annotations

import json
import unittest
from collections import Counter

from chitra_tts.rasa_import_safety import record_rejection


class RasaImporterRejectionPrivacyTests(unittest.TestCase):
    def test_rejection_summary_does_not_include_exception_message(self) -> None:
        secret = "PRIVATE_TRANSCRIPT_SENTINEL"
        rejected: Counter[str] = Counter()

        record_rejection(rejected, ValueError(f"unsupported transcript content: {secret}"))

        self.assertEqual(dict(rejected), {"invalid_sample": 1})
        self.assertNotIn(secret, json.dumps(rejected))

    def test_rejection_categories_are_stable_and_content_free(self) -> None:
        cases = (
            (TypeError("private shape details"), "invalid_sample_type"),
            (OSError("private local path"), "audio_io_error"),
            (RuntimeError("private provider details"), "sample_processing_error"),
        )
        rejected: Counter[str] = Counter()

        for error, expected in cases:
            with self.subTest(category=expected):
                record_rejection(rejected, error)
                self.assertEqual(rejected[expected], 1)
                self.assertNotIn(str(error), json.dumps(rejected))


class RasaStyleFilterContractTests(unittest.TestCase):
    def test_importer_excludes_emotional_styles_and_accepts_domain_neutral_styles(self) -> None:
        from pathlib import Path

        source = (
            Path(__file__).resolve().parents[1]
            / "scripts"
            / "import_rasa_hindi_female.py"
        ).read_text(encoding="utf-8")
        self.assertIn("_EMOTIONAL_STYLES", source)
        for emotion in ("happy", "anger", "surprise", "fear", "sad", "disgust"):
            self.assertIn(f'"{emotion}"', source)
        self.assertIn("Audio(decode=False)", source)


if __name__ == "__main__":
    unittest.main()
