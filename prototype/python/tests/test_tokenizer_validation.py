from __future__ import annotations

import contextlib
import io
import unittest

from chitra_tts.tokenizer_validation import (
    TokenizerPreflightError,
    validate_tokenizer_configuration,
    validate_tokenizer_splits,
)


class FakeCharacters:
    def __init__(
        self,
        allowed: str,
        *,
        include_blank: bool = True,
        duplicate: bool = False,
        unexpected: str = "",
    ) -> None:
        self.pad = "_"
        self.eos = "~"
        self.bos = "^"
        self.blank = "<BLNK>" if include_blank else None
        self.vocab = (
            (["<BLNK>"] if include_blank else [])
            + ["_", "~", "^"]
            + list(allowed)
            + list(unexpected)
        )
        if duplicate and allowed:
            self.vocab.append(allowed[0])
        self._indices = {symbol: index for index, symbol in enumerate(self.vocab)}

    def char_to_id(self, symbol: str) -> int:
        return self._indices[symbol]

    @property
    def blank_id(self) -> int:
        if self.blank is None:
            return len(self.vocab)
        return self.char_to_id(self.blank)


class FakeCoquiTokenizer:
    """Test double for Coqui 0.22.0 TTSTokenizer/Graphemes behavior."""

    def __init__(
        self,
        allowed: str,
        *,
        fail_with_text: bool = False,
        include_blank: bool = True,
        duplicate: bool = False,
        unexpected: str = "",
        invalid_ids: bool = False,
    ) -> None:
        self.characters = FakeCharacters(
            allowed,
            include_blank=include_blank,
            duplicate=duplicate,
            unexpected=unexpected,
        )
        self.not_found_characters: list[str] = []
        self.use_phonemes = False
        self.text_cleaner = None
        self.add_blank = True
        self.use_eos_bos = False
        self.fail_with_text = fail_with_text
        self.invalid_ids = invalid_ids

    def text_to_ids(self, text: str) -> list[int]:
        token_ids: list[int] = []
        for character in text:
            if character in self.characters._indices:
                token_ids.append(self.characters.char_to_id(character))
            else:
                if character not in self.not_found_characters:
                    self.not_found_characters.append(character)
                    # Coqui 0.22.0 prints the complete text before dropping an OOV character.
                    print(text)
                    print(f" [!] Character {character!r} not found. Discarding it.")
        if self.fail_with_text:
            print("sensitive text on stderr: " + text, file=__import__("sys").stderr)
            raise RuntimeError("tokenizer failure while reading " + text)
        if self.invalid_ids:
            return [len(self.characters.vocab)] * (2 * len(text) + 1)
        blank = self.characters.blank_id
        result = [blank] * (2 * len(token_ids) + 1)
        result[1::2] = token_ids
        return result


class TokenizerValidationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.allowed = "".join(dict.fromkeys("नमस्तेअच्छाधन्यवादकृपयािहदी,। "))
        self.specials = ("_", "~", "^", "<BLNK>")
        self.valid_splits = {
            "train": ["नमस्ते।"],
            "validation": ["अच्छा।"],
            "test": ["धन्यवाद।"],
        }
        self.smoke = ["कृपया"]

    def validate(self, tokenizer, splits=None, smoke=None):
        return validate_tokenizer_splits(
            tokenizer,
            self.valid_splits if splits is None else splits,
            smoke_sentences=self.smoke if smoke is None else smoke,
            expected_characters=self.allowed,
            required_special_tokens=self.specials,
        )

    def test_all_splits_and_smoke_sentences_pass(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed)
        public_out = io.StringIO()
        public_err = io.StringIO()
        with contextlib.redirect_stdout(public_out), contextlib.redirect_stderr(public_err):
            result = self.validate(tokenizer)
        self.assertEqual(result["train"], 1)
        self.assertEqual(result["validation"], 1)
        self.assertEqual(result["test"], 1)
        self.assertEqual(result["smoke_sentences"], 1)
        self.assertEqual(result["oov_characters"], 0)
        self.assertGreater(result["vocab_size"], 0)
        self.assertEqual(public_out.getvalue(), "")
        self.assertEqual(public_err.getvalue(), "")
        self.assertEqual(tokenizer.not_found_characters, [])

    def test_train_oov_fails_with_line_and_codepoint_only(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed)
        text = "नमस्तेx।"
        public_out = io.StringIO()
        public_err = io.StringIO()
        with contextlib.redirect_stdout(public_out), contextlib.redirect_stderr(public_err):
            with self.assertRaises(TokenizerPreflightError) as caught:
                self.validate(tokenizer, {"train": [text], "validation": ["अच्छा।"], "test": ["धन्यवाद।"]})
        message = str(caught.exception)
        self.assertIn("split=train line=1", message)
        self.assertIn("U+0078", message)
        self.assertNotIn(text, message)
        self.assertEqual(public_out.getvalue(), "")
        self.assertEqual(public_err.getvalue(), "")
        self.assertEqual(tokenizer.not_found_characters, [])

    def test_held_out_oov_is_checked(self) -> None:
        with self.assertRaisesRegex(TokenizerPreflightError, "split=test line=1"):
            self.validate(FakeCoquiTokenizer(self.allowed), {
                "train": ["नमस्ते।"], "validation": ["अच्छा।"], "test": ["धन्यवादx।"]
            })

    def test_fixed_smoke_sentence_oov_is_checked(self) -> None:
        with self.assertRaisesRegex(TokenizerPreflightError, "smoke line=1"):
            self.validate(FakeCoquiTokenizer(self.allowed), smoke=["नमस्ते😀"])

    def test_tokenizer_output_is_suppressed_if_third_party_raises(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed, fail_with_text=True)
        text = "नमस्ते गोपनीय पाठ"
        public_out = io.StringIO()
        public_err = io.StringIO()
        with contextlib.redirect_stdout(public_out), contextlib.redirect_stderr(public_err):
            with self.assertRaises(TokenizerPreflightError) as caught:
                self.validate(tokenizer)
        self.assertIn("RuntimeError", str(caught.exception))
        self.assertNotIn(text, str(caught.exception))
        self.assertEqual(public_out.getvalue(), "")
        self.assertEqual(public_err.getvalue(), "")
        self.assertEqual(tokenizer.not_found_characters, [])

    def test_empty_token_sequence_fails_closed(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed)
        tokenizer.text_to_ids = lambda text: []
        with self.assertRaisesRegex(TokenizerPreflightError, "no valid token IDs"):
            self.validate(tokenizer)

    def test_missing_required_split_fails_closed(self) -> None:
        with self.assertRaisesRegex(TokenizerPreflightError, "validation"):
            self.validate(FakeCoquiTokenizer(self.allowed), {"train": ["नमस्ते"], "test": ["धन्यवाद"]})

    def test_empty_split_fails_closed(self) -> None:
        with self.assertRaisesRegex(TokenizerPreflightError, "empty: validation"):
            self.validate(FakeCoquiTokenizer(self.allowed), {
                "train": ["नमस्ते"], "validation": [], "test": ["धन्यवाद"]
            })

    def test_empty_smoke_list_fails_closed(self) -> None:
        with self.assertRaisesRegex(TokenizerPreflightError, "No fixed"):
            self.validate(FakeCoquiTokenizer(self.allowed), smoke=[])

    def test_missing_coqui_oov_interface_fails_closed(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed)
        del tokenizer.not_found_characters
        with self.assertRaisesRegex(TokenizerPreflightError, "text_to_ids/not_found_characters"):
            self.validate(tokenizer)

    def test_missing_required_vocabulary_symbol_fails_closed(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed.replace("त", ""))
        with self.assertRaisesRegex(TokenizerPreflightError, "missing required"):
            self.validate(tokenizer)

    def test_unexpected_latin_vocabulary_symbol_fails_closed(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed, unexpected="A")
        with self.assertRaisesRegex(TokenizerPreflightError, "outside the approved Hindi alphabet"):
            self.validate(tokenizer)

    def test_duplicate_vocabulary_symbol_fails_closed(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed, duplicate=True)
        with self.assertRaisesRegex(TokenizerPreflightError, "duplicate"):
            self.validate(tokenizer)

    def test_missing_blank_token_fails_closed(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed, include_blank=False)
        with self.assertRaisesRegex(TokenizerPreflightError, "blank token is missing"):
            self.validate(tokenizer)

    def test_out_of_range_token_ids_fail_closed(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed, invalid_ids=True)
        with self.assertRaisesRegex(TokenizerPreflightError, "out-of-range token ID"):
            self.validate(tokenizer)

    def test_non_grapheme_or_cleaned_configuration_fails_closed(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed)
        tokenizer.use_phonemes = True
        with self.assertRaisesRegex(TokenizerPreflightError, "grapheme tokens"):
            self.validate(tokenizer)

        tokenizer = FakeCoquiTokenizer(self.allowed)
        tokenizer.text_cleaner = lambda value: value
        with self.assertRaisesRegex(TokenizerPreflightError, "text cleaner"):
            self.validate(tokenizer)

    def test_blank_id_must_be_inside_vocabulary(self) -> None:
        class OutOfRangeBlankCharacters(FakeCharacters):
            @property
            def blank_id(self) -> int:
                return len(self.vocab)

        tokenizer = FakeCoquiTokenizer(self.allowed)
        tokenizer.characters = OutOfRangeBlankCharacters(self.allowed)
        with self.assertRaisesRegex(TokenizerPreflightError, "blank token ID is outside"):
            self.validate(tokenizer)

    def test_token_count_mismatch_fails_closed_without_oov(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed)
        token_id = tokenizer.characters.char_to_id("न")
        tokenizer.text_to_ids = lambda text: [token_id] * len(text)
        with self.assertRaisesRegex(TokenizerPreflightError, "token count does not match"):
            self.validate(tokenizer)

    def test_blank_id_must_match_vocab_entry(self) -> None:
        tokenizer = FakeCoquiTokenizer(self.allowed)
        tokenizer.characters.blank = "MISSING"
        with self.assertRaisesRegex(TokenizerPreflightError, "blank token is missing"):
            validate_tokenizer_configuration(
                tokenizer,
                expected_characters=self.allowed,
                required_special_tokens=self.specials,
            )


if __name__ == "__main__":
    unittest.main()
