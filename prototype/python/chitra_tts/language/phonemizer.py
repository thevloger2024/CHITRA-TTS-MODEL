"""Offline G2P packs: Hindi, English, Marathi, Bengali and Tamil.

IPA is diagnostic metadata only. No current CHITRA TTS backend is selected.
Hindi inherent-vowel deletion is partly lexicalized because a simple
letter-by-letter rule cannot resolve all medial schwa exceptions.
"""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

from .languages import LANGUAGE_PACKS
from .romanized import transliterate_romanized_hindi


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


# Frequent Hindi words with reviewed schwa, conjunct, nasal and nukta forms.
_HI_IPA = {
    "नमस्ते":"nə.məs.t̪eː", "नमस्कार":"nə.məs.kaːɾ", "भारत":"bʱaː.ɾət̪",
    "कमल":"kə.məl", "नमक":"nə.mək", "लगभग":"ləɡ.bʱəɡ",
    "हिंदी":"ɦɪn.d̪iː", "हिन्दी":"ɦɪn.d̪iː", "पानी":"paː.niː",
    "धन्यवाद":"d̪ʱən.jə.ʋaːd̪", "कृपया":"kɾɪ.pə.jaː", "अच्छा":"ət͡ʃːʰaː",
    "अच्छी":"ət͡ʃːʰiː", "अच्छे":"ət͡ʃːʰeː", "शुक्रिया":"ʃʊ.kɾɪ.jaː",
    "आवाज़":"aː.ʋaːz", "किताब":"kɪ.t̪aːb", "लड़का":"ləɽ.kaː",
    "लड़की":"ləɽ.kiː", "समय":"sə.məj", "विकास":"ʋɪ.kaːs",
    "सुंदर":"sʊn.d̪əɾ", "कमरा":"kəm.ɾaː", "प्रश्न":"pɾəʃ.nə",
    "शक्ति":"ʃək.t̪ɪ", "विद्यालय":"ʋɪd̪.jaː.ləj", "पुस्तक":"pʊs.t̪ək",
    "प्रणाम":"pɾə.naːm", "मित्र":"mɪ.t̪ɾə", "मंत्र":"mən.t̪ɾə",
    "शुक्ल":"ʃʊk.lə", "काव्य":"kaːʋ.jə", "प्रिय":"pɾɪ.jə",
    "साफल्य":"saː.ɸəl.jə", "घर":"ɡʱəɾ", "कल":"kəl", "आज":"aːd͡ʒ",
    "कलम":"kə.ləm", "आकाश":"aː.kaːʃ", "दिल्ली":"d̪ɪl.liː",
    "मुंबई":"mʊm.baːiː", "पटना":"pəʈ.naː", "बिहार":"bɪ.ɦaːɾ",
    "आप":"aːp", "मैं":"mɛ̃ː", "हैं":"ɦɛ̃ː", "है":"ɦɛː", "हूँ":"ɦũː",
    "नहीं":"nə.ɦĩː", "क्या":"k.jaː", "कैसे":"kɛː.seː",
    "मुझे":"mʊ.d͡ʒʱeː", "पूरा":"puː.ɾaː", "काम":"kaːm", "सही":"sə.ɦiː",
    "करो":"kə.ɾoː", "बहुत":"bə.ɦʊt̪", "चाहिए":"t͡ʃaː.ɦɪ.eː",
    "दोस्त":"d̪oːst̪", "बनाओ":"bə.naː.oː", "समझो":"sə.məd͡ʒʱ.oː",
    "देखो":"d̪eː.kʰoː", "लिखो":"lɪ.kʰoː", "पढ़ो":"pə.ɽʱoː",
    "जल्दी":"d͡ʒəl.d̪iː", "धीरे":"d̪ʱiː.ɾeː", "और":"ɔːɾ",
    "फ़ोन":"foːn", "ज़मीन":"zə.miːn", "फ़ाइल":"faː.ɪl",
}
_MR_IPA = {
    "नमस्कार":"nəməs.kaːɾ", "धन्यवाद":"d̪ʱən.jə.ʋaːd̪",
    "महाराष्ट्र":"mə.ɦaː.ɾaːʂ.ʈɾə", "मराठी":"mə.ɾaː.ʈʰiː",
    "पुणे":"pu.ɳeː", "मुंबई":"mʊm.baːiː",
}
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
    "and":"ænd","the":"ðə","is":"ɪz","are":"ɑːɹ","my":"maɪ","name":"neɪm",
    "help":"hɛlp","ready":"ˈɹɛdi","for":"fɔːɹ","with":"wɪð","this":"ðɪs",
    "that":"ðæt","what":"wʌt","how":"haʊ","can":"kæn","not":"nɑːt",
    "very":"ˈvɛɹi","i":"aɪ","we":"wiː","me":"miː","it":"ɪt","to":"tuː",
    "in":"ɪn","on":"ɑːn","of":"əv","your":"jʊɹ","ok":"ˌoʊˈkeɪ",
    "yes":"jɛs","no":"noʊ","code":"koʊd","project":"ˈpɹɑːdʒɛkt",
    "pronunciation":"pɹəˌnʌnsiˈeɪʃən","phoneme":"ˈfoʊniːm",
    "punctuation":"ˌpʌŋktʃuˈeɪʃən","artificial":"ˌɑːɹtɪˈfɪʃəl",
    "intelligence":"ɪnˈtɛlɪdʒəns","software":"ˈsɔːftwɛɹ",
}

