"""Hindi-only CHITRA text frontend."""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, replace

from .normalization import HindiTextError, NormalizedText, TextNormalizer
from .phonemizer import PhonemeGenerator, PhonemeResult


@dataclass(frozen=True, slots=True)
class FrontendResult:
    normalized: NormalizedText
    phonemes: PhonemeResult

    @property
    def warnings(self) -> tuple[str, ...]:
        """Combined normalization and pronunciation warnings for callers."""
        return tuple(dict.fromkeys(self.normalized.warnings + self.phonemes.warnings))


class HindiOnlyFrontend:
    """Prepare Hindi text and explicitly flag Latin tokens without guessing them.

    Strict TextNormalizer callers receive an error for Latin-script input.
    This orchestration layer preserves mixed input for diagnostics only and
    marks every Latin token unsupported, so VoiceKit cannot send it onward.
    """

    _LATIN_WORD = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)?")

    def __init__(self, *, phonemizer: PhonemeGenerator | None = None) -> None:
        self.normalizer = TextNormalizer()
        self.phonemizer = phonemizer or PhonemeGenerator()

    def process(self, text: str, language: str = "hi-IN") -> FrontendResult:
        try:
            normalized = self.normalizer.normalize(text, language)
        except HindiTextError:
            if not isinstance(text, str) or language != "hi-IN":
                raise
            canonical = unicodedata.normalize("NFC", text)
            if not any("\u0900" <= char <= "\u097f" for char in canonical):
                raise
            scrubbed = self._LATIN_WORD.sub(" ", canonical)
            # All non-Latin characters must still pass the strict Hindi validator.
            self.normalizer.normalize(scrubbed, "hi-IN")
            normalized = NormalizedText(
                original_text=text,
                normalized_text=canonical,
                language="hi-IN",
                number_locale="hi-IN",
                segments=(canonical,),
                warnings=("Latin-script tokens are unsupported; no pronunciation was guessed.",),
            )

        phones = self.phonemizer.phonemize(normalized.normalized_text, "hi-IN")
        warnings = tuple(dict.fromkeys(normalized.warnings + phones.warnings))
        if warnings != phones.warnings:
            phones = PhonemeResult(
                phones.language,
                phones.words,
                phones.complete,
                phones.unsupported_tokens,
                warnings,
            )
        return FrontendResult(normalized, phones)


LanguageFrontend = HindiOnlyFrontend
