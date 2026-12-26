"""Offline Hindi-only Unicode and deterministic text normalization."""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

SUPPORTED_LANGUAGES = frozenset({"auto", "hi-IN"})
_DEV_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")
_HI = (
    "शून्य|एक|दो|तीन|चार|पाँच|छह|सात|आठ|नौ|दस|ग्यारह|बारह|तेरह|चौदह|"
    "पंद्रह|सोलह|सत्रह|अठारह|उन्नीस|बीस|इक्कीस|बाईस|तेईस|चौबीस|पच्चीस|"
    "छब्बीस|सत्ताईस|अट्ठाईस|उनतीस|तीस|इकतीस|बत्तीस|तैंतीस|चौंतीस|पैंतीस|"
    "छत्तीस|सैंतीस|अड़तीस|उनतालीस|चालीस|इकतालीस|बयालीस|तैंतालीस|चवालीस|"
    "पैंतालीस|छियालीस|सैंतालीस|अड़तालीस|उनचास|पचास|इक्यावन|बावन|तिरपन|"
    "चौवन|पचपन|छप्पन|सत्तावन|अट्ठावन|उनसठ|साठ|इकसठ|बासठ|तिरसठ|चौंसठ|"
    "पैंसठ|छियासठ|सड़सठ|अड़सठ|उनहत्तर|सत्तर|इकहत्तर|बहत्तर|तिहत्तर|"
    "चौहत्तर|पचहत्तर|छिहत्तर|सतहत्तर|अठहत्तर|उन्नासी|अस्सी|इक्यासी|"
    "बयासी|तिरासी|चौरासी|पचासी|छियासी|सत्तासी|अट्ठासी|नवासी|नब्बे|"
    "इक्यानवे|बानवे|तिरानवे|चौरानवे|पंचानवे|छियानवे|सत्तानवे|अट्ठानवे|निन्यानवे"
).split("|")
_MONTH_HI = (
    "", "जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई",
    "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"
)
_TIME = re.compile(r"(?<!\d)(\d{1,2}):([0-5]\d)(?:\s*(AM|PM))?(?!\d)", re.I)
_ISO_DATE = re.compile(r"(?<!\d)(\d{4})-(\d{2})-(\d{2})(?!\d)")
_CURRENCY = re.compile(r"(?<!\w)(₹|Rs\.?|INR|USD|\$|EUR|€)\s*(\d[\d,]*(?:\.\d+)?)(?!\w)", re.I)
_NUMBER = re.compile(r"(?<![\w])(-?\d[\d,]*(?:\.\d+)?)(%?)(?!\w)")


@dataclass(frozen=True, slots=True)
class NormalizedText:
    original_text: str
    normalized_text: str
    language: str
    number_locale: str
    segments: tuple[str, ...]
    warnings: tuple[str, ...] = ()


def detect_language(text: str) -> str:
    """Detect Hindi script; return 'unsupported' instead of guessing another locale."""
    if any("\u0900" <= char <= "\u097f" for char in text):
        return "hi-IN"
    if any(unicodedata.category(char).startswith("L") for char in text):
        return "unsupported"
    return "hi-IN"  # Numeric-only and punctuation-only input uses the Hindi default.


def _hi_under_1000(number: int) -> str:
    if number < 100:
        return _HI[number]
    hundreds, remainder = divmod(number, 100)
    return _HI[hundreds] + " सौ" + ((" " + _HI[remainder]) if remainder else "")


def _hi_integer(number: int) -> str:
    if number < 1000:
        return _hi_under_1000(number)
    for scale, label in ((10_000_000, "करोड़"), (100_000, "लाख"), (1000, "हज़ार")):
        if number >= scale:
            quotient, remainder = divmod(number, scale)
            return _hi_integer(quotient) + " " + label + ((" " + _hi_integer(remainder)) if remainder else "")
    return _hi_under_1000(number)


