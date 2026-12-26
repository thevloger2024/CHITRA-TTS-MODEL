"""High-level composition of the optional local language frontend."""
from __future__ import annotations

from dataclasses import dataclass
from .normalization import NormalizedText, TextNormalizer
from .phonemizer import PhonemeGenerator, PhonemeResult


@dataclass(frozen=True, slots=True)
class FrontendResult:
    normalized: NormalizedText
    phonemes: PhonemeResult


class LanguageFrontend:
    """Return normalized text and IPA metadata as separate outputs.

    IPA is never injected into VoiceRequest automatically. A future backend
    must explicitly document and test the input representation it accepts.
    """

    def __init__(self, *, phonemizer: PhonemeGenerator | None = None) -> None:
        self.normalizer = TextNormalizer()
        self.phonemizer = phonemizer or PhonemeGenerator()

    def process(self, text: str, language: str = "auto") -> FrontendResult:
        normalized = self.normalizer.normalize(text, language)
        phones = self.phonemizer.phonemize(normalized.normalized_text, normalized.language)
        warnings = tuple(dict.fromkeys(normalized.warnings + phones.warnings))
        if warnings != phones.warnings:
            phones = PhonemeResult(phones.language, phones.words, phones.complete,
                                   phones.unsupported_tokens, warnings)
        return FrontendResult(normalized, phones)
