"""Strict Hindi-only Unicode normalization and spoken-form expansion."""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from datetime import date

SUPPORTED_LANGUAGES = frozenset({"hi-IN"})

HI_NUMBERS = (
    "शून्य", "एक", "दो", "तीन", "चार", "पाँच", "छह", "सात", "आठ", "नौ",
    "दस", "ग्यारह", "बारह", "तेरह", "चौदह", "पंद्रह", "सोलह", "सत्रह",
    "अठारह", "उन्नीस", "बीस", "इक्कीस", "बाईस", "तेईस", "चौबीस", "पच्चीस",
    "छब्बीस", "सत्ताईस", "अट्ठाईस", "उनतीस", "तीस", "इकतीस", "बत्तीस",
    "तैंतीस", "चौंतीस", "पैंतीस", "छत्तीस", "सैंतीस", "अड़तीस", "उनतालीस",
    "चालीस", "इकतालीस", "बयालीस", "तैंतालीस", "चवालीस", "पैंतालीस",
    "छियालीस", "सैंतालीस", "अड़तालीस", "उनचास", "पचास", "इक्यावन", "बावन",
    "तिरपन", "चौवन", "पचपन", "छप्पन", "सत्तावन", "अट्ठावन", "उनसठ", "साठ",
    "इकसठ", "बासठ", "तिरसठ", "चौंसठ", "पैंसठ", "छियासठ", "सड़सठ", "अड़सठ",
    "उनहत्तर", "सत्तर", "इकहत्तर", "बहत्तर", "तिहत्तर", "चौहत्तर", "पचहत्तर",
    "छिहत्तर", "सतहत्तर", "अठहत्तर", "उन्नासी", "अस्सी", "इक्यासी", "बयासी",
    "तिरासी", "चौरासी", "पचासी", "छियासी", "सत्तासी", "अट्ठासी", "नवासी",
    "नब्बे", "इक्यानवे", "बानवे", "तिरानवे", "चौरानवे", "पंचानवे", "छियानवे",
    "सत्तानवे", "अट्ठानवे", "निन्यानवे",
)
MONTHS_HI = (
    "", "जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई",
    "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर",
)
ALLOWED_SYMBOLS = set(",.;:!?।॥-—–()[]{}'’\"/%₹+=&@#_*°")

_DATE = re.compile(r"(?<!\d)(\d{4})-(\d{2})-(\d{2})(?!\d)")
_TIME = re.compile(r"(?<!\d)(\d{1,2}):([0-5]\d)(?:\s*(पूर्वाह्न|अपराह्न))?(?!\d)")
_CURRENCY = re.compile(r"₹\s*(-?\d[\d,]*(?:\.\d+)?)(?!\w)")
_NUMBER = re.compile(r"(?<![\w])(-?\d[\d,]*(?:\.\d+)?)(%?)(?![\w])")


class HindiTextError(ValueError):
    """Raised when the input violates CHITRA's Devanagari Hindi-only contract."""


@dataclass(frozen=True, slots=True)
class NormalizedText:
    original_text: str
    normalized_text: str
    language: str
    number_locale: str
    segments: tuple[str, ...]
    warnings: tuple[str, ...] = ()


def _validate_hindi_script(text: str) -> None:
    for char in text:
        if char.isspace() or (char.isascii() and char.isdigit()):
            continue
        code = ord(char)
        if 0x0900 <= code <= 0x097F or char in ALLOWED_SYMBOLS or char in ("\u200c", "\u200d"):
            continue
        if "A" <= char <= "Z" or "a" <= char <= "z":
            raise HindiTextError(
                f"Hindi-only CHITRA requires Devanagari Hindi; Latin token {char!r} is unsupported."
            )
        raise HindiTextError(
            f"असमर्थित अक्षर {char!r} मिला। CHITRA का वर्तमान इनपुट केवल हिन्दी देवनागरी है।"
        )
    if not any("\u0900" <= char <= "\u097f" for char in text) and not any(
        char.isascii() and char.isdigit() for char in text
    ):
        raise HindiTextError("हिन्दी देवनागरी पाठ दें।")