_BN_VOWELS = {"অ":"ɔ","আ":"aː","ই":"i","ঈ":"iː","উ":"u","ঊ":"uː","ঋ":"ri","এ":"e","ঐ":"oi","ও":"o","ঔ":"ou"}
_BN_MATRAS = {"া":"aː","ি":"i","ী":"iː","ু":"u","ূ":"uː","ৃ":"ri","ে":"e","ৈ":"oi","ো":"o","ৌ":"ou"}
_BN_CONS = {
    "ক":"k","খ":"kʰ","গ":"ɡ","ঘ":"ɡʱ","ঙ":"ŋ","চ":"t͡ʃ","ছ":"t͡ʃʰ",
    "জ":"d͡ʒ","ঝ":"d͡ʒʱ","ঞ":"ɲ","ট":"ʈ","ঠ":"ʈʰ","ড":"ɖ","ঢ":"ɖʱ",
    "ণ":"ɳ","ত":"t̪","থ":"t̪ʰ","দ":"d̪","ধ":"d̪ʱ","ন":"n","প":"p",
    "ফ":"pʰ","ব":"b","ভ":"bʱ","ম":"m","য":"d͡ʒ","য়":"j","র":"ɾ",
    "ল":"l","শ":"ʃ","ষ":"ʃ","স":"ʃ","হ":"ɦ","ড়":"ɽ","ঢ়":"ɽʱ",
}
_TA_VOWELS = {"அ":"a","ஆ":"aː","இ":"i","ஈ":"iː","உ":"u","ஊ":"uː","எ":"e","ஏ":"eː","ஐ":"ai","ஒ":"o","ஓ":"oː","ஔ":"au"}
_TA_MATRAS = {"ா":"aː","ி":"i","ீ":"iː","ு":"u","ூ":"uː","ெ":"e","ே":"eː","ை":"ai","ொ":"o","ோ":"oː","ௌ":"au"}
_TA_CONS = {
    "க":"k","ங":"ŋ","ச":"t͡ʃ","ஞ":"ɲ","ட":"ʈ","ண":"ɳ","த":"t̪","ந":"n",
    "ப":"p","ம":"m","ய":"j","ர":"ɾ","ல":"l","வ":"ʋ","ழ":"ɻ","ள":"ɭ",
    "ற":"r","ன":"n","ஜ":"d͡ʒ","ஷ":"ʂ","ஸ":"s","ஹ":"ɦ","ஶ":"ʃ",
}
_WORDS = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)?|[\u0900-\u097f]+|[\u0980-\u09ff]+|[\u0b80-\u0bff]+")


