"""Hindi-only offline grapheme-to-IPA metadata.

IPA is diagnostic metadata only. No current CHITRA TTS backend is selected.
Hindi inherent-vowel deletion is partly lexicalized because a simple
letter-by-letter rule cannot resolve all medial schwa exceptions.
"""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

from .languages import LANGUAGE_PACKS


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
        return " | ".join(word.ipa for word in self.words if word.ipa)


# Hindi lexical overrides for common schwa, conjunct, nasal and nukta cases.
# These entries remain subject to native-speaker and phonetics review.
_HI_IPA = {
    "नमस्ते": "nə.məs.t̪eː", "नमस्कार": "nə.məs.kaːɾ", "भारत": "bʱaː.ɾət̪",
    "कमल": "kə.məl", "नमक": "nə.mək", "लगभग": "ləɡ.bʱəɡ",
    "हिंदी": "ɦɪn.d̪iː", "हिन्दी": "ɦɪn.d̪iː", "पानी": "paː.niː",
    "धन्यवाद": "d̪ʱən.jə.ʋaːd̪", "कृपया": "kɾɪ.pə.jaː", "अच्छा": "ət͡ʃːʰaː",
    "अच्छी": "ət͡ʃːʰiː", "अच्छे": "ət͡ʃːʰeː", "शुक्रिया": "ʃʊ.kɾɪ.jaː",
    "आवाज़": "aː.ʋaːz", "किताब": "kɪ.t̪aːb", "लड़का": "ləɽ.kaː",
    "लड़की": "ləɽ.kiː", "समय": "sə.məj", "विकास": "ʋɪ.kaːs",
    "सुंदर": "sʊn.d̪əɾ", "कमरा": "kəm.ɾaː", "प्रश्न": "pɾəʃ.nə",
    "शक्ति": "ʃək.t̪ɪ", "विद्यालय": "ʋɪd̪.jaː.ləj", "पुस्तक": "pʊs.t̪ək",
    "प्रणाम": "pɾə.naːm", "मित्र": "mɪ.t̪ɾə", "मंत्र": "mən.t̪ɾə",
    "शुक्ल": "ʃʊk.lə", "काव्य": "kaːʋ.jə", "प्रिय": "pɾɪ.jə",
    "साफल्य": "saː.ɸəl.jə", "घर": "ɡʱəɾ", "कल": "kəl", "आज": "aːd͡ʒ",
    "कलम": "kə.ləm", "आकाश": "aː.kaːʃ", "दिल्ली": "d̪ɪl.liː",
    "मुंबई": "mʊm.baːiː", "पटना": "pəʈ.naː", "बिहार": "bɪ.ɦaːɾ",
    "आप": "aːp", "मैं": "mɛ̃ː", "हैं": "ɦɛ̃ː", "है": "ɦɛː", "हूँ": "ɦũː",
    "नहीं": "nə.ɦĩː", "क्या": "k.jaː", "कैसे": "kɛː.seː",
    "मुझे": "mʊ.d͡ʒʱeː", "पूरा": "puː.ɾaː", "काम": "kaːm", "सही": "sə.ɦiː",
    "करो": "kə.ɾoː", "बहुत": "bə.ɦʊt̪", "चाहिए": "t͡ʃaː.ɦɪ.eː",
    "दोस्त": "d̪oːst̪", "बनाओ": "bə.naː.oː", "समझो": "sə.məd͡ʒʱ.oː",
    "देखो": "d̪eː.kʰoː", "लिखो": "lɪ.kʰoː", "पढ़ो": "pə.ɽʱoː",
    "जल्दी": "d͡ʒəl.d̪iː", "धीरे": "d̪ʱiː.ɾeː", "और": "ɔːɾ",
    "फ़ोन": "foːn", "ज़मीन": "zə.miːn", "फ़ाइल": "faː.ɪl",
}