def detect_language(text: str) -> str:
    """Validate Devanagari Hindi; numeric-only input uses the Hindi locale."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if not text.strip():
        raise HindiTextError("हिन्दी पाठ खाली नहीं हो सकता।")
    _validate_hindi_script(unicodedata.normalize("NFC", text))
    return "hi-IN"


def _under_1000(number: int) -> str:
    if number < 100:
        return HI_NUMBERS[number]
    hundreds, remainder = divmod(number, 100)
    result = HI_NUMBERS[hundreds] + " सौ"
    if remainder:
        result += " " + HI_NUMBERS[remainder]
    return result


def _integer_words(number: int) -> str:
    if number < 1000:
        return _under_1000(number)
    for scale, label in (
        (10_000_000, "करोड़"),
        (100_000, "लाख"),
        (1000, "हज़ार"),
    ):
        if number >= scale:
            quotient, remainder = divmod(number, scale)
            result = _integer_words(quotient) + " " + label
            if remainder:
                result += " " + _integer_words(remainder)
            return result
    return _under_1000(number)


def _digit_words(digits: str) -> str:
    """Speak every digit separately, preserving leading zeroes in identifiers."""
    return " ".join(HI_NUMBERS[int(digit)] for digit in digits)


def _number_words(raw: str) -> str:
    negative = raw.startswith("-")
    value = (raw[1:] if negative else raw).replace(",", "")
    whole, dot, fraction = value.partition(".")
    number = int(whole or "0")
    # A leading zero usually carries meaning in codes, OTPs and identifiers.
    # Do not silently turn values such as 007 into the quantity seven.
    if len(whole) > 1 and whole.startswith("0"):
        phrase = _digit_words(whole)
    elif number <= 999_999_999:
        phrase = _integer_words(number)
    else:
        phrase = _digit_words(whole)
    if dot:
        phrase += " दशमलव " + _digit_words(fraction)
    return ("ऋण " if negative else "") + phrase


def _currency_words(raw: str) -> str:
    """Read INR decimals as rupees and paise when precision is at most 2 digits."""
    negative = raw.startswith("-")
    value = (raw[1:] if negative else raw).replace(",", "")
    whole, dot, fraction = value.partition(".")
    rupees = int(whole or "0")

    if dot and len(fraction) <= 2:
        paise = int(fraction.ljust(2, "0") or "0")
        parts: list[str] = []
        if rupees:
            unit = "रुपया" if rupees == 1 else "रुपये"
            parts.append(f"{_integer_words(rupees)} {unit}")
        elif paise == 0:
            parts.append("शून्य रुपये")
        if paise:
            unit = "पैसा" if paise == 1 else "पैसे"
            parts.append(f"{_integer_words(paise)} {unit}")
        phrase = " ".join(parts)
    elif dot:
        # Preserve precision beyond paise rather than rounding or discarding digits.
        phrase = f"{_number_words(value)} रुपये"
    else:
        unit = "रुपया" if rupees == 1 else "रुपये"
        phrase = f"{_integer_words(rupees)} {unit}"

    return ("ऋण " if negative else "") + phrase


def _sentence_segments(text: str) -> tuple[str, ...]:
    parts = re.findall(r"[^.!?।॥]+[.!?।॥]*", text)
    return tuple(part.strip() for part in parts if part.strip())


def _expand_units(text: str) -> str:
    expansions = {
        "किमी": "किलोमीटर",
        "किग्रा": "किलोग्राम",
        "सेमी": "सेंटीमीटर",
        "मिमी": "मिलीमीटर",
        "ग्रा": "ग्राम",
        "मिलीली": "मिलीलीटर",
    }
    for short, long_form in expansions.items():
        text = re.sub(rf"(?<!\w){re.escape(short)}(?!\w)", long_form, text)
    return text


class TextNormalizer:
    """Normalize Hindi numbers, dates, time, currency, symbols and punctuation."""

    def normalize(self, text: str, language: str = "hi-IN") -> NormalizedText:
        if not isinstance(text, str):
            raise TypeError("text must be a string")
        if language not in SUPPORTED_LANGUAGES:
            raise HindiTextError("CHITRA केवल हिन्दी (hi-IN) locale स्वीकार करता है।")
        if not text.strip():
            raise HindiTextError("हिन्दी पाठ खाली नहीं हो सकता।")

        original = text
        text = unicodedata.normalize("NFC", text).translate(
            str.maketrans("०१२३४५६७८९", "0123456789")
        )
        detect_language(text)
        warnings: list[str] = []

        def expand_date(match: re.Match[str]) -> str:
            year_s, month_s, day_s = match.groups()
            year, month, day = int(year_s), int(month_s), int(day_s)
            try:
                date(year, month, day)
                return f"{_number_words(str(day))} {MONTHS_HI[month]} {_number_words(str(year))}"
            except ValueError:
                warnings.append(f"अमान्य ISO तारीख {match.group(0)!r} को अंकों के हिन्दी उच्चारण में बदला गया।")
                return " ".join(_number_words(part) for part in (year_s, month_s, day_s))

        text = _DATE.sub(expand_date, text)

        def expand_time(match: re.Match[str]) -> str:
            hour_s, minute_s, period = match.groups()
            hour, minute = int(hour_s), int(minute_s)
            if hour > 23:
                warnings.append(f"अमान्य समय {match.group(0)!r} मिला।")
            result = f"{_number_words(str(hour))} बजकर {_number_words(str(minute))} मिनट"
            return result + (f" {period}" if period else "")

        text = _TIME.sub(expand_time, text)

        def expand_currency(match: re.Match[str]) -> str:
            return _currency_words(match.group(1))

        text = _CURRENCY.sub(expand_currency, text)

        def expand_number(match: re.Match[str]) -> str:
            number, percent = match.groups()
            spoken = _number_words(number)
            return spoken + (" प्रतिशत" if percent else "")

        text = _NUMBER.sub(expand_number, text)

        symbol_words = {
            "&": " और ",
            "+": " जोड़ ",
            "=": " बराबर ",
            "@": " एट ",
            "#": " संख्या ",
            "*": " गुणा ",
            "/": " भाग ",
            "°": " डिग्री ",
        }
        for symbol, spoken in symbol_words.items():
            text = text.replace(symbol, spoken)

        text = _expand_units(text)
        text = re.sub(r"\s+", " ", text).strip()
        text = re.sub(r"\s+([,.;:!?।॥])", r"\1", text)
        text = re.sub(r"([,;:])(?=\S)", r"\1 ", text)

        return NormalizedText(
            original_text=original,
            normalized_text=text,
            language="hi-IN",
            number_locale="hi-IN",
            segments=_sentence_segments(text),
            warnings=tuple(dict.fromkeys(warnings)),
        )
