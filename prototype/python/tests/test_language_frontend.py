import unittest

from chitra_tts.language import (
    HindiOnlyFrontend, HindiTextError, LanguageFrontend,
    PhonemeGenerator, TextNormalizer, detect_language,
)


class HindiTextNormalizerTests(unittest.TestCase):
    def setUp(self):
        self.normalizer = TextNormalizer()

    def test_only_hindi_locale_is_accepted(self):
        self.assertEqual(self.normalizer.normalize("नमस्ते").language, "hi-IN")
        for locale in ("en-IN", "auto", "mr-IN"):
            with self.subTest(locale=locale), self.assertRaises(HindiTextError):
                self.normalizer.normalize("नमस्ते", locale)

    def test_latin_hinglish_and_other_scripts_are_rejected(self):
        for value in ("Hello world", "नमस्ते hello", "मेरा phone खो गया", "مرحبا", "ਸਤ ਸ੍ਰੀ ਅਕਾਲ"):
            with self.subTest(value=value), self.assertRaises(HindiTextError):
                self.normalizer.normalize(value)

    def test_devanagari_digits_expand(self):
        result = self.normalizer.normalize("मेरे पास २५ किताबें हैं।")
        self.assertIn("पच्चीस", result.normalized_text)
        self.assertNotIn("२५", result.normalized_text)

    def test_numeric_only_input_uses_hindi_locale_and_spoken_words(self):
        result = self.normalizer.normalize("25")
        self.assertEqual(result.language, "hi-IN")
        self.assertIn("पच्चीस", result.normalized_text)
        self.assertFalse(any(char.isascii() and char.isdigit() for char in result.normalized_text))

    def test_currency_uses_indian_number_words(self):
        result = self.normalizer.normalize("कुल राशि ₹1,25,000 है।")
        self.assertIn("एक लाख पच्चीस हज़ार रुपये", result.normalized_text)

    def test_decimal_and_percent_expand(self):
        result = self.normalizer.normalize("मूल्य 3.14 है और छूट 25% है।")
        self.assertIn("तीन दशमलव एक चार", result.normalized_text)
        self.assertIn("पच्चीस प्रतिशत", result.normalized_text)

    def test_iso_date_and_time_expand(self):
        result = self.normalizer.normalize("आज 2026-12-26 को 5:30 अपराह्न बजे।")
        self.assertIn("छब्बीस दिसंबर दो हज़ार छब्बीस", result.normalized_text)
        self.assertIn("पाँच बजकर तीस मिनट अपराह्न", result.normalized_text)

    def test_invalid_date_is_spoken_and_warned(self):
        result = self.normalizer.normalize("2026-15-45 को")
        self.assertNotIn("2026-15-45", result.normalized_text)
        self.assertTrue(result.warnings)

    def test_symbols_and_units_expand(self):
        symbols = self.normalizer.normalize("राम + श्याम = पाँच!")
        self.assertIn("राम जोड़ श्याम बराबर पाँच", symbols.normalized_text)
        mixed = self.normalizer.normalize("दूरी 5 किमी है।")
        self.assertIn("पाँच किलोमीटर", mixed.normalized_text)
        ampersand = self.normalizer.normalize("नमस्ते & धन्यवाद = 5!").normalized_text
        self.assertIn("और", ampersand)
        self.assertIn("बराबर", ampersand)
        self.assertTrue(ampersand.endswith("!"))

    def test_sentence_splitting(self):
        result = self.normalizer.normalize("पहला वाक्य। दूसरा वाक्य?")
        self.assertEqual(len(result.segments), 2)

    def test_detect_language_rejects_non_hindi_without_guessing(self):
        self.assertEqual(detect_language("नमस्ते"), "hi-IN")
        with self.assertRaises(HindiTextError):
            detect_language("Hello")
        with self.assertRaises(HindiTextError):
            detect_language("नमस्ते hello")


class HindiPhonemizerTests(unittest.TestCase):
    def setUp(self):
        self.generator = PhonemeGenerator()

    def test_curated_lexicon_words(self):
        result = self.generator.phonemize("नमस्ते भारत")
        self.assertEqual(result.words[0].ipa, "nə.məs.t̪eː")
        self.assertEqual(result.words[1].ipa, "bʱaː.ɾət̪")
        self.assertTrue(result.complete)
        self.assertTrue(all(word.status == "lexicon" for word in result.words))

    def test_medial_schwa_regressions(self):
        result = self.generator.phonemize("कमल नमक लगभग")
        self.assertEqual([word.ipa for word in result.words],
                         ["kə.məl", "nə.mək", "ləɡ.bʱəɡ"])

    def test_conjunct_nukta_and_aspiration(self):
        result = self.generator.phonemize("प्रश्न ज़मीन फ़ोन खिड़की")
        self.assertEqual(result.words[0].ipa, "pɾəʃ.nə")
        self.assertTrue(result.words[1].ipa.startswith("z"))
        self.assertEqual(result.words[2].ipa, "foːn")
        self.assertIn("kʰ", result.words[3].ipa)
        self.assertIn("ɽ", result.words[3].ipa)
        self.assertTrue(any("्" in unit for unit in self.generator.phonemize("प्रशिक्षण").words[0].orthographic_units))

    def test_nasalization_words(self):
        result = self.generator.phonemize("चाँद गाँव हिंदी हैं धन्यवाद")
        self.assertIn("̃", result.words[0].ipa)
        self.assertIn("̃", result.words[1].ipa)
        self.assertIn("n", result.words[2].ipa)
        self.assertIn("̃", result.words[3].ipa)
        self.assertEqual(result.words[4].ipa, "d̪ʱən.jə.ʋaːd̪")

    def test_unknown_hindi_uses_conservative_rules_and_warning(self):
        result = self.generator.phonemize("अपरिचित")
        self.assertTrue(result.words[0].ipa)
        self.assertEqual(result.words[0].status, "rule_based_conservative")
        self.assertTrue(any("medial schwa" in warning for warning in result.warnings))

    def test_language_outside_hindi_is_not_guessed(self):
        result = self.generator.phonemize("Hello world", "en-IN")
        self.assertFalse(result.complete)
        self.assertEqual(result.unsupported_tokens, ("Hello world",))

    def test_latin_token_inside_hindi_is_rejected(self):
        result = LanguageFrontend().process("नमस्ते hello", "hi-IN")
        self.assertFalse(result.phonemes.complete)
        self.assertEqual(result.phonemes.unsupported_tokens, ("hello",))
        self.assertTrue(any("Latin-script" in warning for warning in result.phonemes.warnings))

    def test_custom_hindi_lexicon(self):
        generator = PhonemeGenerator()
        generator.register_lexicon("hi-IN", {"कग": "kəɡ"})
        self.assertEqual(generator.phonemize("कग").words[0].ipa, "kəɡ")
        with self.assertRaises(ValueError):
            generator.register_lexicon("en-IN", {"school": "skuːl"})
        with self.assertRaises(ValueError):
            generator.register_lexicon("hi-IN", {"school": "skuːl"})

    def test_frontend_alias_and_completeness(self):
        frontend = HindiOnlyFrontend()
        self.assertTrue(frontend.process("नमस्ते").phonemes.complete)
        self.assertIsInstance(LanguageFrontend(), HindiOnlyFrontend)
        mixed = frontend.process("नमस्ते hello", "hi-IN")
        self.assertFalse(mixed.phonemes.complete)
        self.assertEqual(mixed.phonemes.unsupported_tokens, ("hello",))


if __name__ == "__main__":
    unittest.main()
