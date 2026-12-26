import unittest

from chitra_tts.language import LANGUAGE_PACKS, PhonemeGenerator, TextNormalizer, get_language_pack


class HindiPronunciationTests(unittest.TestCase):
    def setUp(self):
        self.generator = PhonemeGenerator()

    def test_only_hindi_pack_is_active(self):
        self.assertEqual(tuple(LANGUAGE_PACKS), ("hi-IN",))
        self.assertIsNotNone(get_language_pack("hi-IN"))
        for deferred in ("en-IN", "en-US", "hinglish", "hi-Latn-IN", "mr-IN", "bn-IN", "ta-IN"):
            self.assertIsNone(get_language_pack(deferred))

    def test_medial_and_final_schwa_lexicon_regressions(self):
        result = self.generator.phonemize("कमल नमक लगभग", "hi-IN")
        self.assertEqual(result.words[0].ipa, "kə.məl")
        self.assertEqual(result.words[1].ipa, "nə.mək")
        self.assertEqual(result.words[2].ipa, "ləɡ.bʱəɡ")
        self.assertTrue(all(word.status == "lexicon" for word in result.words))

    def test_conjunct_and_nukta_lexical_forms(self):
        result = self.generator.phonemize("प्रश्न ज़मीन फ़ोन", "hi-IN")
        self.assertEqual(result.words[0].ipa, "pɾəʃ.nə")
        self.assertTrue(result.words[1].ipa.startswith("z"))
        self.assertEqual(result.words[2].ipa, "foːn")

    def test_nasalization_and_common_hindi_words(self):
        result = self.generator.phonemize("हिंदी हैं धन्यवाद", "hi-IN")
        self.assertIn("n", result.words[0].ipa)
        self.assertIn("̃", result.words[1].ipa)
        self.assertEqual(result.words[2].ipa, "d̪ʱən.jə.ʋaːd̪")

    def test_unknown_hindi_uses_conservative_rules_and_warning(self):
        result = self.generator.phonemize("अपरिचित", "hi-IN")
        self.assertTrue(result.words[0].ipa)
        self.assertTrue(any("medial schwa" in item for item in result.warnings))

    def test_hindi_number_normalization_remains_active(self):
        result = TextNormalizer().normalize("आज 25 रुपये हैं", "hi-IN")
        self.assertIn("पच्चीस", result.normalized_text)

    def test_english_roman_and_other_indic_modes_stay_deferred(self):
        normalizer = TextNormalizer()
        for text in ("Namaste aap kaise hain", "Hello world", "বাংলা", "தமிழ்"):
            with self.assertRaises(ValueError):
                normalizer.normalize(text)
        with self.assertRaises(ValueError):
            normalizer.normalize("मराठी", "mr-IN")


if __name__ == "__main__":
    unittest.main()
