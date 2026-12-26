"""Registry for the currently supported CHITRA language frontend.

Hindi (India) is the only active language pack. Other languages are deferred
until a complete, independently reviewed pronunciation path is available.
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
    "hi-IN": LanguagePack(
        "hi-IN",
        "Hindi (India)",
        "Devanagari",
        "tested-rules",
        "partial-g2p",
        "Hindi word lexicon, conservative Devanagari rules and explicit uncertainty warnings.",
    ),
}


def get_language_pack(language: str) -> LanguagePack | None:
    """Return an active language pack, or None for an unsupported language."""
    return LANGUAGE_PACKS.get(language)
