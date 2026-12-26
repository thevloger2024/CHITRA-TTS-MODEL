"""Metadata registry for offline CHITRA language packs.

A pack entry means a local frontend path exists, not that a full TTS model or
production-grade pronunciation coverage is available.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class LanguagePack:
    tag: str
    name: str
    script: str
    frontend_state: str
    pronunciation_state: str
    notes: str


LANGUAGE_PACKS = {
    "hi-IN": LanguagePack("hi-IN", "Hindi (India)", "Devanagari", "tested-rules", "partial-g2p",
        "Curated word lexicon, conservative grapheme rules and final-schwa handling."),
    "hi-Latn-IN": LanguagePack("hi-Latn-IN", "Romanized Hindi", "Latin input / Devanagari output",
        "tested-lexicon-and-rules", "partial-g2p", "Common spelling variants plus cautious transliteration."),
    "hinglish": LanguagePack("hinglish", "Hindi-English mixed", "Devanagari + Latin",
        "basic-code-switch-routing", "partial-g2p", "Known Roman Hindi words convert; English tokens remain Latin."),
    "en-IN": LanguagePack("en-IN", "English (India)", "Latin", "tested-number-rules", "starter-dictionary",
        "Indian number grouping and a limited IPA dictionary."),
    "en-US": LanguagePack("en-US", "English (United States)", "Latin", "tested-number-rules", "starter-dictionary",
        "Western number grouping and a limited IPA dictionary."),
    "mr-IN": LanguagePack("mr-IN", "Marathi (India)", "Devanagari", "script-routing-only", "shared-Indic-approximation",
        "Shared Devanagari phone map and a small Marathi word lexicon; Marathi-specific rules remain incomplete."),
    "bn-IN": LanguagePack("bn-IN", "Bengali (India)", "Bengali", "script-routing-only", "starter-g2p",
        "Starter Bengali script-to-IPA map; lexical schwa and dialect variation remain incomplete."),
    "ta-IN": LanguagePack("ta-IN", "Tamil (India)", "Tamil", "script-routing-only", "starter-g2p",
        "Starter Tamil script-to-IPA map; contextual allophones and dialects remain incomplete."),
}


def get_language_pack(language: str) -> LanguagePack | None:
    return LANGUAGE_PACKS.get(language)