_HI_VOWELS = {"अ":"ə","आ":"aː","इ":"ɪ","ई":"iː","उ":"ʊ","ऊ":"uː","ऋ":"ɾɪ","ॠ":"ɾiː","ऌ":"lɪ","ए":"eː","ऐ":"ɛː","ओ":"oː","औ":"ɔː"}
_HI_MATRAS = {"ा":"aː","ि":"ɪ","ी":"iː","ु":"ʊ","ू":"uː","ृ":"ɾɪ","ॄ":"ɾiː","े":"eː","ै":"ɛː","ो":"oː","ौ":"ɔː"}
_HI_CONS = {
    "क":"k","ख":"kʰ","ग":"ɡ","घ":"ɡʱ","ङ":"ŋ","च":"t͡ʃ","छ":"t͡ʃʰ",
    "ज":"d͡ʒ","झ":"d͡ʒʱ","ञ":"ɲ","ट":"ʈ","ठ":"ʈʰ","ड":"ɖ","ढ":"ɖʱ","ण":"ɳ",
    "त":"t̪","थ":"t̪ʰ","द":"d̪","ध":"d̪ʱ","न":"n","प":"p","फ":"pʰ","ब":"b",
    "भ":"bʱ","म":"m","य":"j","र":"ɾ","ल":"l","व":"ʋ","श":"ʃ","ष":"ʂ","स":"s","ह":"ɦ",
    "क़":"q","ख़":"x","ग़":"ɣ","ज़":"z","फ़":"f","ड़":"ɽ","ढ़":"ɽʱ",
    "क़":"q","ख़":"x","ग़":"ɣ","ज़":"z","फ़":"f","ड़":"ɽ","ढ़":"ɽʱ",
}


def _hindi_ipa(word: str, language: str = "hi-IN") -> tuple[str, str]:
    word = unicodedata.normalize("NFC", word)
    lexicon = _MR_IPA if language == "mr-IN" else _HI_IPA
    if word in lexicon:
        return lexicon[word], "lexicon"
    out: list[str] = []
    i = 0
    trailing_schwa = False
    while i < len(word):
        char = word[i]
        key = char
        if i + 1 < len(word) and word[i + 1] == "़":
            key += "़"
            i += 1
        if key in _HI_CONS:
            out.append(_HI_CONS[key])
            i += 1
            if i < len(word) and word[i] in _HI_MATRAS:
                out.append(_HI_MATRAS[word[i]])
                i += 1
                trailing_schwa = False
            elif i < len(word) and word[i] == "्":
                i += 1
                trailing_schwa = False
            else:
                out.append("ə")
                trailing_schwa = True
            continue
        if char in _HI_VOWELS:
            out.append(_HI_VOWELS[char])
            trailing_schwa = False
        elif char in ("ं","ँ"):
            if out and out[-1] in {"ə","aː","ɪ","iː","ʊ","uː","eː","ɛː","oː","ɔː"}:
                out[-1] += "̃"
            else:
                out.append("̃")
            trailing_schwa = False
        elif char == "ः":
            out.append("h")
            trailing_schwa = False
        i += 1
    # Word-final inherent schwa is deleted. Medial exceptions are handled by
    # the lexical list above; unknown words remain explicitly approximate.
    if trailing_schwa and out and out[-1] == "ə":
        out.pop()
    return " ".join(out), "rule_based_conservative"


def _script_ipa(word: str, vowels: dict[str,str], matras: dict[str,str],
                consonants: dict[str,str], virama: str, inherent: str,
                delete_final: bool, anusvara: str | None = None) -> str:
    text = unicodedata.normalize("NFC", word)
    out: list[str] = []
    i = 0
    trailing = False
    while i < len(text):
        char = text[i]
        key = char
        if i + 1 < len(text) and text[i + 1] == "़":
            key += "़"
            i += 1
        if key in consonants:
            out.append(consonants[key])
            i += 1
            if i < len(text) and text[i] in matras:
                out.append(matras[text[i]])
                i += 1
                trailing = False
            elif i < len(text) and text[i] == virama:
                i += 1
                trailing = False
            else:
                out.append(inherent)
                trailing = True
            continue
        if char in vowels:
            out.append(vowels[char])
            trailing = False
        elif anusvara and char == anusvara:
            out.append("ŋ")
            trailing = False
        elif char in ("ঁ","ં","ँ"):
            if out and out[-1] in {"ə","a","aː","ɪ","i","iː","u","uː","e","eː","o","oː","ɔ"}:
                out[-1] += "̃"
            else:
                out.append("̃")
            trailing = False
        elif char == "ঃ":
            out.append("h")
            trailing = False
        i += 1
    if delete_final and trailing and out and out[-1] == inherent:
        out.pop()
    return " ".join(out)


