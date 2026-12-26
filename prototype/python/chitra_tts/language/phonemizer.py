"""Starter offline Devanagari-to-IPA rules and a limited English lexicon.

The output is diagnostic metadata. It is not known to be accepted by any
current CHITRA TTS backend (none is selected).
"""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class PhonemeWord:
    text: str
    language: str
    ipa: str
    status: str


@dataclass(frozen=True, slots=True)
class PhonemeResult:
    language: str
    words: tuple[PhonemeWord, ...]
    complete: bool
    unsupported_tokens: tuple[str, ...]
    warnings: tuple[str, ...] = ()

    @property
    def ipa_text(self) -> str:
        return " | ".join(w.ipa for w in self.words if w.ipa)


_HI_OVERRIDES = {
    "नमस्ते": "nə.məs.t̪eː", "भारत": "bʱaː.ɾət̪", "कमल": "kə.məl",
    "हिंदी": "ɦɪ̃n.d̪iː", "पानी": "paː.niː", "धन्यवाद": "d̪ʱən.jə.ʋaːd̪",
    "कृपया": "kɾɪ.pə.jaː", "अच्छा": "ət͡ʃːʰaː", "शुक्रिया": "ʃʊ.kɾɪ.jaː",
    "आवाज़": "aː.ʋaːz",
}
_VOWELS = {"अ":"ə","आ":"aː","इ":"ɪ","ई":"iː","उ":"ʊ","ऊ":"uː","ऋ":"ɾɪ",
           "ए":"eː","ऐ":"ɛː","ओ":"oː","औ":"ɔː"}
_MATRAS = {"ा":"aː","ि":"ɪ","ी":"iː","ु":"ʊ","ू":"uː","ृ":"ɾɪ",
           "े":"eː","ै":"ɛː","ो":"oː","ौ":"ɔː"}
_CONSONANTS = {
    "क":"k","ख":"kʰ","ग":"ɡ","घ":"ɡʱ","ङ":"ŋ","च":"t͡ʃ","छ":"t͡ʃʰ",
    "ज":"d͡ʒ","झ":"d͡ʒʱ","ञ":"ɲ","ट":"ʈ","ठ":"ʈʰ","ड":"ɖ","ढ":"ɖʱ","ण":"ɳ",
    "त":"t̪","थ":"t̪ʰ","द":"d̪","ध":"d̪ʱ","न":"n","प":"p","फ":"pʰ","ब":"b",
    "भ":"bʱ","म":"m","य":"j","र":"ɾ","ल":"l","व":"ʋ","श":"ʃ","ष":"ʂ","स":"s","ह":"ɦ",
    "क़":"q","ख़":"x","ग़":"ɣ","ज़":"z","फ़":"f","ड़":"ɽ","ढ़":"ɽʱ",
    "क़":"q","ख़":"x","ग़":"ɣ","ज़":"z","फ़":"f","ड़":"ɽ","ढ़":"ɽʱ",
}
_VIRAMA = "्"
_NASAL = {"ं", "ँ"}
_WORDS = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)?|[\u0900-\u097f]+")

_EN_IPA = {
    "hello":"həˈloʊ","world":"wɝːld","good":"ɡʊd","morning":"ˈmɔːɹnɪŋ",
    "evening":"ˈiːvnɪŋ","night":"naɪt","thank":"θæŋk","thanks":"θæŋks",
    "you":"juː","please":"pliːz","welcome":"ˈwɛlkəm","voice":"vɔɪs",
    "language":"ˈlæŋɡwɪdʒ","system":"ˈsɪstəm","text":"tɛkst","speech":"spiːtʃ",
    "india":"ˈɪndiə","chitra":"ˈtʃɪtɹə","tts":"ˌtiːtiːˈɛs","ai":"ˌeɪˈaɪ",
    "model":"ˈmɑːdəl","number":"ˈnʌmbɚ","today":"təˈdeɪ","tomorrow":"təˈmɑːɹoʊ",
    "one":"wʌn","two":"tuː","three":"θɹiː","four":"fɔːɹ","five":"faɪv",
    "six":"sɪks","seven":"ˈsɛvən","eight":"eɪt","nine":"naɪn","zero":"ˈzɪɹoʊ",
    "ten":"tɛn","eleven":"ɪˈlɛvən","twelve":"twɛlv","thirteen":"ˌθɝːˈtiːn",
    "fourteen":"ˌfɔːɹˈtiːn","fifteen":"ˌfɪfˈtiːn","sixteen":"ˌsɪksˈtiːn",
    "seventeen":"ˌsɛvənˈtiːn","eighteen":"ˌeɪˈtiːn","nineteen":"ˌnaɪnˈtiːn",
    "twenty":"ˈtwɛnti","thirty":"ˈθɝːti","forty":"ˈfɔːɹti","fifty":"ˈfɪfti",
    "sixty":"ˈsɪksti","seventy":"ˈsɛvənti","eighty":"ˈeɪti","ninety":"ˈnaɪnti",
    "hundred":"ˈhʌndɹəd","thousand":"ˈθaʊzənd","million":"ˈmɪljən",
    "billion":"ˈbɪljən","lakh":"læk","crore":"kɹɔːɹ",
}


