"""Raw Hindi text normalization to caller-configured CHITRA character IDs."""
from __future__ import annotations

from dataclasses import dataclass

from .normalization import HindiTextError, NormalizedText, TextNormalizer
from .token_ids import HindiCharacterVocabulary, UnknownHindiSymbolError


class HindiTokenizationError(ValueError):
    """A raw Hindi utterance could not be normalized or encoded safely."""


@dataclass(frozen=True, slots=True)
class HindiTokenizationResult:
    """Immutable spoken-form text and token IDs; the original input is not retained."""

    spoken_text: str
    token_ids: tuple[int, ...]
    language: str
    number_locale: str
    segments: tuple[str, ...]

    @property
    def token_count(self) -> int:
        return len(self.token_ids)


class HindiTextTokenizer:
    """Compose CHITRA's strict TextNormalizer with its caller-owned vocabulary.

    The normalizer owns spoken-form expansion (numbers, dates, time, currency,
    units and punctuation). The vocabulary owns exact integer IDs and optional
    BOS/EOS behavior. This class chooses neither a vocabulary nor an ID order.
    """

    def __init__(
        self,
        vocabulary: HindiCharacterVocabulary,
        *,
        normalizer: TextNormalizer | None = None,
    ) -> None:
        if not isinstance(vocabulary, HindiCharacterVocabulary):
            raise TypeError("vocabulary must be a HindiCharacterVocabulary.")
        if normalizer is not None and not isinstance(normalizer, TextNormalizer):
            raise TypeError("normalizer must be a TextNormalizer.")
        self._vocabulary = vocabulary
        self._normalizer = normalizer or TextNormalizer()

    @property
    def vocabulary_size(self) -> int:
        return self._vocabulary.vocabulary_size

    @property
    def pad_id(self) -> int:
        return self._vocabulary.pad_id

    @property
    def bos_id(self) -> int:
        return self._vocabulary.bos_id

    @property
    def eos_id(self) -> int:
        return self._vocabulary.eos_id

    def tokenize(self, text: str, language: str = "hi-IN") -> HindiTokenizationResult:
        """Normalize raw Hindi into spoken Devanagari, then encode every codepoint.

        Token-level errors are sanitized and never include the input transcript.
        Boundary markers are controlled exclusively by the supplied vocabulary's
        add_bos / add_eos configuration.
        """
        if not isinstance(text, str):
            raise TypeError("text must be a string.")
        try:
            normalized: NormalizedText = self._normalizer.normalize(text, language)
        except HindiTextError:
            raise HindiTokenizationError(
                "Hindi text did not satisfy CHITRA's strict Hindi normalization contract."
            ) from None

        spoken = normalized.normalized_text
        try:
            token_ids = self._vocabulary.encode(spoken)
        except (UnknownHindiSymbolError, ValueError):
            raise HindiTokenizationError(
                "Normalized spoken Hindi is not representable by the configured vocabulary."
            ) from None

        return HindiTokenizationResult(
            spoken_text=spoken,
            token_ids=tuple(token_ids),
            language=normalized.language,
            number_locale=normalized.number_locale,
            segments=tuple(normalized.segments),
        )

    def decode(self, token_ids, *, skip_special_tokens: bool = True) -> str:
        """Decode IDs to spoken normalized Hindi, not to the original written form."""
        try:
            return self._vocabulary.decode(
                token_ids, skip_special_tokens=skip_special_tokens
            )
        except (TypeError, ValueError):
            raise HindiTokenizationError(
                "Token IDs are invalid for the configured Hindi vocabulary."
            ) from None


__all__ = [
    "HindiTextTokenizer",
    "HindiTokenizationError",
    "HindiTokenizationResult",
]
