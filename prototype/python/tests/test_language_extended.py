import unittest

from chitra_tts.language import (
    LANGUAGE_PACKS, LanguageFrontend, PhonemeGenerator, TextNormalizer,
    get_language_pack, transliterate_romanized_hindi, transliterate_word,
)
from chitra_tts.language.normalization import detect_language


class RomanizedHindiTests(unittest.TestCase):
    def test_common_romanized_sentence_converts(self):
        result = transliterate_romanized_hindi("Namaste, aap kaise hain?")
        self.assertEqual(result.transliterated_text, "नमस्ते, आप कैसे हैं?")
        self.assertEqual(result.unsupported_tokens, ())

    def test_english_words_are_preserved_inside_hinglish(self):
        result = transliterate_romanized_hindi("Mujhe help please karo")
        self.assertEqual(result.transliterated_text, "मुझे help please करो")

    def test_rule_based_fallback_converts_a_regular_token(self):
        value, status = transliterate_word("chalat")
        self.assertEqual(value, "चलत")
        self.assertEqual(status, "rule_based_ambiguous")

    def test_ambiguous_unknown_token_is_reported_not_silently_corrected(self):
        result = transliterate_romanized_hindi("xyzqwerty", all_latin=True)
        self.assertIn("xyzqwerty", result.unsupported_tokens)
        self.assertEqual(result.transliterated_text, "xyzqwerty")

    def test_auto_detects_romanized_hindi(self):
        self.assertEqual(detect_language("Mujhe aaj ghar jaana hai"), "hi-Latn-IN")
        self.assertEqual(detect_language("Good morning everyone"), "en-IN")

    def test_full_frontend_processes_romanized_hindi_and_english(self):
        result = LanguageFrontend().process("Namaste, aap kaise hain? Please help.", "hi-Latn-IN")
        self.assertEqual(result.normalized.language, "hi-Latn-IN")
        self.assertEqual(result.phonemes.words[0].text, "नमस्ते")
        self.assertEqual(result.phonemes.words[-1].text.casefold(), "help")
        self.assertTrue(result.phonemes.complete)


class HindiPronunciationTests(unittest.TestCase):
    def setUp(self):
        self.generator = PhonemeGenerator()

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
        # In हिंदी, anusvara assimilates as a nasal consonant before द; in हैं,
        # chandrabindu marks a nasalized vowel.
        self.assertIn("n", result.words[0].ipa)
        self.assertIn("̃", result.words[1].ipa)
        self.assertEqual(result.words[2].ipa, "d̪ʱən.jə.ʋaːd̪")

    def test_unknown_hindi_uses_conservative_rules_and_warning(self):
        result = self.generator.phonemize("अपरिचित", "hi-IN")
        self.assertTrue(result.words[0].ipa)
        self.assertTrue(any("medial schwa" in item for item in result.warnings))


class AdditionalLanguagePackTests(unittest.TestCase):
    @staticmethod
    def generator():
        return PhonemeGenerator()

    def test_language_pack_registry_exposes_indian_languages(self):
        self.assertIn("bn-IN", LANGUAGE_PACKS)
        self.assertIn("ta-IN", LANGUAGE_PACKS)
        self.assertIn("mr-IN", LANGUAGE_PACKS)
        self.assertEqual(get_language_pack("bn-IN").script, "Bengali")

    def test_script_detection_for_bengali_and_tamil(self):
        self.assertEqual(detect_language("বাংলা ভাষা"), "bn-IN")
        self.assertEqual(detect_language("தமிழ் மொழி"), "ta-IN")

    def test_bengali_starter_g2p(self):
        result = self.generator().phonemize("বাংলা", "bn-IN")
        self.assertTrue(result.words[0].ipa)
        self.assertEqual(result.words[0].status, "rule_based_approximation")

    def test_tamil_starter_g2p(self):
        result = self.generator().phonemize("தமிழ்", "ta-IN")
        self.assertTrue(result.words[0].ipa)
        self.assertIn("ɻ", result.words[0].ipa)

    def test_marathi_lexicon_and_devanagari_shared_map(self):
        result = self.generator().phonemize("मराठी", "mr-IN")
        self.assertEqual(result.words[0].ipa, "mə.ɾaː.ʈʰiː")

    def test_locale_number_expansion_is_not_wrongly_borrowed(self):
        result = TextNormalizer().normalize("বাংলা 25", "bn-IN")
        self.assertIn("25", result.normalized_text)
        self.assertTrue(any("number/date" in warning for warning in result.warnings))


if __name__ == "__main__":
    unittest.main()
