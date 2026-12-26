# CHITRA Hindi-only Language Frontend

Snapshot: 2026-12-26
Product language: **Hindi only (hi-IN)**
Runtime dependencies: Python standard library only
Synthesis backend/model: **none selected or implemented**

## Product contract

CHITRA is a monolingual Hindi TTS project. Its public request contract accepts Devanagari Hindi only. English text, Hinglish, Romanized Hindi, automatic language routing and every non-Hindi locale are rejected. Borrowed words such as फ़ोन or स्कूल may be used when written in Devanagari and covered by the Hindi pronunciation layer. ASCII/Devanagari digits and a limited, documented set of symbols are normalized into spoken Hindi.

## Active path

~~~text
Hindi Devanagari input
        |
        v
Strict Hindi script gate (hi-IN only)
        |
        v
Unicode NFC / Hindi text normalization
        |
        v
Hindi numbers, dates, time, currency, units, symbols
        |
        v
Hindi sentence segmentation / orthographic akshara units
        |
        v
Hindi word lexicon + grapheme-to-phoneme (G2P)
        |
        v
PreparedHindiRequest
  - normalized Devanagari text
  - Hindi phoneme words
  - rate / pitch / WAV contract
        |
        v
VoiceKit -> future owner-approved local Hindi model
~~~

The active Python VoiceKit calls HindiOnlyFrontend before every provider request. It then passes a PreparedHindiRequest containing normalized Hindi text and a word-level Hindi phone sequence. The frontend does not silently route to another language.

## Implemented source components

- normalization.py: strict script validation, Unicode normalization, Devanagari-digit conversion, Hindi number expansion using lakh/crore groups, ISO dates, clock times, INR amounts, percentages, selected symbols, common Hindi unit abbreviations and sentence segmentation.
- phonemizer.py: Devanagari consonant/vowel/matra/nukta mapping, aspiration, retroflex/dental distinctions, conjunct/akshara extraction, nasalization handling, word-level overrides and a conservative final-schwa rule.
- frontend.py: composes normalization and Hindi G2P.
- contracts.py: VoiceRequest is Hindi-only; PreparedHindiRequest carries normalized text and phoneme words to the model boundary.
- kit.py: every synthesis request is normalized and phonemized before the backend is called. Missing backend, non-Hindi input, mismatched speaker, unverified rights or non-offline provider fails closed.

## Pronunciation limitations

The current G2P is **partial**, not a verified Hindi phonology engine:
- The word lexicon is small and only covers a starter set of common/test words.
- The general rule maps Devanagari graphemes and drops only word-final inherent schwa.
- Medial schwa deletion is lexical and context-sensitive; it is not solved by the fallback rule.
- Nasalization and anusvara assimilation are approximate.
- Stress, dialectal variants, compound words, loanword pronunciation, abbreviations and uncommon conjuncts need more reviewed entries and tests.
- PhonemeResult.complete means every token received a mapping; it does not mean the pronunciation is phonetically verified.

Hindi G2P research identifies orthographic schwa deletion as a central difficulty. CHITRA therefore keeps an explicit lexicon and refuses to claim full G2P coverage until the word-level evaluation set and native-speaker/phonetics review pass.

## Indic ecosystem: what it does and what CHITRA uses

The Indic NLP Library is a general NLP toolkit with text normalization, tokenization, sentence splitting, word segmentation, syllabification, script conversion and transliteration. It is not a TTS acoustic model or vocoder. CHITRA uses it as a public reference for required Hindi-front-end functions, but the active implementation is dependency-free and contains no imported Indic NLP source.

AI4Bharat Indic-TTS is a separate trained TTS project with Hindi among its language offerings. Its paper/repository discuss acoustic models and vocoders, including FastPitch and HiFi-GAN. It is retained as research context only; no Indic-TTS checkpoints or code are integrated into CHITRA. IndicF5 remains retired from active CHITRA use by DEC-011 and is not restored.

## API

~~~python
from chitra_tts import VoiceKit, VoiceRequest

kit = VoiceKit()  # no backend is bundled
prepared = kit.prepare_hindi_text("नमस्ते! आज 26 दिसंबर 2026 है।")
print(prepared.normalized.normalized_text)
print(prepared.phonemes.ipa_text)

# Actual synthesis remains unavailable until an approved local Hindi backend exists.
# kit.synthesize(VoiceRequest("नमस्ते"))
~~~

## Acceptance still required

1. Expand and review the Hindi pronunciation lexicon.
2. Add a tested medial-schwa deletion component with human-checked pronunciation pairs.
3. Improve anusvara/chandrabindu, nukta, conjunct, compound and borrowed-word pronunciation.
4. Add Hindi phonetic coverage cases for every consonant/vowel contrast, numbers, dates, units, punctuation and long sentences.
5. Complete native-speaker and phonetics review.
6. Freeze the exact Hindi phone inventory and tokenizer before training the in-house acoustic model.
7. Validate the same preparation path in the Android client once a real local backend is available.

No English, Hinglish, Romanized Hindi or multilingual support is planned.
