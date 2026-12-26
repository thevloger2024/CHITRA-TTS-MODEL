"""Strict Hindi-only Unicode normalization and spoken-form expansion."""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from datetime import date

SUPPORTED_LANGUAGES = frozenset({"hi-IN"})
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
    "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर",
)
_ALLOWED_SYMBOLS = set(",.;:!?।॥-—–()[]{}'’\"/%₹+*=@#_°&$")
_TIME = re.compile(
    r"(?<!\d)(\d{1,2}):([0-5]\d)(?:\s*(पूर्वाह्न|अपराह्न))?(?!\d)"
)
_ISO_DATE = re.compile(r"(?<!\d)(\d{4})-(\d{2})-(\d{2})(?!\d)")
_CURRENCY = re.compile(r"₹\s*(\d[\d,]*(?:\.\d+)?)(?!\w)")
_NUMBER = re.compile(r"(?<![\w])(-?\d[\d,]*(?:\.\d+)?)(%?)(?!\w)")


class HindiTextError(ValueError):
    """Raised when input is outside the supported Devanagari Hindi scope."""


@dataclass(frozen=True, slots=True)
class NormalizedText:
    original_text: str
    normalized_text: str
    language: str
    number_locale: str
    segments: tuple[str, ...]
    warnings: tuple[str, ...] = ()


def _validate_hindi_script(text: str) -> None:
    has_hindi = False
    has_ascii_digit = False
    for char in text:
        if char.isspace() or char in ("\u200c", "\u200d"):
            continue
        if char.isascii() and char.isdigit():
            has_ascii_digit = True
            continue
        code = ord(char)
        if 0x0900 <= code <= 0x097F:
            has_hindi = True
            continue
        if char in _ALLOWED_SYMBOLS:
            continue
        if "A" <= char <= "Z" or "a" <= char <= "z":
            raise HindiTextError(
                f"Hindi-only CHITRA requires Devanagari Hindi; Latin token {char!r} is unsupported."
            )
        raise HindiTextError(
            f"Hindi-only CHITRA input rejected unsupported character {char!r}; हिन्दी देवनागरी में लिखें।"
        )
    if not has_hindi and not has_ascii_digit:
        raise HindiTextError("Hindi-only CHITRA: हिन्दी देवनागरी पाठ या बोलने योग्य अंक दें।")


def detect_language(text: str) -> str:
    """Validate Hindi-only script and return the single supported locale."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if not text.strip():
        raise HindiTextError("हिन्दी पाठ खाली नहीं हो सकता।")
    normalized = unicodedata.normalize("NFC", text)
    _validate_hindi_script(normalized)
    return "hi-IN"


def _hi_under_1000(number: int) -> str:
    if number < 100:
        return _HI[number]
    hundreds, remainder = divmod(number, 100)
    return _HI[hundreds] + " सौ" + ((" " + _HI[remainder]) if remainder else "")


def _hi_integer(number: int) -> str:
    if number < 0:
        return "ऋण " + _hi_integer(-number)
    if number < 1000:
        return _hi_under_1000(number)
    for scale, label in ((10_000_000, "करोड़"), (100_000, "लाख"), (1000, "हज़ार")):
        if number >= scale:
            quotient, remainder = divmod(number, scale)
            remainder_text = (" " + _hi_integer(remainder)) if remainder else ""
            return _hi_integer(quotient) + " " + label + remainder_text
    return _hi_under_1000(number)


def _number_words(raw: str) -> str:
    negative = raw.startswith("-")
    value = (raw[1:] if negative else raw).replace(",", "")
    whole, dot, fraction = value.partition(".")
    try:
        integer = int(whole or "0")
    except ValueError:
        return raw
    if integer <= 999_999_999:
        phrase = _hi_integer(integer)
    else:
        phrase = " ".join(_HI[int(digit)] for digit in str(integer))
    if dot:
        phrase += " दशमलव " + " ".join(_HI[int(digit)] for digit in fraction)
    return ("ऋण " if negative else "") + phrase


def _sentence_segments(text: str) -> tuple[str, ...]:
    parts = re.findall(r"[^.!?।॥]+[.!?।॥]*", text)
    return tuple(part.strip() for part in parts if part.strip())


def _expand_devanagari_units(text: str) -> str:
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
    """Normalize supported Hindi text without language auto-detection or translation."""

    def normalize(self, text: str, language: str = "hi-IN") -> NormalizedText:
        if not isinstance(text, str):
            raise TypeError("text must be a string")
        if not text.strip():
            raise HindiTextError("हिन्दी पाठ खाली नहीं हो सकता।")
        if len(text) > 12_000:
            raise HindiTextError("पाठ 12,000 अक्षरों की सीमा से बड़ा है।")
        if language not in SUPPORTED_LANGUAGES:
            raise HindiTextError("CHITRA केवल hi-IN हिन्दी इनपुट स्वीकार करता है।")

        original = text
        text = unicodedata.normalize("NFC", text).translate(_DEV_DIGITS)
        text = "".join(
            char for char in text
            if unicodedata.category(char) != "Cf" or char in ("\u200c", "\u200d")
        )
        _validate_hindi_script(text)

        warnings: list[str] = []

        def date_replacement(match: re.Match[str]) -> str:
            year, month, day = map(int, match.groups())
            try:
                date(year, month, day)
            except ValueError:
                warnings.append("अमान्य ISO तारीख के अंकों को अलग-अलग बोला जाएगा।")
                return match.group(0)
            return f"{_hi_integer(day)} {_MONTH_HI[month]} {_hi_integer(year)}"

        text = _ISO_DATE.sub(date_replacement, text)

        def time_replacement(match: re.Match[str]) -> str:
            hour, minute = int(match.group(1)), int(match.group(2))
            suffix = match.group(3)
            if hour > 23:
                warnings.append("अमान्य समय के अंकों को सामान्य संख्या की तरह बोला जाएगा।")
                return match.group(0)
            phrase = _hi_integer(hour) + " बजकर " + _hi_integer(minute) + " मिनट"
            if suffix:
                phrase += " " + suffix
            return phrase

        text = _TIME.sub(time_replacement, text)

        def currency_replacement(match: re.Match[str]) -> str:
            amount = match.group(1)
            raw_amount = amount.replace(",", "")
            unit = "रुपया" if raw_amount in ("1", "1.0") else "रुपये"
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
            "*": " गुणा ",
            "/": " भाग ",
            "°": " डिग्री ",
        }
        for symbol, spoken in symbols.items():
            text = text.replace(symbol, spoken)

        text = _expand_devanagari_units(text)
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