def _number_words(raw: str) -> str:
    negative = raw.startswith("-")
    value = (raw[1:] if negative else raw).replace(",", "")
    whole, dot, fraction = value.partition(".")
    try:
        phrase = _hi_integer(int(whole or "0")) if int(whole or "0") <= 999_999_999 else " ".join(
            _HI[int(digit)] for digit in str(int(whole or "0"))
        )
    except (ValueError, IndexError):
        return raw
    if dot:
        phrase += " दशमलव " + " ".join(_HI[int(digit)] for digit in fraction)
    return ("ऋण " if negative else "") + phrase


def _sentence_segments(text: str) -> tuple[str, ...]:
    parts = re.findall(r"[^.!?।॥]+[.!?।॥]*", text)
    return tuple(part.strip() for part in parts if part.strip())


class TextNormalizer:
    """Normalize Hindi numbers, dates, times, currency, symbols and punctuation."""

    def normalize(self, text: str, language: str = "auto") -> NormalizedText:
        if not isinstance(text, str):
            raise TypeError("text must be a string")
        if not text.strip():
            raise ValueError("text must not be empty")
        if len(text) > 12_000:
            raise ValueError("text exceeds the 12000-character limit")
        if language not in SUPPORTED_LANGUAGES:
            raise ValueError("CHITRA currently supports Hindi (hi-IN) only")

        original = text
        text = unicodedata.normalize("NFC", text).translate(_DEV_DIGITS)
        text = "".join(
            char for char in text
            if unicodedata.category(char) != "Cf" or char in ("\u200c", "\u200d")
        )
        resolved = detect_language(text) if language == "auto" else language
        if resolved != "hi-IN":
            raise ValueError(
                "CHITRA currently supports Hindi in Devanagari script only; "
                "Romanized Hindi, Hinglish and English are deferred."
            )
        if not any("\u0900" <= char <= "\u097f" for char in text) and any(
            unicodedata.category(char).startswith("L") for char in text
        ):
            raise ValueError(
                "Please enter Hindi in Devanagari script. Romanized Hindi and English are not active packs."
            )

        warnings = []
        if any(char.isascii() and char.isalpha() for char in text):
            warnings.append(
                "Latin-script words inside Hindi text are not supported and will be reported as unsupported tokens."
            )

        def date_replacement(match: re.Match[str]) -> str:
            year, month, day = map(int, match.groups())
            if not 1 <= month <= 12 or not 1 <= day <= 31:
                return match.group(0)
            return f"{_number_words(str(day))} {_MONTH_HI[month]} {_number_words(str(year))}"

        text = _ISO_DATE.sub(date_replacement, text)

        def time_replacement(match: re.Match[str]) -> str:
            hour, minute = int(match.group(1)), int(match.group(2))
            suffix = (match.group(3) or "").upper()
            phrase = _number_words(str(hour)) + " बजकर " + _number_words(str(minute)) + " मिनट"
            if suffix:
                phrase += " " + ("ए एम" if suffix == "AM" else "पी एम")
            return phrase

        text = _TIME.sub(time_replacement, text)

        def currency_replacement(match: re.Match[str]) -> str:
            symbol, amount = match.groups()
            symbol = symbol.upper().rstrip(".")
            unit = "रुपये" if symbol in ("₹", "RS", "INR") else "डॉलर" if symbol in ("$", "USD") else "यूरो"
            return _number_words(amount) + " " + unit

        text = _CURRENCY.sub(currency_replacement, text)

        def number_replacement(match: re.Match[str]) -> str:
            number, percent = match.groups()
            phrase = _number_words(number)
            return phrase + (" प्रतिशत" if percent else "")

        text = _NUMBER.sub(number_replacement, text)
        symbols = {
            "&": " और ",
            "+": " जोड़ ",
            "=": " बराबर ",
            "@": " एट ",
            "#": " हैश ",
        }
        for symbol, spoken in symbols.items():
            text = text.replace(symbol, spoken)

        text = re.sub(r"\s+", " ", text).strip()
        text = re.sub(r"\s+([,.;:!?।॥])", r"\1", text)
        text = re.sub(r"([,;:])(?=\S)", r"\1 ", text)
        return NormalizedText(
            original, text, resolved, "hi-IN", _sentence_segments(text), tuple(warnings)
        )
