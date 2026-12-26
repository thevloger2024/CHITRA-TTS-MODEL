import unittest

from chitra_tts.language import (
    HindiOnlyFrontend, HindiTextError, LanguageFrontend,
    PhonemeGenerator, TextNormalizer, detect_language,
)


class HindiOnlyTextNormalizerTests(unittest.TestCase):
    def setUp(self):
        self.normalizer = TextNormalizer()

    def test_hindi_is_the_only_supported_locale(self):
        self.assertEqual(self.normalizer.normalize("नमस्ते").language, "hi-IN")
        with self.assertRaises(HindiTextError):
            self.normalizer.normalize("नमस्ते", "en-IN")
        with self.assertRaises(HindiTextError):
            self.normalizer.normalize("नमस्ते", "auto")

    def test_latin_and_hinglish_are_rejected(self):
        for value in ("Hello world", "नमस्ते hello", "मेरा phone खो गया"):
            with self.subTest(value=value), self.assertRaises(HindiTextError):
                self.normalizer.normalize(value)

    def test_non_devanagari_script_is_rejected(self):
        with self.assertRaises(HindiTextError):
            self.normalizer.normalize("مرحبا")
        with self.assertRaises(HindiTextError):
            self.normalizer.normalize("ਸਤ ਸ੍ਰੀ ਅਕਾਲ")

    def test_devanagari_digits_expand_to_hindi_words(self):
        result = self.normalizer.normalize("मेरे पास २५ किताबें हैं।")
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

    def test_ascii_numbers_and_indian_currency_expand(self):
        result = self.normalizer.normalize("कुल राशि ₹1,25,000 है।")
        self.assertIn("एक लाख पच्चीस हज़ार रुपये", result.normalized_text)

    def test_decimal_and_percentage_expand(self):
        result = self.normalizer.normalize("मूल्य 3.14 है और छूट 25% है।")
    def test_decimal_and_percent(self):
        result = self.norm.normalize("मूल्य 3.14 है और छूट 25% है।", "hi-IN")
        self.assertIn("तीन दशमलव एक चार", result.normalized_text)
        self.assertIn("पच्चीस प्रतिशत", result.normalized_text)

    def test_iso_date_and_time_expand_in_hindi(self):
        result = self.normalizer.normalize("आज 2026-12-26 को 5:30 अपराह्न बजे।")
        self.assertIn("छब्बीस दिसंबर दो हज़ार छब्बीस", result.normalized_text)
        self.assertIn("पाँच बजकर तीस मिनट अपराह्न", result.normalized_text)

    def test_invalid_date_is_preserved_with_warning(self):
        result = self.normalizer.normalize("2026-15-45 को")
        self.assertNotIn("2026-15-45", result.normalized_text)
        self.assertTrue(result.warnings)

    def test_hindi_symbol_expansion_and_sentence_splitting(self):
        result = self.normalizer.normalize("राम + श्याम = पाँच!")
        self.assertIn("राम जोड़ श्याम बराबर पाँच", result.normalized_text)
    def test_symbols_and_sentence_punctuation(self):
        result = self.norm.normalize("नमस्ते & धन्यवाद = 5!", "hi-IN")
        self.assertIn("और", result.normalized_text)
        self.assertIn("बराबर", result.normalized_text)
        self.assertTrue(result.normalized_text.endswith("!"))
        self.assertEqual(len(result.segments), 1)

    def test_hindi_unit_abbreviation_expansion(self):
        result = self.normalizer.normalize("दूरी 5 किमी है।")
        self.assertIn("पाँच किलोमीटर", result.normalized_text)

    def test_detect_language_does_not_auto_route_other_languages(self):
        self.assertEqual(detect_language("नमस्ते"), "hi-IN")
        with self.assertRaises(HindiTextError):
            detect_language("Hello")
        with self.assertRaises(HindiTextError):
            detect_language("नमस्ते hello")


class HindiOnlyPhonemizerTests(unittest.TestCase):
    def setUp(self):
        self.generator = PhonemeGenerator()

    def test_curated_hindi_word_override(self):
        result = self.generator.phonemize("नमस्ते भारत")
        self.assertEqual(result.words[0].ipa, "nə.məs.t̪eː")
        self.assertEqual(result.words[1].ipa, "bʱaː.ɾət̪")
        self.assertTrue(result.complete)

    def test_hindi_fallback_maps_consonants_and_vowels(self):
        result = self.generator.phonemize("शरद")
        self.assertTrue(result.words[0].ipa)
        self.assertEqual(result.words[0].status, "grapheme_rule_approximation")

    def test_aspirated_and_retroflex_consonants(self):
        result = self.generator.phonemize("खिड़की")
        self.assertIn("kʰ", result.words[0].ipa)
        self.assertIn("ɽ", result.words[0].ipa)

    def test_nasalization_lexicon(self):
        result = self.generator.phonemize("चाँद गाँव")
        self.assertIn("̃", result.words[0].ipa)
        self.assertIn("̃", result.words[1].ipa)

    def test_nukta_word_is_handled(self):
        result = self.generator.phonemize("फ़ोन ज़िंदगी")
        self.assertTrue(result.words[0].ipa)
        self.assertEqual(result.words[0].ipa, "foːn")

    def test_conjunct_aksharas_are_exposed(self):
        result = self.generator.phonemize("प्रशिक्षण")
        self.assertTrue(any("्" in unit for unit in result.words[0].orthographic_units))

    def test_registration_is_hindi_only(self):
        self.generator.register_lexicon("hi-IN", {"विद्यालय": "ʋɪ.d̪jaː.ləj"})
        with self.assertRaises(ValueError):
            self.generator.register_lexicon("en-IN", {"school": "skuːl"})
        with self.assertRaises(ValueError):
            self.generator.register_lexicon("hi-IN", {"school": "skuːl"})

    def test_frontend_is_hindi_only(self):
        frontend = HindiOnlyFrontend()
        self.assertTrue(frontend.process("नमस्ते").phonemes.complete)
        self.assertIsInstance(LanguageFrontend(), HindiOnlyFrontend)
        with self.assertRaises(HindiTextError):
            frontend.process("नमस्ते hello", "hinglish")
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
    def test_frontend_alias_and_completeness(self):
        frontend = HindiOnlyFrontend()
        self.assertTrue(frontend.process("नमस्ते").phonemes.complete)
        self.assertIsInstance(LanguageFrontend(), HindiOnlyFrontend)
        mixed = frontend.process("नमस्ते hello", "hi-IN")
        self.assertFalse(mixed.phonemes.complete)
        self.assertEqual(mixed.phonemes.unsupported_tokens, ("hello",))


if __name__ == "__main__":
    unittest.main()
