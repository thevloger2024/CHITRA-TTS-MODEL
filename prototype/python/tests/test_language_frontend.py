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

    def test_inr_decimals_are_spoken_as_rupees_and_paise(self):
        cases = {
            "₹12.50": "बारह रुपये पचास पैसे",
            "₹1.05": "एक रुपया पाँच पैसे",
            "₹0.50": "पचास पैसे",
            "₹0.01": "एक पैसा",
            "₹1.00": "एक रुपया",
            "₹12.5": "बारह रुपये पचास पैसे",
        }
        for amount, expected in cases.items():
            with self.subTest(amount=amount):
                result = self.normalizer.normalize(f"कुल राशि {amount} है।")
                self.assertIn(expected, result.normalized_text)
                self.assertNotIn("दशमलव", result.normalized_text)

    def test_inr_precision_beyond_paise_is_preserved_without_rounding(self):
        result = self.normalizer.normalize("राशि ₹1.234 है।")
        self.assertIn("एक दशमलव दो तीन चार रुपये", result.normalized_text)

    def test_negative_inr_amount_is_spoken(self):
        result = self.normalizer.normalize("बकाया ₹-12.50 है।")
        self.assertIn("ऋण बारह रुपये पचास पैसे", result.normalized_text)

    def test_negative_inr_precision_beyond_paise_has_single_negative_marker(self):
        result = self.normalizer.normalize("बकाया ₹-1.234 है।")
        self.assertIn("ऋण एक दशमलव दो तीन चार रुपये", result.normalized_text)
        self.assertNotIn("ऋण ऋण", result.normalized_text)

    def test_negative_zero_inr_precision_keeps_single_sign(self):
        result = self.normalizer.normalize("बकाया ₹-0.005 है।")
        self.assertIn("ऋण शून्य दशमलव शून्य शून्य पाँच रुपये", result.normalized_text)
        self.assertNotIn("ऋण ऋण", result.normalized_text)

    def test_leading_zeroes_are_preserved_for_numeric_identifiers(self):
        cases = {
            "007": "शून्य शून्य सात",
            "0123": "शून्य एक दो तीन",
            "००७": "शून्य शून्य सात",
            "000123456789": "शून्य शून्य शून्य एक दो तीन चार पाँच छह सात आठ नौ",
        }
        for value, expected in cases.items():
            with self.subTest(value=value):
                result = self.normalizer.normalize(value)
                self.assertEqual(result.normalized_text, expected)

        # Ordinary quantities and years retain Hindi number-grouping behavior.
        self.assertEqual(self.normalizer.normalize("2026").normalized_text, "दो हज़ार छब्बीस")
        self.assertEqual(self.normalizer.normalize("25").normalized_text, "पच्चीस")

    def test_decimal_and_percent_expand(self):
        result = self.normalizer.normalize("मूल्य 3.14 है और छूट 25% है।")
        self.assertIn("तीन दशमलव एक चार", result.normalized_text)
        self.assertIn("पच्चीस प्रतिशत", result.normalized_text)

    def test_iso_date_and_time_expand(self):
        result = self.normalizer.normalize("आज 2026-12-26 को 5:30 अपराह्न बजे।")
        self.assertIn("छब्बीस दिसंबर दो हज़ार छब्बीस", result.normalized_text)
        self.assertIn("पाँच बजकर तीस मिनट अपराह्न", result.normalized_text)

        zero_padded = self.normalizer.normalize("मीटिंग 05:03 बजे और 2026-01-05 को है।")
        self.assertIn("पाँच बजकर तीन मिनट", zero_padded.normalized_text)
        self.assertIn("पाँच जनवरी दो हज़ार छब्बीस", zero_padded.normalized_text)
        self.assertNotIn("शून्य पाँच बजकर", zero_padded.normalized_text)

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

class HindiNormalizationReviewRegressionTests(unittest.TestCase):
    def setUp(self):
        self.normalizer = TextNormalizer()

    def test_scaled_inr_amount_uses_indian_magnitude(self):
        result = self.normalizer.normalize("कुल राशि ₹1.5 लाख है।")
        self.assertIn("डेढ़ लाख रुपये", result.normalized_text)
        self.assertNotIn("दशमलव", result.normalized_text)

    def test_scaled_inr_with_written_currency_unit_does_not_duplicate_it(self):
        result = self.normalizer.normalize("कुल राशि ₹1.5 लाख रुपये है।")
        self.assertEqual(result.normalized_text.count("रुपये"), 1)

    def test_zero_minute_time_does_not_say_zero_minutes_or_repeat_baje(self):
        result = self.normalizer.normalize("बैठक 10:00 बजे शुरू होगी।")
        self.assertIn("दस बजे", result.normalized_text)
        self.assertNotIn("शून्य मिनट", result.normalized_text)
        self.assertNotIn("बजे बजे", result.normalized_text)

    def test_day_month_year_slash_date_is_recognized(self):
        result = self.normalizer.normalize("तारीख 25/12/2026 है।")
        self.assertIn("पच्चीस दिसंबर दो हज़ार छब्बीस", result.normalized_text)
        self.assertNotIn("भाग", result.normalized_text)

    def test_numeric_ordinal_is_spoken(self):
        result = self.normalizer.normalize("वह 5वीं कक्षा में पढ़ती है।")
        self.assertIn("पाँचवीं", result.normalized_text)
        self.assertNotIn("5वीं", result.normalized_text)

    def test_attached_number_unit_is_spoken(self):
        result = self.normalizer.normalize("इसका वजन 100ग्रा है।")
        self.assertIn("एक सौ ग्राम", result.normalized_text)
        self.assertNotIn("100ग्रा", result.normalized_text)
