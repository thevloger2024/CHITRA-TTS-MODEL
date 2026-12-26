import unittest

from chitra_tts.language import LanguageFrontend, PhonemeGenerator, TextNormalizer


class TextNormalizerTests(unittest.TestCase):
    def setUp(self):
        self.norm = TextNormalizer()

    def test_script_routing(self):
        self.assertEqual(self.norm.normalize("नमस्ते").language, "hi-IN")
        self.assertEqual(self.norm.normalize("Hello there").language, "en-IN")
        self.assertEqual(self.norm.normalize("नमस्ते hello").language, "hinglish")

    def test_devanagari_digits_and_hindi_number(self):
        result = self.norm.normalize("मेरे पास २५ किताबें हैं।", "hi-IN")
        self.assertIn("पच्चीस", result.normalized_text)
        self.assertNotIn("२५", result.normalized_text)

    def test_indian_currency(self):
        result = self.norm.normalize("कुल राशि ₹1,25,000 है।", "hi-IN")
        self.assertIn("एक लाख पच्चीस हज़ार रुपये", result.normalized_text)

    def test_english_number_and_percent(self):
        result = self.norm.normalize("There are 1,250 files and 25% are ready.", "en-IN")
        self.assertIn("one thousand two hundred fifty", result.normalized_text)
        self.assertIn("twenty five percent", result.normalized_text)

    def test_decimal(self):
        result = self.norm.normalize("मूल्य 3.14 है।", "hi-IN")
        self.assertIn("तीन दशमलव एक चार", result.normalized_text)

    def test_iso_date_and_time(self):
        result = self.norm.normalize("2026-12-26 को 5:30 PM बजे।", "hi-IN")
        self.assertIn("छब्बीस दिसंबर दो हज़ार छब्बीस", result.normalized_text)
        self.assertIn("पाँच बजकर तीस मिनट पी एम", result.normalized_text)

    def test_symbols_and_sentence_punctuation(self):
        result = self.norm.normalize("A & B = 5!", "en-IN")
        self.assertIn("and", result.normalized_text)
        self.assertIn("equals", result.normalized_text)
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

    def test_english_starter_lexicon(self):
        result = PhonemeGenerator().phonemize("Hello world", "en-IN")
        self.assertEqual(result.words[0].ipa, "həˈloʊ")
        self.assertTrue(result.complete)

    def test_unknown_english_is_not_guessed(self):
        result = PhonemeGenerator().phonemize("supercalifragilistic", "en-IN")
        self.assertFalse(result.complete)
        self.assertEqual(result.unsupported_tokens, ("supercalifragilistic",))

    def test_custom_lexicon(self):
        generator = PhonemeGenerator()
        generator.register_lexicon("en-IN", {"ChitraLabs": "tʃɪtɹə læbz"})
        self.assertEqual(generator.phonemize("ChitraLabs", "en-IN").words[0].ipa, "tʃɪtɹə læbz")

    def test_mixed_pipeline(self):
        result = LanguageFrontend().process("नमस्ते hello", "hinglish")
        self.assertTrue(result.phonemes.complete)
        self.assertEqual(result.normalized.language, "hinglish")


if __name__ == "__main__":
    unittest.main()