def _bengali_ipa(word: str) -> str:
    return _script_ipa(word, _BN_VOWELS, _BN_MATRAS, _BN_CONS, "্", "ɔ", True, anusvara="ং")


def _tamil_ipa(word: str) -> str:
    return _script_ipa(word, _TA_VOWELS, _TA_MATRAS, _TA_CONS, "்", "a", False)


class PhonemeGenerator:
    """Generate IPA metadata with locale-aware starter language packs."""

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

    def available_languages(self) -> tuple[str, ...]:
        return tuple(LANGUAGE_PACKS)

    def phonemize(self, text: str, language: str = "auto") -> PhonemeResult:
        if not isinstance(text, str):
            raise TypeError("text must be a string")
        if not text.strip():
            raise ValueError("text must not be empty")
        from .normalization import detect_language
        locale = detect_language(text) if language == "auto" else language
        if locale not in LANGUAGE_PACKS:
            return PhonemeResult(locale, (), False, (text,), ("No pronunciation pack is registered for this language.",))

        warnings: list[str] = []
        source_text = text
        roman_result = None
        if locale == "hi-Latn-IN":
            roman_result = transliterate_romanized_hindi(text, all_latin=True)
            source_text = roman_result.transliterated_text
            warnings.extend(roman_result.warnings)
        elif locale == "hinglish":
            roman_result = transliterate_romanized_hindi(text, all_latin=False)
            source_text = roman_result.transliterated_text
            warnings.extend(roman_result.warnings)

        words: list[PhonemeWord] = []
        unsupported: list[str] = []
        for token in _WORDS.findall(source_text):
            if any("\u0900" <= c <= "\u097f" for c in token):
                ipa, status = _hindi_ipa(token, "mr-IN" if locale == "mr-IN" else "hi-IN")
                words.append(PhonemeWord(token, locale, ipa, status))
                if status == "rule_based_conservative":
                    warnings.append("Hindi/Marathi IPA used conservative grapheme rules; medial schwa or regional readings may need a lexicon entry.")
            elif any("\u0980" <= c <= "\u09ff" for c in token):
                words.append(PhonemeWord(token, "bn-IN", _bengali_ipa(token), "rule_based_approximation"))
                warnings.append("Bengali IPA is a starter script mapping; lexical schwa, vowel quality and dialect rules are incomplete.")
            elif any("\u0b80" <= c <= "\u0bff" for c in token):
                words.append(PhonemeWord(token, "ta-IN", _tamil_ipa(token), "rule_based_approximation"))
                warnings.append("Tamil IPA is approximate; context-sensitive stop voicing and dialect allophones are not fully modeled.")
            else:
                en_locale = locale if locale in ("en-IN", "en-US") else "en-IN"
                ipa = self._lexicons.get(en_locale, {}).get(token.casefold())
                if ipa is None:
                    words.append(PhonemeWord(token, en_locale, "", "missing_lexicon"))
                    unsupported.append(token)
                else:
                    words.append(PhonemeWord(token, en_locale, ipa, "dictionary"))
        if roman_result:
            unsupported.extend(roman_result.unsupported_tokens)
        if unsupported:
            warnings.append("Unknown Latin-script words were not guessed; add reviewed dictionary entries.")
        return PhonemeResult(locale, tuple(words), not unsupported, tuple(dict.fromkeys(unsupported)),
                             tuple(dict.fromkeys(warnings)))
