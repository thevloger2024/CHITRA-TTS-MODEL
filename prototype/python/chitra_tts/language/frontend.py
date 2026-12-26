"""Hindi-only CHITRA text frontend."""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, replace
from dataclasses import dataclass

from .normalization import HindiTextError, NormalizedText, TextNormalizer
from .phonemizer import PhonemeGenerator, PhonemeResult


@dataclass(frozen=True, slots=True)
class FrontendResult:
    normalized: NormalizedText
    phonemes: PhonemeResult

    @property
    def warnings(self) -> tuple[str, ...]:
        """Combined normalization and pronunciation warnings for callers."""
        """Combine text and pronunciation warnings without duplicates."""
        return tuple(dict.fromkeys(self.normalized.warnings + self.phonemes.warnings))


class HindiOnlyFrontend:
    """Prepare Hindi text and explicitly flag Latin tokens without guessing them.

    Strict TextNormalizer callers receive an error for Latin-script input.
    This orchestration layer preserves mixed input for diagnostics only and
    marks every Latin token unsupported, so VoiceKit cannot send it onward.
    """Validate Devanagari Hindi and return text plus explicit IPA metadata.

    A mixed Hindi/Latin input is preserved for diagnostics so the phonemizer can
    report the exact unsupported Latin tokens. Pure Latin and other scripts are
    rejected by the strict normalizer. No unsupported token is sent to a backend.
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
        except HindiTextError as exc:
            has_hindi = isinstance(text, str) and any(
                "\u0900" <= char <= "\u097f" for char in text
            )
            has_latin = isinstance(text, str) and any(
                ("A" <= char <= "Z") or ("a" <= char <= "z") for char in text
            )
            if not (has_hindi and has_latin):
                raise
            # Preserve mixed-script text exactly (apart from Unicode NFC) so
            # unsupported Latin tokens can be identified and rejected below.
            preserved = unicodedata.normalize("NFC", text)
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


# Compatibility name for callers created before Hindi-only scope was frozen.
LanguageFrontend = HindiOnlyFrontend
