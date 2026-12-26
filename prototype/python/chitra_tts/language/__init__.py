"""Dependency-free, Hindi-only CHITRA text and pronunciation frontend."""

from .frontend import FrontendResult, HindiOnlyFrontend, LanguageFrontend
from .languages import LANGUAGE_PACKS, LanguagePack, get_language_pack
from .normalization import (
    HindiTextError,
    NormalizedText,
    TextNormalizer,
    detect_language,
)
from .phonemizer import PhonemeGenerator, PhonemeResult, PhonemeWord

__all__ = [
    "FrontendResult",
    "HindiOnlyFrontend",
    "LanguageFrontend",
    "LANGUAGE_PACKS",
    "LanguagePack",
    "get_language_pack",
    "HindiTextError",
    "NormalizedText",
    "TextNormalizer",
    "detect_language",
    "PhonemeGenerator",
    "PhonemeResult",
    "PhonemeWord",
from .normalization import HindiTextError, NormalizedText, TextNormalizer, detect_language
from .phonemizer import PhonemeGenerator, PhonemeResult, PhonemeWord

__all__ = [
    "FrontendResult", "HindiOnlyFrontend", "LanguageFrontend",
    "LANGUAGE_PACKS", "LanguagePack", "get_language_pack",
    "HindiTextError", "NormalizedText", "TextNormalizer", "detect_language",
    "PhonemeGenerator", "PhonemeResult", "PhonemeWord",
]
