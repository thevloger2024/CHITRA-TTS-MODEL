"""Offline Unicode, language routing and deterministic text normalization."""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

SUPPORTED_LANGUAGES = frozenset({"auto", "hi-IN", "en-IN", "en-US", "hi-Latn-IN", "hinglish", "mr-IN", "bn-IN", "ta-IN"})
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
_EN = ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight",
       "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
       "sixteen", "seventeen", "eighteen", "nineteen")
_EN_TENS = ("", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety")
_MONTH_HI = ("", "जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई",
             "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर")
_MONTH_EN = ("", "January", "February", "March", "April", "May", "June", "July",
             "August", "September", "October", "November", "December")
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
    dev = any("\u0900" <= c <= "\u097f" for c in text)
    bengali = any("\u0980" <= c <= "\u09ff" for c in text)
    tamil = any("\u0b80" <= c <= "\u0bff" for c in text)
    lat = any(c.isascii() and c.isalpha() for c in text)
    if bengali:
        return "bn-IN"
    if tamil:
        return "ta-IN"
    if dev and lat:
        return "hinglish"
    if dev:
        return "hi-IN"
    if lat:
        tokens = {m.casefold() for m in re.findall(r"[A-Za-z]+", text)}
        markers = {
            "aap", "mujhe", "hain", "hai", "kya", "kaise", "nahi", "nahin",
            "namaste", "namaskar", "shukriya", "dhanyavaad", "bahut", "bohot",
            "karna", "karo", "mera", "meri", "mere", "tum", "aaj", "kal",
            "chahiye", "sahi", "kaam", "poora", "pura", "hoon", "hu", "kyun",
        }
        if tokens & markers:
            return "hi-Latn-IN"
    return "en-IN"

def _hi_under_1000(n: int) -> str:
    if n < 100:
        return _HI[n]
    hundreds, rest = divmod(n, 100)
    return _HI[hundreds] + " सौ" + ((" " + _HI[rest]) if rest else "")


def _hi_integer(n: int) -> str:
    if n < 1000:
        return _hi_under_1000(n)
    for scale, word in ((10_000_000, "करोड़"), (100_000, "लाख"), (1000, "हज़ार")):
        if n >= scale:
            q, r = divmod(n, scale)
            return _hi_integer(q) + " " + word + ((" " + _hi_integer(r)) if r else "")
    return _hi_under_1000(n)


def _en_under_1000(n: int) -> str:
    out = []
    hundreds, rest = divmod(n, 100)
    if hundreds:
        out.extend((_EN[hundreds], "hundred"))
    if rest:
        if rest < 20:
            out.append(_EN[rest])
        else:
            tens, units = divmod(rest, 10)
            out.append(_EN_TENS[tens])
            if units:
                out.append(_EN[units])
    return " ".join(out) if out else "zero"


def _en_integer(n: int, indian: bool) -> str:
    if n < 1000:
        return _en_under_1000(n)
    scales = ((10_000_000, "crore"), (100_000, "lakh"), (1000, "thousand")) if indian else (
        (1_000_000_000, "billion"), (1_000_000, "million"), (1000, "thousand"))
    for scale, label in scales:
        if n >= scale:
            q, r = divmod(n, scale)
            return _en_integer(q, indian) + " " + label + ((" " + _en_integer(r, indian)) if r else "")
    return _en_under_1000(n)


def _integer_words(n: int, locale: str) -> str:
    if locale == "hi-IN":
        return _hi_integer(n) if n <= 999_999_999 else " ".join(_HI[int(d)] for d in str(n))
    indian = locale == "en-IN"
    return _en_integer(n, indian) if n <= 999_999_999_999 else " ".join(_EN[int(d)] for d in str(n))


def _number_words(raw: str, locale: str) -> str:
    negative = raw.startswith("-")
    value = (raw[1:] if negative else raw).replace(",", "")
    whole, dot, fraction = value.partition(".")
    try:
        phrase = _integer_words(int(whole or "0"), locale)
    except ValueError:
        return raw
    if dot:
        digit_words = " ".join((_HI if locale == "hi-IN" else _EN)[int(d)] for d in fraction)
        phrase += (" दशमलव " if locale == "hi-IN" else " point ") + digit_words
    if negative:
        phrase = ("ऋण " if locale == "hi-IN" else "minus ") + phrase
    return phrase


def _sentence_segments(text: str) -> tuple[str, ...]:
    parts = re.findall(r"[^.!?।॥]+[.!?।॥]*", text)
    return tuple(p.strip() for p in parts if p.strip())


class TextNormalizer:
    """Normalize common text constructs using local deterministic rules."""

    def normalize(self, text: str, language: str = "auto") -> NormalizedText:
        if not isinstance(text, str):
            raise TypeError("text must be a string")
        if not text.strip():
            raise ValueError("text must not be empty")
        if len(text) > 12_000:
            raise ValueError("text exceeds the 12000-character limit")
        if language not in SUPPORTED_LANGUAGES:
            raise ValueError("unsupported language tag: " + str(language))

        original = text
        text = unicodedata.normalize("NFC", text).translate(_DEV_DIGITS)
        text = "".join(c for c in text if unicodedata.category(c) != "Cf" or c in ("\u200c", "\u200d"))
        resolved = detect_language(text) if language == "auto" else language
        warnings = []
        if resolved == "hi-Latn-IN":
            warnings.append("Romanized Hindi will be transliterated in the phoneme stage; ambiguous words may remain unchanged.")
        if resolved == "hinglish":
            warnings.append("Known Roman Hindi words are converted; unknown Latin tokens are treated as English or reported.")
        if resolved in ("mr-IN", "bn-IN", "ta-IN"):
            warnings.append("Locale-specific number/date verbalization is not implemented; digits and formats are preserved.")

        if resolved in ("hi-IN", "hi-Latn-IN"):
            number_locale = "hi-IN"
        elif resolved == "en-US":
            number_locale = "en-US"
        elif resolved in ("mr-IN", "bn-IN", "ta-IN"):
            number_locale = "raw"
        else:
            number_locale = "en-IN"
        if resolved == "hinglish":
            dev_count = sum(1 for c in text if "\u0900" <= c <= "\u097f")
            latin_count = sum(1 for c in text if c.isascii() and c.isalpha())
            number_locale = "hi-IN" if dev_count >= latin_count else "en-IN"

        if number_locale != "raw":
            months = _MONTH_HI if number_locale == "hi-IN" else _MONTH_EN

            def date_repl(m):
                year, month, day = map(int, m.groups())
                if not 1 <= month <= 12 or not 1 <= day <= 31:
                    return m.group(0)
                if number_locale == "hi-IN":
                    return f"{day} {months[month]} {_number_words(str(year), number_locale)}"
                return f"{months[month]} {day}, {year}"

            text = _ISO_DATE.sub(date_repl, text)

            def time_repl(m):
                hour, minute = int(m.group(1)), int(m.group(2))
                suffix = (m.group(3) or "").upper()
                if number_locale == "hi-IN":
                    phrase = _number_words(str(hour), "hi-IN") + " बजकर " + _number_words(str(minute), "hi-IN") + " मिनट"
                    if suffix:
                        phrase += " " + ("ए एम" if suffix == "AM" else "पी एम")
                    return phrase
                phrase = _number_words(str(hour), number_locale) + " " + _number_words(str(minute), number_locale)
                if suffix:
                    phrase += " " + ("A M" if suffix == "AM" else "P M")
                return phrase

            text = _TIME.sub(time_repl, text)

            def currency_repl(m):
                symbol, amount = m.groups()
                symbol = symbol.upper().rstrip(".")
                if number_locale == "hi-IN":
                    unit = "रुपये" if symbol in ("₹", "RS", "INR") else "डॉलर" if symbol in ("$", "USD") else "यूरो"
                else:
                    unit = "rupees" if symbol in ("₹", "RS", "INR") else "dollars" if symbol in ("$", "USD") else "euros"
                return _number_words(amount, number_locale) + " " + unit

            text = _CURRENCY.sub(currency_repl, text)

            def number_repl(m):
                number, percent = m.groups()
                phrase = _number_words(number, number_locale)
                return phrase + ((" प्रतिशत" if number_locale == "hi-IN" else " percent") if percent else "")

            text = _NUMBER.sub(number_repl, text)
            symbols = {
                "&": " और " if number_locale == "hi-IN" else " and ",
                "+": " जोड़ " if number_locale == "hi-IN" else " plus ",
                "=": " बराबर " if number_locale == "hi-IN" else " equals ",
                "@": " एट " if number_locale == "hi-IN" else " at ",
                "#": " हैश " if number_locale == "hi-IN" else " hash ",
            }
            for symbol, spoken in symbols.items():
                text = text.replace(symbol, spoken)

        text = re.sub(r"\s+", " ", text).strip()
        text = re.sub(r"\s+([,.;:!?।॥])", r"\1", text)
        text = re.sub(r"([,;:])(?=\S)", r"\1 ", text)
        return NormalizedText(original, text, resolved, number_locale, _sentence_segments(text), tuple(warnings))

