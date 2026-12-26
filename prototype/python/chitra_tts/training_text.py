"""Hindi-only text normalization for the private VITS training corpus."""
from __future__ import annotations

from chitra_tts.language.hindi_inventory import missing_training_characters
from chitra_tts.language.normalization import HindiTextError, TextNormalizer

_PUNCTUATION_TRANSLATION = str.maketrans({
    "‘": "'", "’": "'", "“": '"', "”": '"',
    "—": "-", "–": "-",
})


def normalize_hindi_training_text(value: object) -> str:
    """Return a spoken-form Hindi transcript safe for the Devanagari VITS alphabet.

    Numerals are expanded to Hindi words before training so the model does not
    need ASCII digit or Latin-letter tokens. Mixed Latin/Hindi and other scripts
    fail closed instead of being silently transliterated or dropped.
    """
    raw = str(value or "").replace("\r", " ").replace("\n", " ").strip()
    if not raw or "|" in raw:
        raise ValueError("empty or invalid Hindi transcript")
    raw = raw.translate(_PUNCTUATION_TRANSLATION)
    try:
        normalized = TextNormalizer().normalize(raw, language="hi-IN").normalized_text
    except HindiTextError as exc:
        raise ValueError("transcript is not valid Hindi-only text: " + str(exc)) from exc

    normalized = normalized.strip()
    if not normalized or not any("\u0900" <= char <= "\u097f" for char in normalized):
        raise ValueError("transcript must normalize to spoken Hindi in Devanagari")
    missing = missing_training_characters(normalized)
    if missing:
        raise ValueError(
            "unsupported Hindi training graphemes: "
            + " ".join(repr(char) for char in missing)
        )
    if any(char.isascii() and (char.isalpha() or char.isdigit()) for char in normalized):
        raise ValueError("normalized Hindi training text cannot contain Latin letters or ASCII digits")
    return normalized
