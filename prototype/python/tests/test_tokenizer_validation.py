from __future__ import annotations

import contextlib
import io
import unittest

from chitra_tts.tokenizer_validation import (
    TokenizerPreflightError,
    validate_tokenizer_splits,
)


class FakeCoquiTokenizer:
    """Small test double for Coqui 0.22.0's OOV-tracking TTSTokenizer API."""

    def __init__(self, allowed: str, *, fail_with_text: bool = False) -> None:
        self.allowed = set(allowed)
        self.not_found_characters: list[str] = []
        self.fail_with_text = fail_with_text

    def text_to_ids(self, text: str) -> list[int]:
        token_ids: list[int] = []
        for character in text:
            if character in self.allowed:
                token_ids.append(ord(character))
            else:
                if character not in self.not_found_characters:
                    self.not_found_characters.append(character)
                    # Coqui 0.22.0 prints the full text for an OOV character.
                    print(text)
                    print(f" [!] Character {character!r} not found. Discarding it.")
        if self.fail_with_text:
            raise RuntimeError("tokenizer failure while reading " + text)
        return token_ids


class TokenizerValidationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.allowed = "नमस्तेअच्छाधन्यवादकृपयािहदी,। "
        self.valid_splits = {
            "train": ["नमस्ते।"],
            "validation": ["अच्छा।"],
            "test": ["धन्यवाद।"],
        }
        self.smoke = ["कृपया"]

    def test_all_splits_and_smoke_sentences_pass(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed)
        public_output = io.StringIO()
        with contextlib.redirect_stdout(public_output):
            result = validate_tokenizer_splits(
                tokenizer, self.valid_splits, smoke_sentences=self.smoke
            )
        self.assertEqual(
            result,
            {
                "train": 1,
                "validation": 1,
                "test": 1,
                "smoke_sentences": 1,
                "oov_characters": 0,
            },
        )
        self.assertEqual(public_output.getvalue(), "")
        self.assertEqual(tokenizer.not_found_characters, [])

    def test_train_oov_fails_with_line_and_codepoint_only(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed)
        text = "नमस्तेx।"
        public_output = io.StringIO()
        with contextlib.redirect_stdout(public_output):
            with self.assertRaises(TokenizerPreflightError) as caught:
                validate_tokenizer_splits(
                    tokenizer,
                    {"train": [text], "validation": ["अच्छा।"], "test": ["धन्यवाद।"]},
                    smoke_sentences=self.smoke,
                )
        message = str(caught.exception)
        self.assertIn("split=train line=1", message)
        self.assertIn("U+0078", message)
        self.assertNotIn(text, message)
        self.assertEqual(public_output.getvalue(), "")
        self.assertEqual(tokenizer.not_found_characters, [])

    def test_held_out_oov_is_checked(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed)
        with self.assertRaisesRegex(TokenizerPreflightError, "split=test line=1"):
            validate_tokenizer_splits(
                tokenizer,
                {"train": ["नमस्ते।"], "validation": ["अच्छा।"], "test": ["धन्यवादx।"]},
                smoke_sentences=self.smoke,
            )

    def test_fixed_smoke_sentence_oov_is_checked(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed)
        with self.assertRaisesRegex(TokenizerPreflightError, "smoke line=1"):
            validate_tokenizer_splits(
                tokenizer,
                self.valid_splits,
                smoke_sentences=["नमस्ते😀"],
            )

    def test_tokenizer_output_is_suppressed_if_third_party_raises(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed, fail_with_text=True)
        text = "नमस्ते गोपनीय पाठ"
        public_output = io.StringIO()
        with contextlib.redirect_stdout(public_output):
            with self.assertRaises(TokenizerPreflightError) as caught:
                validate_tokenizer_splits(
                    tokenizer,
                    {"train": [text], "validation": ["अच्छा।"], "test": ["धन्यवाद।"]},
                    smoke_sentences=self.smoke,
                )
        self.assertIn("RuntimeError", str(caught.exception))
        self.assertNotIn(text, str(caught.exception))
        self.assertEqual(public_output.getvalue(), "")
        self.assertEqual(tokenizer.not_found_characters, [])

    def test_empty_token_sequence_fails_closed(self) -> None:
        class EmptyResultTokenizer:
            not_found_characters: list[str] = []

            def text_to_ids(self, text: str) -> list[int]:
                return []

        tokenizer = EmptyResultTokenizer()
        with self.assertRaisesRegex(TokenizerPreflightError, "no token IDs"):
            validate_tokenizer_splits(
                tokenizer,
                {"train": ["नमस्ते"], "validation": ["नमस्ते"], "test": ["नमस्ते"]},
                smoke_sentences=self.smoke,
            )

    def test_missing_required_split_fails_closed(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed)
        with self.assertRaisesRegex(TokenizerPreflightError, "validation"):
            validate_tokenizer_splits(
                tokenizer,
                {"train": ["नमस्ते"], "test": ["धन्यवाद"]},
                smoke_sentences=self.smoke,
            )

    def test_empty_split_fails_closed(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed)
        with self.assertRaisesRegex(TokenizerPreflightError, "empty: validation"):
            validate_tokenizer_splits(
                tokenizer,
                {"train": ["नमस्ते"], "validation": [], "test": ["धन्यवाद"]},
                smoke_sentences=self.smoke,
            )

    def test_empty_smoke_list_fails_closed(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed)
        with self.assertRaisesRegex(TokenizerPreflightError, "No fixed"):
            validate_tokenizer_splits(tokenizer, self.valid_splits, smoke_sentences=[])

    def test_missing_coqui_oov_interface_fails_closed(self) -> None:
        class MissingOOVTracking:
            def text_to_ids(self, text: str) -> list[int]:
                return [1]

        with self.assertRaisesRegex(TokenizerPreflightError, "not_found_characters"):
            validate_tokenizer_splits(
                MissingOOVTracking(),
                self.valid_splits,
                smoke_sentences=self.smoke,
            )


if __name__ == "__main__":
    unittest.main()