def _hindi_ipa(word: str) -> str:
    word = unicodedata.normalize("NFC", word)
    if word in _HI_OVERRIDES:
        return _HI_OVERRIDES[word]
    out = []
    i = 0
    trailing_schwa = False
    while i < len(word):
        char = word[i]
        if i + 1 < len(word) and char + word[i + 1] in _CONSONANTS:
            key = char + word[i + 1]
            i += 2
            out.append(_CONSONANTS[key])
            trailing_schwa = False
            if i < len(word) and word[i] in _MATRAS:
                out.append(_MATRAS[word[i]])
                i += 1
            elif i < len(word) and word[i] == _VIRAMA:
                i += 1
            else:
                out.append("ə")
                trailing_schwa = True
            continue
        if char in _CONSONANTS:
            i += 1
            out.append(_CONSONANTS[char])
            trailing_schwa = False
            if i < len(word) and word[i] in _MATRAS:
                out.append(_MATRAS[word[i]])
                i += 1
            elif i < len(word) and word[i] == _VIRAMA:
                i += 1
            else:
                out.append("ə")
                trailing_schwa = True
            continue
        if char in _VOWELS:
            out.append(_VOWELS[char])
            trailing_schwa = False
        elif char in _NASAL and out:
            out[-1] = out[-1] + "̃"
            trailing_schwa = False
        elif char == "ः":
            out.append("h")
            trailing_schwa = False
        i += 1
    if trailing_schwa and len(out) > 1 and out[-1] == "ə":
        out.pop()
    return " ".join(out)


class PhonemeGenerator:
    """Generate approximate Hindi IPA and dictionary-backed English IPA."""

    def __init__(self, lexicons: dict[str, dict[str, str]] | None = None) -> None:
        self._lexicons = {"en-IN": dict(_EN_IPA), "en-US": dict(_EN_IPA)}
        for locale, entries in (lexicons or {}).items():
            self.register_lexicon(locale, entries)

    def register_lexicon(self, locale: str, entries: dict[str, str]) -> None:
        if not isinstance(locale, str) or not locale.strip() or not isinstance(entries, dict) or not entries:
            raise ValueError("locale and non-empty pronunciation entries are required")
        for word, ipa in entries.items():
            if not isinstance(word, str) or not word.strip() or not isinstance(ipa, str) or not ipa.strip():
                raise ValueError("lexicon must map non-empty words to non-empty IPA strings")
            self._lexicons.setdefault(locale, {})[word.casefold()] = ipa.strip()

    def phonemize(self, text: str, language: str = "auto") -> PhonemeResult:
        if not isinstance(text, str):
            raise TypeError("text must be a string")
        if not text.strip():
            raise ValueError("text must not be empty")
        from .normalization import detect_language
        locale = detect_language(text) if language == "auto" else language
        words, unsupported = [], []
        for token in _WORDS.findall(text):
            if any("\u0900" <= c <= "\u097f" for c in token):
                ipa = _hindi_ipa(token)
                if ipa:
                    words.append(PhonemeWord(token, "hi-IN", ipa, "rule_based_approximation"))
                else:
                    words.append(PhonemeWord(token, "hi-IN", "", "unsupported"))
                    unsupported.append(token)
            else:
                en_locale = locale if locale in ("en-IN", "en-US") else "en-IN"
                ipa = self._lexicons.get(en_locale, {}).get(token.casefold())
                if ipa is None:
                    words.append(PhonemeWord(token, en_locale, "", "missing_lexicon"))
                    unsupported.append(token)
                else:
                    words.append(PhonemeWord(token, en_locale, ipa, "dictionary"))
        warnings = []
        if unsupported:
            warnings.append("Unknown Latin-script words were not guessed; add reviewed dictionary entries.")
        if locale in ("hinglish", "hi-Latn-IN"):
            warnings.append("Romanized Hindi pronunciation is not implemented; provide reviewed lexicon entries.")
        return PhonemeResult(locale, tuple(words), not unsupported, tuple(unsupported), tuple(warnings))
