import unittest
from chitra_tts.language.hindi_inventory import (
    VOWELS, CONSONANTS, NUKTA, MATRA_SIGNS, COMMON_CONJUNCTS,
    HINDI_TRAINING_CHARACTERS, barakhadi_syllables,
    missing_training_characters, hindi_inventory_coverage,
)

class HindiInventoryTests(unittest.TestCase):
    def test_vowels(self):
        self.assertEqual("अआइईउऊऋएऐओऔ", "".join(VOWELS))
    def test_standard_consonants(self):
        for c in "कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसह":
            self.assertIn(c, CONSONANTS)
    def test_nukta_forms(self):
        for text in NUKTA:
            self.assertEqual(missing_training_characters(text), ())
    def test_matras(self):
        for c in "ािीुूृेैोौ":
            self.assertIn(c, MATRA_SIGNS)
    def test_conjuncts(self):
        for text in COMMON_CONJUNCTS:
            self.assertEqual(missing_training_characters(text), ())
    def test_barakhadi(self):
        matrix = barakhadi_syllables()
        self.assertIn("का", matrix)
        self.assertIn("कि", matrix)
        self.assertIn("कौ", matrix)
        self.assertIn("फ़ी", matrix)
    def test_digits_and_latin(self):
        self.assertIn("०", HINDI_TRAINING_CHARACTERS)
        self.assertIn("A", HINDI_TRAINING_CHARACTERS)
    def test_unsupported_not_dropped(self):
        self.assertEqual(missing_training_characters("नमस्ते☃"), ("☃",))
    def test_coverage(self):
        self.assertTrue(hindi_inventory_coverage("नमस्ते")["complete_for_configured_vocabulary"])

if __name__ == "__main__":
    unittest.main()