_HI_VOWELS = {
    "अ": "ə", "आ": "aː", "इ": "ɪ", "ई": "iː", "उ": "ʊ", "ऊ": "uː",
    "ऋ": "ɾɪ", "ॠ": "ɾiː", "ऌ": "lɪ", "ए": "eː", "ऐ": "ɛː", "ओ": "oː", "औ": "ɔː",
}
_HI_MATRAS = {
    "ा": "aː", "ि": "ɪ", "ी": "iː", "ु": "ʊ", "ू": "uː", "ृ": "ɾɪ",
    "ॄ": "ɾiː", "े": "eː", "ै": "ɛː", "ो": "oː", "ौ": "ɔː",
}
_HI_CONS = {
    "क": "k", "ख": "kʰ", "ग": "ɡ", "घ": "ɡʱ", "ङ": "ŋ", "च": "t͡ʃ", "छ": "t͡ʃʰ",
    "ज": "d͡ʒ", "झ": "d͡ʒʱ", "ञ": "ɲ", "ट": "ʈ", "ठ": "ʈʰ", "ड": "ɖ", "ढ": "ɖʱ",
    "ण": "ɳ", "त": "t̪", "थ": "t̪ʰ", "द": "d̪", "ध": "d̪ʱ", "न": "n", "प": "p",
    "फ": "pʰ", "ब": "b", "भ": "bʱ", "म": "m", "य": "j", "र": "ɾ", "ल": "l",
    "व": "ʋ", "श": "ʃ", "ष": "ʂ", "स": "s", "ह": "ɦ",
    "क़": "q", "ख़": "x", "ग़": "ɣ", "ज़": "z", "फ़": "f", "ड़": "ɽ", "ढ़": "ɽʱ",
    "क़": "q", "ख़": "x", "ग़": "ɣ", "ज़": "z", "फ़": "f", "ड़": "ɽ", "ढ़": "ɽʱ",
}
_WORDS = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)?|[\u0900-\u097f]+")


def _hindi_ipa(word: str) -> tuple[str, str]:
    word = unicodedata.normalize("NFC", word)
    if word in _HI_IPA:
        return _HI_IPA[word], "lexicon"

    output: list[str] = []
    index = 0
    trailing_schwa = False
    while index < len(word):
        char = word[index]
        key = char
        if index + 1 < len(word) and word[index + 1] == "़":
            key += "़"
            index += 1
        if key in _HI_CONS:
            output.append(_HI_CONS[key])
            index += 1
            if index < len(word) and word[index] in _HI_MATRAS:
                output.append(_HI_MATRAS[word[index]])
                index += 1
                trailing_schwa = False
            elif index < len(word) and word[index] == "्":
                index += 1
                trailing_schwa = False
            else:
                output.append("ə")
                trailing_schwa = True
            continue
        if char in _HI_VOWELS:
            output.append(_HI_VOWELS[char])
            trailing_schwa = False
        elif char in ("ं", "ँ"):
            if output and output[-1] in {"ə", "aː", "ɪ", "iː", "ʊ", "uː", "eː", "ɛː", "oː", "ɔː"}:
                output[-1] += "̃"
            else:
                output.append("̃")
            trailing_schwa = False
        elif char == "ः":
            output.append("h")
            trailing_schwa = False
        index += 1

    if trailing_schwa and output and output[-1] == "ə":
        output.pop()
    return " ".join(output), "rule_based_conservative"


class PhonemeGenerator:
    """Generate Hindi IPA metadata without guessing other language pronunciations."""

    def __init__(self, lexicons: dict[str, dict[str, str]] | None = None) -> None:
        self._lexicons = {"hi-IN": {}}
        for locale, entries in (lexicons or {}).items():
            self.register_lexicon(locale, entries)

    def register_lexicon(self, locale: str, entries: dict[str, str]) -> None:
        if locale != "hi-IN":
            raise ValueError("Only the hi-IN Hindi lexicon can be registered")
        if not isinstance(entries, dict) or not entries:
            raise ValueError("a non-empty Hindi pronunciation dictionary is required")
        for word, ipa in entries.items():
            if not isinstance(word, str) or not word.strip() or not isinstance(ipa, str) or not ipa.strip():
                raise ValueError("lexicon must map non-empty Hindi words to non-empty IPA strings")
            self._lexicons["hi-IN"][word] = ipa.strip()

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
            return PhonemeResult(
                locale, (), False, (text,),
                ("Only Hindi (hi-IN) pronunciation is active; other languages are not guessed.",),
            )

        words: list[PhonemeWord] = []
        unsupported: list[str] = []
        warnings: list[str] = []
        for token in _WORDS.findall(text):
            if any("\u0900" <= char <= "\u097f" for char in token):
                custom_ipa = self._lexicons["hi-IN"].get(token)
                if custom_ipa:
                    ipa, status = custom_ipa, "custom_lexicon"
                else:
                    ipa, status = _hindi_ipa(token)
                words.append(PhonemeWord(token, "hi-IN", ipa, status))
                if status == "rule_based_conservative":
                    warnings.append(
                        "Hindi IPA used conservative grapheme rules; medial schwa or regional readings may need a reviewed lexicon entry."
                    )
            else:
                words.append(PhonemeWord(token, "hi-IN", "", "unsupported"))
                unsupported.append(token)
        if unsupported:
            warnings.append(
                "Latin-script tokens were not guessed. Enter Hindi in Devanagari or add a separately reviewed Hindi lexicon entry."
            )
        return PhonemeResult(
            "hi-IN", tuple(words), not unsupported,
            tuple(dict.fromkeys(unsupported)), tuple(dict.fromkeys(warnings))
        )
