"""Hindi-only Devanagari grapheme-to-IPA approximation.

The lexicon handles reviewed word-level exceptions. The fallback maps Hindi
graphemes and drops only word-final inherent schwa; medial schwa decisions
remain provisional and require a larger reviewed Hindi pronunciation lexicon.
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
    orthographic_units: tuple[str, ...] = ()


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


_HI_OVERRIDES = {
    "नमस्ते": "nə.məs.t̪eː",
    "भारत": "bʱaː.ɾət̪",
    "कमल": "kə.məl",
    "हिंदी": "ɦɪ̃n.d̪iː",
    "पानी": "paː.niː",
    "धन्यवाद": "d̪ʱən.jə.ʋaːd̪",
    "कृपया": "kɾɪ.pə.jaː",
    "अच्छा": "ət͡ʃːʰaː",
    "शुक्रिया": "ʃʊ.kɾɪ.jaː",
    "आवाज़": "aː.ʋaːz",
    "किताब": "kɪ.t̪aːb",
    "चाँद": "t͡ʃaː̃nd̪",
    "गाँव": "ɡaː̃ʋ",
    "फ़ोन": "foːn",
    "फोन": "foːn",
    "खिड़की": "kʰɪɽ.kiː",
    "प्रशिक्षण": "pɾə.ʃɪk.ʂəɳ",
    "दृष्टिकोण": "d̪ɾɪʂ.ʈɪ.koːɳ",
    "उत्कृष्टता": "ʊt̪.kɾɪʂ.ʈə.t̪aː",
    "ज़रूरी": "zə.ɾuː.ɾiː",
    "ज़रूरत": "zə.ɾuː.ɾət̪",
    "क्योंकि": "kjoː̃.ki",
    "ध्यान": "d̪ʱjaːn",
    "स्वाभाविक": "sʋaː.bʱaː.ʋɪk",
    "प्राकृतिक": "pɾə.kɾɪ.t̪ɪk",

    "नमक": "nə.mək",
    "लगभग": "ləɡ.bʱəɡ",
    "प्रश्न": "pɾəʃ.nə",
    "शक्ति": "ʃək.t̪ɪ",
    "विद्यालय": "ʋɪd̪.jaː.ləj",
    "पुस्तक": "pʊs.t̪ək",
    "प्रणाम": "pɾə.naːm",
    "मित्र": "mɪ.t̪ɾə",
    "मंत्र": "mən.t̪ɾə",
    "शुक्ल": "ʃʊk.lə",
    "काव्य": "kaːʋ.jə",
    "प्रिय": "pɾɪ.jə",
    "घर": "ɡʱəɾ",
    "कल": "kəl",
    "आज": "aːd͡ʒ",
    "कलम": "kə.ləm",
    "आकाश": "aː.kaːʃ",
    "दिल्ली": "d̪ɪl.liː",
    "मुंबई": "mʊm.baːiː",
    "पटना": "pəʈ.naː",
    "बिहार": "bɪ.ɦaːɾ",
    "आप": "aːp",
    "मैं": "mɛ̃ː",
    "हैं": "ɦɛ̃ː",
    "है": "ɦɛː",
    "हूँ": "ɦũː",
    "नहीं": "nə.ɦĩː",
    "क्या": "k.jaː",
    "कैसे": "kɛː.seː",
    "मुझे": "mʊ.d͡ʒʱeː",
    "पूरा": "puː.ɾaː",
    "काम": "kaːm",
    "सही": "sə.ɦiː",
    "करो": "kə.ɾoː",
    "बहुत": "bə.ɦʊt̪",
    "चाहिए": "t͡ʃaː.ɦɪ.eː",
    "दोस्त": "d̪oːst̪",
    "बनाओ": "bə.naː.oː",
    "समझो": "sə.məd͡ʒʱ.oː",
    "देखो": "d̪eː.kʰoː",
    "लिखो": "lɪ.kʰoː",
    "पढ़ो": "pə.ɽʱoː",
    "जल्दी": "d͡ʒəl.d̪iː",
    "धीरे": "d̪ʱiː.ɾeː",
    "और": "ɔːɾ",
    "ज़मीन": "zə.miːn",
    "फ़ाइल": "faː.ɪl",
}
_VOWELS = {
    "अ": "ə", "आ": "aː", "इ": "ɪ", "ई": "iː", "उ": "ʊ", "ऊ": "uː",
    "ऋ": "ɾɪ", "ए": "eː", "ऐ": "ɛː", "ओ": "oː", "औ": "ɔː",
}
_MATRAS = {
    "ा": "aː", "ि": "ɪ", "ी": "iː", "ु": "ʊ", "ू": "uː",
    "ृ": "ɾɪ", "े": "eː", "ै": "ɛː", "ो": "oː", "ौ": "ɔː",
}
_CONSONANTS = {
    "क": "k", "ख": "kʰ", "ग": "ɡ", "घ": "ɡʱ", "ङ": "ŋ",
    "च": "t͡ʃ", "छ": "t͡ʃʰ", "ज": "d͡ʒ", "झ": "d͡ʒʱ", "ञ": "ɲ",
    "ट": "ʈ", "ठ": "ʈʰ", "ड": "ɖ", "ढ": "ɖʱ", "ण": "ɳ",
    "त": "t̪", "थ": "t̪ʰ", "द": "d̪", "ध": "d̪ʱ", "न": "n",
    "प": "p", "फ": "pʰ", "ब": "b", "भ": "bʱ", "म": "m",
    "य": "j", "र": "ɾ", "ल": "l", "व": "ʋ", "श": "ʃ",
    "ष": "ʂ", "स": "s", "ह": "ɦ",
    "क़": "q", "ख़": "x", "ग़": "ɣ", "ज़": "z", "फ़": "f",
    "ड़": "ɽ", "ढ़": "ɽʱ",
    "क़": "q", "ख़": "x", "ग़": "ɣ", "ज़": "z", "फ़": "f",
    "ड़": "ɽ", "ढ़": "ɽʱ",
}
_NUKTA = "़"
_VIRAMA = "्"
_NASAL_MARKS = {"ं", "ँ"}
_WORDS = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)?|[\u0900-\u097f]+")


def _orthographic_units(word: str) -> tuple[str, ...]:
    """Split a Devanagari word into orthographic akshara-like clusters."""
    units: list[str] = []
    index = 0
    while index < len(word):
        char = word[index]
        if char.isspace():
            index += 1
            continue
        cluster = char
        index += 1
        if index < len(word) and word[index] == _NUKTA:
            cluster += word[index]
            index += 1
        while index < len(word) and word[index] == _VIRAMA:
            cluster += word[index]
            index += 1
            if index < len(word):
                cluster += word[index]
                index += 1
                if index < len(word) and word[index] == _NUKTA:
                    cluster += word[index]
                    index += 1
        if index < len(word) and word[index] in _MATRAS:
            cluster += word[index]
            index += 1
        if index < len(word) and word[index] in _NASAL_MARKS | {"ः"}:
            cluster += word[index]
            index += 1
        units.append(cluster)
    return tuple(units)


def _homorganic_nasal(next_char: str) -> str:
    if next_char in "कखगघङ":
        return "ŋ"
    if next_char in "चछजझञ":
        return "ɲ"
    if next_char in "टठडढण":
        return "ɳ"
    if next_char in "तथदधन":
        return "n̪"
    if next_char in "पफबभम":
        return "m"
    return ""


def _hindi_ipa(word: str) -> str:
    word = unicodedata.normalize("NFC", word)
    if word in _HI_OVERRIDES:
        return _HI_OVERRIDES[word]

    output: list[str] = []
    index = 0
    while index < len(word):
        char = word[index]
        consonant_key = char
        if index + 1 < len(word) and char + word[index + 1] in _CONSONANTS:
            consonant_key = char + word[index + 1]
            index += 1
        if consonant_key in _CONSONANTS:
            output.append(_CONSONANTS[consonant_key])
            index += 1
            if index < len(word) and word[index] in _MATRAS:
                output.append(_MATRAS[word[index]])
                index += 1
            elif index < len(word) and word[index] == _VIRAMA:
                index += 1
            else:
                output.append("ə")
            continue
        if char in _VOWELS:
            output.append(_VOWELS[char])
            index += 1
            continue
        if char in _NASAL_MARKS:
            next_char = word[index + 1] if index + 1 < len(word) else ""
            nasal = _homorganic_nasal(next_char) if char == "ं" else ""
            if nasal:
                output.append(nasal)
            elif output:
                output[-1] += "̃"
            index += 1
            continue
        if char == "ः":
            output.append("h")
            index += 1
            continue
        if char in ("\u200c", "\u200d", "ऽ"):
            index += 1
            continue
        if char in _MATRAS:
            # A free-standing matra is not a valid grapheme for this G2P path.
            return ""
        index += 1

    # Conservative general rule: delete only the final inherent schwa.
    # Medial schwa exceptions belong in the reviewed Hindi word lexicon above.
    if output and output[-1] == "ə":
        output.pop()
    return ".".join(output)


class PhonemeGenerator:
    """Hindi-only pronunciation metadata with conservative schwa handling."""

    def __init__(self, lexicon: dict[str, str] | None = None) -> None:
        self._lexicon = {
            unicodedata.normalize("NFC", word): ipa
            for word, ipa in _HI_OVERRIDES.items()
        }
        for word, ipa in (lexicon or {}).items():
            self.register_lexicon("hi-IN", {word: ipa})

    def register_lexicon(self, locale: str, entries: dict[str, str]) -> None:
        if locale != "hi-IN":
            raise ValueError("CHITRA pronunciation lexicon केवल hi-IN हिन्दी के लिए है।")
        if not isinstance(entries, dict) or not entries:
            raise ValueError("गैर-खाली हिन्दी उच्चारण शब्दकोश आवश्यक है।")
        for word, ipa in entries.items():
            if not isinstance(word, str) or not word.strip() or not re.fullmatch(r"[\\u0900-\\u097f]+", word.strip()):
                raise ValueError("शब्दकोश में केवल देवनागरी हिन्दी शब्द रखें।")
            if not isinstance(ipa, str) or not ipa.strip():
                raise ValueError("हर हिन्दी शब्द के लिए IPA मान आवश्यक है।")
            self._lexicon[unicodedata.normalize("NFC", word.strip())] = ipa.strip()

    def phonemize(self, text: str, language: str = "hi-IN") -> PhonemeResult:
        if not isinstance(text, str):
            raise TypeError("text must be a string")
        if not text.strip():
            raise ValueError("हिन्दी पाठ खाली नहीं हो सकता।")
        if language != "hi-IN":
            return PhonemeResult(
                language,
                (),
                False,
                (text,),
                ("Only Hindi (hi-IN) pronunciation is active; other languages are not guessed.",),
            )

        words: list[PhonemeWord] = []
        unsupported: list[str] = []
        used_rules = False
        for token in _WORDS.findall(text):
            normalized_token = unicodedata.normalize("NFC", token)
            if not any("\u0900" <= char <= "\u097f" for char in normalized_token):
                words.append(PhonemeWord(token, "hi-IN", "", "unsupported", ()))
                unsupported.append(token)
                continue

            ipa = self._lexicon.get(normalized_token)
            if ipa:
                status = "lexicon"
            else:
                ipa = _hindi_ipa(normalized_token)
                status = "rule_based_conservative"
                used_rules = True

            if ipa:
                words.append(
                    PhonemeWord(token, "hi-IN", ipa, status, _orthographic_units(token))
                )
            else:
                words.append(
                    PhonemeWord(token, "hi-IN", "", "unsupported", _orthographic_units(token))
                )
                unsupported.append(token)

        warnings: list[str] = []
        if used_rules:
            warnings.append(
                "Hindi IPA uses conservative grapheme rules; medial schwa and regional readings need a reviewed lexicon."
            )
        if unsupported:
            if any(not any("\u0900" <= char <= "\u097f" for char in token) for token in unsupported):
                warnings.append("Latin-script tokens were not guessed; enter Hindi in Devanagari.")
            warnings.append("Some Hindi words could not be converted to IPA and need review.")

        return PhonemeResult(
            "hi-IN",
            tuple(words),
            not unsupported,
            tuple(dict.fromkeys(unsupported)),
            tuple(dict.fromkeys(warnings)),
        )
