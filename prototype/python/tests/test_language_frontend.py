import unittest

from chitra_tts.language import LanguageFrontend, PhonemeGenerator, TextNormalizer


class TextNormalizerTests(unittest.TestCase):
    def setUp(self):
        self.norm = TextNormalizer()

    def test_hindi_script_and_numeric_only_routing(self):
        self.assertEqual(self.norm.normalize("नमस्ते").language, "hi-IN")
        self.assertEqual(self.norm.normalize("25").language, "hi-IN")

    def test_non_hindi_language_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Hindi"):
            self.norm.normalize("Hello there")
        with self.assertRaisesRegex(ValueError, "Hindi"):
            self.norm.normalize("नमस्ते", "en-IN")

    def test_devanagari_digits_and_hindi_number(self):
        result = self.norm.normalize("मेरे पास २५ किताबें हैं।", "hi-IN")
        self.assertIn("पच्चीस", result.normalized_text)
        self.assertNotIn("२५", result.normalized_text)

    def test_indian_currency(self):
        result = self.norm.normalize("कुल राशि ₹1,25,000 है।", "hi-IN")
        self.assertIn("एक लाख पच्चीस हज़ार रुपये", result.normalized_text)

    def test_decimal_and_percent(self):
        result = self.norm.normalize("मूल्य 3.14 है और छूट 25% है।", "hi-IN")
        self.assertIn("तीन दशमलव एक चार", result.normalized_text)
        self.assertIn("पच्चीस प्रतिशत", result.normalized_text)

    def test_iso_date_and_time(self):
        result = self.norm.normalize("2026-12-26 को 5:30 PM बजे।", "hi-IN")
        self.assertIn("छब्बीस दिसंबर दो हज़ार छब्बीस", result.normalized_text)
        self.assertIn("पाँच बजकर तीस मिनट पी एम", result.normalized_text)

    def test_symbols_and_sentence_punctuation(self):
        result = self.norm.normalize("नमस्ते & धन्यवाद = 5!", "hi-IN")
        self.assertIn("और", result.normalized_text)
        self.assertIn("बराबर", result.normalized_text)
        self.assertTrue(result.normalized_text.endswith("!"))
        self.assertTrue(result.segments)

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            self.norm.normalize(" ")
        with self.assertRaises(ValueError):
            self.norm.normalize("hello", "fr-FR")


class PhonemizerTests(unittest.TestCase):
    def test_hindi_override(self):
        result = PhonemeGenerator().phonemize("नमस्ते भारत", "hi-IN")
        self.assertEqual(result.words[0].ipa, "nə.məs.t̪eː")
        self.assertEqual(result.words[1].ipa, "bʱaː.ɾət̪")

    def test_hindi_rule_based_word(self):
        result = PhonemeGenerator().phonemize("किताब", "hi-IN")
        self.assertTrue(result.words[0].ipa)

    def test_unknown_hindi_is_reported_as_conservative(self):
        result = PhonemeGenerator().phonemize("अपरिचित", "hi-IN")
        self.assertEqual(result.words[0].status, "rule_based_conservative")
        self.assertTrue(any("medial schwa" in warning for warning in result.warnings))

    def test_non_hindi_is_not_guessed(self):
        result = PhonemeGenerator().phonemize("Hello world", "en-IN")
        self.assertFalse(result.complete)
        self.assertEqual(result.unsupported_tokens, ("Hello world",))

    def test_custom_hindi_lexicon(self):
        generator = PhonemeGenerator()
        generator.register_lexicon("hi-IN", {"कग": "kəɡ"})
        self.assertEqual(generator.phonemize("कग", "hi-IN").words[0].ipa, "kəɡ")

    def test_mixed_latin_tokens_are_fail_closed(self):
        result = LanguageFrontend().process("नमस्ते hello", "hi-IN")
        self.assertFalse(result.phonemes.complete)
        self.assertEqual(result.phonemes.unsupported_tokens, ("hello",))
        self.assertTrue(any("Latin-script" in warning for warning in result.phonemes.warnings))


if __name__ == "__main__":
    unittest.main()
