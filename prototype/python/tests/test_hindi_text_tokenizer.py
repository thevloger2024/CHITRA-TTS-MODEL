from __future__ import annotations

import unicodedata
import unittest

from chitra_tts.language.hindi_inventory import HINDI_TRAINING_CHARACTERS
from chitra_tts.language.normalization import TextNormalizer
from chitra_tts.language.text_tokenizer import (
    HindiTextTokenizer,
    HindiTokenizationError,
    HindiTokenizationResult,
)
from chitra_tts.language.token_ids import HindiCharacterVocabulary


PAD, BOS, EOS = "<PAD>", "<BOS>", "<EOS>"
# The inventory also lists precomposed nukta glyphs that NFC decomposes.
# Character-level model IDs follow the post-NFC codepoints, so use only stable entries.
NFC_STABLE_SYMBOLS = tuple(
    symbol for symbol in HINDI_TRAINING_CHARACTERS
    if unicodedata.normalize("NFC", symbol) == symbol
)


def make_tokenizer(*, add_bos=False, add_eos=False, ordinary_symbols=None):
    symbols = NFC_STABLE_SYMBOLS if ordinary_symbols is None else ordinary_symbols
    vocabulary = HindiCharacterVocabulary(
        ordered_symbols=(PAD, BOS, EOS, *tuple(symbols)),
        pad_token=PAD,
        bos_token=BOS,
        eos_token=EOS,
        add_bos=add_bos,
        add_eos=add_eos,
    )
    return HindiTextTokenizer(vocabulary)


class HindiTextTokenizerTests(unittest.TestCase):
    def test_normalizes_hindi_numeric_text_before_character_encoding(self):
        tokenizer = make_tokenizer()
        result = tokenizer.tokenize("मेरे पास 25 किताबें हैं।")
        self.assertIsInstance(result, HindiTokenizationResult)
        self.assertIn("पच्चीस", result.spoken_text)
        self.assertNotIn("25", result.spoken_text)
        self.assertEqual(tokenizer.decode(result.token_ids), result.spoken_text)
        self.assertEqual(result.language, "hi-IN")
        self.assertEqual(result.number_locale, "hi-IN")

    def test_expands_devanagari_digits_into_spoken_hindi(self):
        result = make_tokenizer().tokenize("मेरे पास २५ किताबें हैं।")
        self.assertIn("पच्चीस", result.spoken_text)
        self.assertFalse(any(char.isascii() and char.isdigit() for char in result.spoken_text))

    def test_expands_numeric_only_input(self):
        result = make_tokenizer().tokenize("123")
        self.assertEqual(result.spoken_text, "एक सौ तेईस")
        self.assertEqual(make_tokenizer().decode(result.token_ids), result.spoken_text)

    def test_expands_date_time_currency_and_percent_before_encoding(self):
        tokenizer = make_tokenizer()
        date_result = tokenizer.tokenize("आज 2026-12-27 है।")
        self.assertIn("दिसंबर", date_result.spoken_text)
        time_result = tokenizer.tokenize("बैठक 10:30 बजे है।")
        self.assertIn("बजकर", time_result.spoken_text)
        currency_result = tokenizer.tokenize("कुल राशि ₹1,25,000 है।")
        self.assertIn("एक लाख पच्चीस हज़ार रुपये", currency_result.spoken_text)
        percent_result = tokenizer.tokenize("कुल 25% है।")
        self.assertIn("प्रतिशत", percent_result.spoken_text)
        for item in (date_result, time_result, currency_result, percent_result):
            self.assertTrue(item.token_ids)

    def test_bos_and_eos_follow_vocabulary_configuration(self):
        tokenizer = make_tokenizer(add_bos=True, add_eos=True)
        result = tokenizer.tokenize("नमस्ते।")
        vocabulary = tokenizer._vocabulary
        self.assertEqual(result.token_ids[0], vocabulary.bos_id)
        self.assertEqual(result.token_ids[-1], vocabulary.eos_id)
        self.assertEqual(tokenizer.decode(result.token_ids), result.spoken_text)

    def test_token_count_and_segments_are_consistent(self):
        result = make_tokenizer().tokenize("नमस्ते। फिर मिलेंगे।")
        self.assertEqual(result.token_count, len(result.token_ids))
        self.assertGreaterEqual(len(result.segments), 2)

    def test_result_does_not_retain_original_raw_transcript(self):
        raw = "मेरे पास 25 किताबें हैं।"
        result = make_tokenizer().tokenize(raw)
        self.assertNotEqual(raw, result.spoken_text)
        self.assertFalse(hasattr(result, "original_text"))

    def test_hinglish_and_latin_input_fail_without_echoing_transcript(self):
        raw = "मेरा privatePhone खो गया।"
        with self.assertRaises(HindiTokenizationError) as caught:
            make_tokenizer().tokenize(raw)
        self.assertNotIn(raw, str(caught.exception))
        self.assertIn("Hindi normalization contract", str(caught.exception))

    def test_non_hindi_script_and_empty_text_fail_closed(self):
        tokenizer = make_tokenizer()
        for text in ("مرحبا", "नमस्ते☃", "   "):
            with self.subTest(text=text), self.assertRaises(HindiTokenizationError):
                tokenizer.tokenize(text)

    def test_missing_character_in_caller_vocabulary_fails_without_dropping_it(self):
        restricted = tuple(symbol for symbol in " नमस्ते" if unicodedata.normalize("NFC", symbol) == symbol)
        tokenizer = make_tokenizer(ordinary_symbols=restricted)
        with self.assertRaises(HindiTokenizationError) as caught:
            tokenizer.tokenize("नमस्ते भारत")
        self.assertIn("not representable", str(caught.exception))
        self.assertNotIn("भारत", str(caught.exception))

    def test_decode_returns_spoken_form_not_original_numeric_format(self):
        tokenizer = make_tokenizer()
        result = tokenizer.tokenize("मेरे पास 007 किताबें हैं।")
        decoded = tokenizer.decode(result.token_ids)
        self.assertEqual(decoded, result.spoken_text)
        self.assertNotIn("007", decoded)

    def test_constructor_rejects_wrong_vocabulary_or_normalizer(self):
        with self.assertRaisesRegex(TypeError, "HindiCharacterVocabulary"):
            HindiTextTokenizer(object())
        vocab = make_tokenizer()._vocabulary
        with self.assertRaisesRegex(TypeError, "TextNormalizer"):
            HindiTextTokenizer(vocab, normalizer=object())

    def test_tokenizer_uses_an_injected_text_normalizer(self):
        tokenizer = make_tokenizer()
        self.assertIsInstance(tokenizer._normalizer, TextNormalizer)
        self.assertEqual(tokenizer.pad_id, tokenizer._vocabulary.pad_id)
        self.assertEqual(tokenizer.vocabulary_size, tokenizer._vocabulary.vocabulary_size)

    def test_language_locale_must_be_hindi(self):
        with self.assertRaises(HindiTokenizationError):
            make_tokenizer().tokenize("नमस्ते", language="en-US")

    def test_non_string_text_is_a_type_error(self):
        with self.assertRaisesRegex(TypeError, "text must be a string"):
            make_tokenizer().tokenize(123)


if __name__ == "__main__":
    unittest.main()
