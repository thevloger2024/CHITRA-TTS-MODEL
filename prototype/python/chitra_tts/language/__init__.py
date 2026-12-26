"""Dependency-free, Hindi-only CHITRA text and pronunciation frontend."""
from .frontend import FrontendResult, HindiOnlyFrontend, LanguageFrontend
from .normalization import (
    HindiTextError, NormalizedText, TextNormalizer, detect_language,
)
from .phonemizer import PhonemeGenerator, PhonemeResult, PhonemeWord

__all__ = [
    "FrontendResult", "HindiOnlyFrontend", "LanguageFrontend", "HindiTextError",
    "NormalizedText", "TextNormalizer", "detect_language", "PhonemeGenerator",
"""Dependency-free, Hindi-only CHITRA language frontend."""
from .frontend import FrontendResult, LanguageFrontend
from .languages import LANGUAGE_PACKS, LanguagePack, get_language_pack
from .normalization import NormalizedText, TextNormalizer
from .phonemizer import PhonemeGenerator, PhonemeResult, PhonemeWord

__all__ = [
    "FrontendResult", "LanguageFrontend", "LANGUAGE_PACKS", "LanguagePack",
    "get_language_pack", "NormalizedText", "TextNormalizer", "PhonemeGenerator",
    "PhonemeResult", "PhonemeWord",
]
