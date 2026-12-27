from __future__ import annotations

import unittest

from chitra_tts.language.token_ids import (
    HindiCharacterVocabulary,
    UnknownHindiSymbolError,
)

PAD = "<pad>"
BOS = "<bos>"
EOS = "<eos>"


def ordered_symbols():
    return (
        PAD,
        " ",
        "अ",
        "आ",
        "क",
        "ख",
        "न",
        "म",
        "स",
        "्",
        "त",
        "े",
        "़",
        "ं",
        "ँ",
        "ः",
        "।",
        "०",
        "१",
        BOS,
        EOS,
    )


def make_vocabulary(**overrides):
    values = {
        "ordered_symbols": ordered_symbols(),
        "pad_token": PAD,
        "bos_token": BOS,
        "eos_token": EOS,
    }
    values.update(overrides)
    return HindiCharacterVocabulary(**values)


class HindiCharacterVocabularyTests(unittest.TestCase):
    def test_ids_follow_the_callers_exact_order(self):
        symbols = ordered_symbols()
        vocabulary = make_vocabulary()
        self.assertEqual(vocabulary.vocabulary_size, len(symbols))
        for index, symbol in enumerate(symbols):
            self.assertEqual(vocabulary.token_to_id[symbol], index)
            self.assertEqual(vocabulary.id_to_token[index], symbol)
        self.assertEqual(vocabulary.pad_id, 0)
        self.assertEqual(vocabulary.bos_id, symbols.index(BOS))
        self.assertEqual(vocabulary.eos_id, symbols.index(EOS))

    def test_vocabulary_is_immutable(self):
        supplied = list(ordered_symbols())
        vocabulary = make_vocabulary(ordered_symbols=supplied)
        supplied[1] = "भ"
        self.assertEqual(vocabulary.ordered_symbols[1], " ")
        self.assertIsInstance(vocabulary.ordered_symbols, tuple)
        with self.assertRaises(TypeError):
            vocabulary.token_to_id["भ"] = 99
        with self.assertRaises((AttributeError, TypeError)):
            vocabulary.pad_token = "<different>"

    def test_nfc_encoding_and_decoding_round_trip(self):
        vocabulary = make_vocabulary()
        # NFC keeps Devanagari nukta as its own code point after the base letter.
        encoded = vocabulary.encode("क़नमस्ते")
        self.assertEqual(encoded[:2], (
            vocabulary.token_to_id["क"],
            vocabulary.token_to_id["़"],
        ))
        self.assertEqual(vocabulary.decode(encoded), "क़नमस्ते")

    def test_optional_bos_and_eos_flags(self):
        vocabulary = make_vocabulary(add_bos=True, add_eos=True)
        encoded = vocabulary.encode("नमस्ते")
        self.assertEqual(encoded[0], vocabulary.bos_id)
        self.assertEqual(encoded[-1], vocabulary.eos_id)
        self.assertEqual(vocabulary.decode(encoded), "नमस्ते")
        self.assertEqual(
            vocabulary.decode(encoded, skip_special_tokens=False),
            BOS + "नमस्ते" + EOS,
        )

    def test_padding_and_boundary_ids_are_skipped_by_default(self):
        vocabulary = make_vocabulary()
        sequence = (
            vocabulary.pad_id,
            vocabulary.bos_id,
            vocabulary.token_to_id["न"],
            vocabulary.token_to_id["म"],
            vocabulary.eos_id,
            vocabulary.pad_id,
        )
        self.assertEqual(vocabulary.decode(sequence), "नम")

    def test_unknown_symbol_raises_codepoint_only_diagnostic(self):
        vocabulary = make_vocabulary()
        with self.assertRaises(UnknownHindiSymbolError) as caught:
            vocabulary.encode("नमस्ते☃")
        message = str(caught.exception)
        self.assertIn("U+2603", message)
        self.assertNotIn("☃", message)
        self.assertNotIn("नमस्ते", message)
        self.assertEqual(caught.exception.position, 6)
        self.assertEqual(caught.exception.code_point, 0x2603)

    def test_valid_but_unconfigured_hindi_character_is_not_silently_dropped(self):
        vocabulary = make_vocabulary()
        with self.assertRaisesRegex(UnknownHindiSymbolError, "U\\+0914"):
            vocabulary.encode("औ")

    def test_unknown_latin_or_other_script_reports_only_codepoint(self):
        vocabulary = make_vocabulary()
        for text, code_point in (("SECRET-AUDIO-A", "U+0053"), ("नमस्ते☃", "U+2603")):
            with self.subTest(code_point=code_point):
                with self.assertRaises(UnknownHindiSymbolError) as caught:
                    vocabulary.encode(text)
                self.assertIn(code_point, str(caught.exception))
                self.assertNotIn(text, str(caught.exception))

    def test_rejects_non_string_input_and_invalid_decode_ids(self):
        vocabulary = make_vocabulary()
        with self.assertRaises(TypeError):
            vocabulary.encode(123)
        with self.assertRaises(TypeError):
            vocabulary.decode("012")
        with self.assertRaises(TypeError):
            vocabulary.decode([True])
        with self.assertRaises(TypeError):
            vocabulary.decode([1.5])
        for token_id in (-1, vocabulary.vocabulary_size):
            with self.subTest(token_id=token_id), self.assertRaises(ValueError):
                vocabulary.decode([token_id])

    def test_duplicate_symbols_and_non_single_codepoint_nfc_forms_are_rejected(self):
        symbols = list(ordered_symbols())
        symbols.insert(4, "क")
        with self.assertRaisesRegex(ValueError, "unique"):
            make_vocabulary(ordered_symbols=symbols)

        symbols = list(ordered_symbols())
        symbols.insert(5, "क़")
        with self.assertRaisesRegex(ValueError, "one NFC Unicode code point"):
            make_vocabulary(ordered_symbols=symbols)

    def test_reserved_special_tokens_must_be_distinct_and_present_once(self):
        symbols = list(ordered_symbols())
        symbols.remove(PAD)
        with self.assertRaisesRegex(ValueError, "missing roles: PAD"):
            make_vocabulary(ordered_symbols=symbols)

        with self.assertRaisesRegex(ValueError, "must be distinct"):
            make_vocabulary(bos_token=PAD)

        with self.assertRaisesRegex(ValueError, "cannot collide"):
            make_vocabulary(pad_token="क")

    def test_rejects_multi_codepoint_or_non_inventory_vocabulary_entries(self):
        symbols = list(ordered_symbols())
        symbols.insert(-2, "क्ष")
        with self.assertRaisesRegex(ValueError, "one NFC Unicode code point"):
            make_vocabulary(ordered_symbols=symbols)

        symbols = list(ordered_symbols())
        symbols.insert(-2, "☃")
        with self.assertRaisesRegex(ValueError, "outside the configured Hindi"):
            make_vocabulary(ordered_symbols=symbols)

    def test_rejects_invalid_constructor_types_and_flags(self):
        with self.assertRaises(TypeError):
            make_vocabulary(ordered_symbols="नमस्ते")
        with self.assertRaises(TypeError):
            make_vocabulary(ordered_symbols=("क", 1, PAD, BOS, EOS))
        with self.assertRaises(TypeError):
            make_vocabulary(add_bos=1)
        with self.assertRaises(TypeError):
            make_vocabulary(add_eos="yes")
        with self.assertRaises(ValueError):
            make_vocabulary(ordered_symbols=())
        with self.assertRaises(ValueError):
            make_vocabulary(pad_token=" ")

    def test_empty_text_encodes_to_empty_sequence_without_boundaries(self):
        vocabulary = make_vocabulary()
        self.assertEqual(vocabulary.encode(""), ())
        self.assertEqual(vocabulary.decode(()), "")


if __name__ == "__main__":
    unittest.main()
