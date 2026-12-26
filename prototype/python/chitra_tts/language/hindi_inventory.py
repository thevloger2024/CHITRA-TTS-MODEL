"""Hindi grapheme coverage inventory for CHITRA TTS."""
from __future__ import annotations
import unicodedata

VOWELS = tuple("अआइईउऊऋएऐओऔ")
EXTENDED_VOWELS = tuple("ॠऌॡ")
CONSONANT_ROWS = {
    "velar": tuple("कखगघङ"), "palatal": tuple("चछजझञ"),
    "retroflex": tuple("टठडढण"), "dental": tuple("तथदधन"),
    "labial": tuple("पफबभम"), "approximants": tuple("यरलव"),
    "sibilants_glottal": tuple("शषसह"),
}
CONSONANTS = tuple(c for row in CONSONANT_ROWS.values() for c in row)
NUKTA = ("क़", "ख़", "ग़", "ज़", "ड़", "ढ़", "फ़", "य़", "ऱ")
NUKTA_PRECOMPOSED = tuple("क़ख़ग़ज़ड़ढ़फ़य़ऱ")
VOWEL_SIGNS = ("", "ा", "ि", "ी", "ु", "ू", "ृ", "े", "ै", "ो", "ौ")
MATRA_SIGNS = tuple("ािीुूृेैोौ") + tuple("ॄॢॣ")
NASAL_MARKS = tuple("ंँः")
VIRAMA = "्"
COMMON_CONJUNCTS = ("क्ष", "त्र", "ज्ञ", "श्र", "द्व", "त्त", "द्द", "द्ध", "क्त", "ष्ट", "स्त्र", "ह्न", "द्म", "ष्ट्र")
DEVANAGARI_DIGITS = tuple("०१२३४५६७८९")
PUNCTUATION = tuple("।॥,.;:!?'-()[]/\"")
LATIN = tuple("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz")
TRAINING_PUNCTUATION = "".join(PUNCTUATION)
HINDI_TRAINING_CHARACTERS = "".join(dict.fromkeys(
    " " + "".join(VOWELS) + "".join(EXTENDED_VOWELS) + "".join(CONSONANTS)
    + "".join(NUKTA_PRECOMPOSED) + "़" + "".join(MATRA_SIGNS) + VIRAMA
    + "".join(NASAL_MARKS) + "ऽ" + "\u200c\u200d"
    + "".join(DEVANAGARI_DIGITS) + "0123456789" + "".join(LATIN)
    + TRAINING_PUNCTUATION
))

def normalize_hindi_text(text: str) -> str:
    return unicodedata.normalize("NFC", text)

def missing_training_characters(text: str) -> tuple[str, ...]:
    allowed = set(HINDI_TRAINING_CHARACTERS)
    return tuple(sorted({c for c in normalize_hindi_text(text) if c not in allowed}))

def barakhadi_syllables() -> tuple[str, ...]:
    return tuple(base + sign for base in CONSONANTS + NUKTA for sign in VOWEL_SIGNS)

def hindi_inventory_coverage(text: str) -> dict[str, object]:
    value = normalize_hindi_text(text)
    missing = missing_training_characters(value)
    return {"normalized_text": value, "missing_codepoints": list(missing),
            "complete_for_configured_vocabulary": not missing}
