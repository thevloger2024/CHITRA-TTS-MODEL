import unittest

from chitra_tts.training_text import normalize_hindi_training_text


class HindiTrainingTextTests(unittest.TestCase):
    def test_devanagari_digits_are_expanded_before_training(self):
        result = normalize_hindi_training_text("मेरे पास २५ किताबें हैं।")
        self.assertIn("पच्चीस", result)
        self.assertNotIn("२५", result)
        self.assertFalse(any(char.isascii() and char.isdigit() for char in result))

    def test_ascii_digits_are_expanded_to_hindi_words(self):
        result = normalize_hindi_training_text("मेरे पास 25 किताबें हैं।")
        self.assertIn("पच्चीस", result)
        self.assertFalse(any(char.isascii() and char.isdigit() for char in result))

    def test_numeric_only_transcript_becomes_spoken_hindi(self):
        self.assertEqual(normalize_hindi_training_text("123"), "एक सौ तेईस")

    def test_common_currency_and_date_values_become_hindi_words(self):
        currency = normalize_hindi_training_text("कुल राशि ₹1,25,000 है।")
        self.assertIn("एक लाख पच्चीस हज़ार रुपये", currency)
        date = normalize_hindi_training_text("आज 2026-12-26 है।")
        self.assertIn("छब्बीस दिसंबर", date)
        self.assertFalse(any(char.isascii() and char.isdigit() for char in date))

    def test_latin_and_hinglish_are_rejected(self):
        for text in ("Hello world", "मेरा phone खो गया।", "नमस्ते hello"):
            with self.subTest(text=text), self.assertRaisesRegex(ValueError, "valid Hindi-only"):
                normalize_hindi_training_text(text)

    def test_non_hindi_script_and_unsupported_symbols_are_rejected(self):
        for text in ("مرحبا", "नमस्ते☃"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                normalize_hindi_training_text(text)

    def test_pipe_delimiter_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "invalid Hindi transcript"):
            normalize_hindi_training_text("नमस्ते | दूसरा पाठ")

    def test_single_word_hindi_response_is_valid_for_training(self):
        self.assertEqual(normalize_hindi_training_text("हाँ"), "हाँ")


if __name__ == "__main__":
    unittest.main()
