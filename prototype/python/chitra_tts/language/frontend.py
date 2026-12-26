"""Hindi-only CHITRA text frontend.

Strict normalization rejects Latin text. The orchestration frontend permits
mixed Hindi/Latin only for diagnostics; all Latin tokens are marked unsupported
and callers must reject incomplete phonemization before synthesis.
"""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

from .normalization import HindiTextError, NormalizedText, TextNormalizer
from .phonemizer import PhonemeGenerator, PhonemeResult


@dataclass(frozen=True, slots=True)
class FrontendResult:
    normalized: NormalizedText
    phonemes: PhonemeResult

    @property
    def warnings(self) -> tuple[str, ...]:
        """Combine normalization and pronunciation warnings without duplicates."""
        return tuple(dict.fromkeys(self.normalized.warnings + self.phonemes.warnings))


class HindiOnlyFrontend:
    """Validate Hindi text and return normalized text plus diagnostic IPA metadata."""

    _LATIN_WORD = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)?")

    def __init__(self, *, phonemizer: PhonemeGenerator | None = None) -> None:
        self.normalizer = TextNormalizer()
        self.phonemizer = phonemizer or PhonemeGenerator()

    def process(self, text: str, language: str = "hi-IN") -> FrontendResult:
        try:
            normalized = self.normalizer.normalize(text, language)
        except HindiTextError as exc:
            # Only mixed Devanagari + basic Latin is accepted for diagnostic
            # tokenization. Pure Latin and all other scripts remain rejected.
            has_hindi = isinstance(text, str) and any(
                "\u0900" <= char <= "\u097f" for char in text
            )
            has_latin = isinstance(text, str) and any(
                ("A" <= char <= "Z") or ("a" <= char <= "z") for char in text
            )
            if language != "hi-IN" or not (has_hindi and has_latin):
                raise
            preserved = unicodedata.normalize("NFC", text)
            # Validate everything after removing basic Latin words, so emoji,
            # Arabic, Bengali, Tamil, etc. are not accidentally let through.
            self.normalizer.normalize(self._LATIN_WORD.sub(" ", preserved), "hi-IN")
            segments = tuple(
                part.strip()
                for part in re.findall(r"[^.!?।॥]+[.!?।॥]*", preserved)
                if part.strip()
            )
            normalized = NormalizedText(
                original_text=text,
                normalized_text=preserved,
                language="hi-IN",
                number_locale="hi-IN",
                segments=segments,
                warnings=(str(exc),),
            )

        phonemes = self.phonemizer.phonemize(normalized.normalized_text, "hi-IN")
        return FrontendResult(normalized, phonemes)


# Compatibility name retained for existing Hindi-only callers.
LanguageFrontend = HindiOnlyFrontend
