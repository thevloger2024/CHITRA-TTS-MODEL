"""Hindi-only CHITRA text frontend."""
from __future__ import annotations

from dataclasses import dataclass

from .normalization import NormalizedText, TextNormalizer
from .phonemizer import PhonemeGenerator, PhonemeResult


@dataclass(frozen=True, slots=True)
class FrontendResult:
    normalized: NormalizedText
    phonemes: PhonemeResult


class HindiOnlyFrontend:
    """Validate Hindi-only text and return normalized text plus IPA metadata.

    IPA remains diagnostic/model-preparation metadata. It is not sent to a
    backend until that backend's accepted input representation is specified.
    """

    def __init__(self, *, phonemizer: PhonemeGenerator | None = None) -> None:
        self.normalizer = TextNormalizer()
        self.phonemizer = phonemizer or PhonemeGenerator()

    def process(self, text: str, language: str = "hi-IN") -> FrontendResult:
        normalized = self.normalizer.normalize(text, language)
        phones = self.phonemizer.phonemize(normalized.normalized_text, "hi-IN")
        warnings = tuple(dict.fromkeys(normalized.warnings + phones.warnings))
        if warnings != phones.warnings:
            phones = PhonemeResult(
                phones.language, phones.words, phones.complete,
                phones.unsupported_tokens, warnings
            )
        return FrontendResult(normalized, phones)


# Compatibility name for existing imports; the implementation is now Hindi-only.
LanguageFrontend = HindiOnlyFrontend
