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
# CHITRA Hindi Language Frontend

Snapshot: 2026-12-26  
Active language: **Hindi (India), hi-IN**  
Accepted input script: **Devanagari**  
Runtime dependencies: Python standard library only  
Active TTS model/backend: none selected

## Scope

CHITRA's active language frontend is Hindi-only. This is a deliberate scope reduction to concentrate testing and pronunciation work on Hindi rather than exposing incomplete language packs.

The following are deferred and are not supported by the active frontend:
- Romanized Hindi / Latin-script Hindi
- Hinglish and code-switched Hindi-English
- English (en-IN / en-US)
- Marathi, Bengali and Tamil

The previous English starter dictionary covered only a limited set of words, and Romanized-Hindi fallback transliteration was approximate. Those paths could mispronounce unfamiliar words or mixed-language text. They have been removed from the active registry. They may be reconsidered after the Hindi baseline has native-speaker review and a separate owner-approved language-quality gate.

## What is implemented

The local Python component performs:
1. Unicode NFC normalization and Devanagari digit conversion.
2. Hindi number wording, common decimals and percentages.
3. ISO date and clock-time wording.
4. Common currency markers (rupees, dollars and euros) expressed in Hindi.
5. Selected symbols and punctuation-preserving sentence segmentation.
6. Hindi word-to-IPA metadata using a curated lexicon and conservative Devanagari grapheme rules.
7. Explicit reporting of Latin-script words encountered inside Hindi text; these tokens are not guessed or sent through an English dictionary.

Example:

~~~python
from chitra_tts import VoiceKit, VoiceRequest

kit = VoiceKit()  # no backend is bundled
prepared = kit.prepare_hindi_text("नमस्ते! आज 26 दिसंबर 2026 है।")
print(prepared.normalized.normalized_text)
print(prepared.phonemes.ipa_text)

# Actual synthesis remains unavailable until an approved local Hindi backend exists.
# kit.synthesize(VoiceRequest("नमस्ते"))
~~~
    from chitra_tts.language import LanguageFrontend

    result = LanguageFrontend().process("नमस्ते! आज 26 दिसंबर 2026 है।", "hi-IN")
    print(result.normalized.normalized_text)
    print(result.phonemes.ipa_text)
    print(result.phonemes.warnings)

TextNormalizer.normalize accepts auto or hi-IN. Auto detection selects Hindi when Devanagari text is present and uses Hindi as the default for numeric-only input. Other alphabetic scripts and Latin-only text are rejected with an explicit error. The active pack registry contains only hi-IN. Devanagari is shared by other languages, so language identity must not be inferred from script alone.

## Hindi pronunciation and known limits

Hindi's inherent-schwa behavior is context-sensitive. A universal rule that deletes every medial schwa would be unsafe. Current source therefore uses:
- A curated word lexicon for common medial/final-schwa, conjunct, nukta and nasalization examples.
- Devanagari vowel, matra, consonant, aspiration, virama and nasal-mark mappings.
- Final inherent-schwa deletion in the conservative fallback.
- Warnings when a word uses fallback rules, because medial schwa and regional readings may require a reviewed word-specific entry.

The text-only corpus at prototype/python/evaluation/language_pronunciation_corpus.json is a development regression seed, not a native-reviewed gold standard. Its IPA targets need independent Hindi-speaker and phonetics review before accuracy claims are made.

## Testing

Run from prototype/python:

    python -m compileall -q chitra_tts tests
    python -m unittest discover -s tests -v

Unit tests validate deterministic normalization, known Hindi lexicon cases, conservative fallback warnings, unsupported-token handling and the Hindi-only language registry. Passing code tests does not establish native-speaker pronunciation quality, model compatibility or generated-speech quality.

## Architecture boundary

- Normalized Hindi text and IPA metadata are returned separately.
- IPA is diagnostic only; it is not passed to VoiceKit or any future model automatically.
- The frontend uses no hosted service, API, runtime download or third-party package.
- There is no active TTS backend, so this component does not synthesize audio.

## Research references

- Arora, Gessler & Schneider (2020), *Supervised Grapheme-to-Phoneme Conversion of Orthographic Schwas in Hindi and Punjabi*, ACL Anthology: https://aclanthology.org/2020.acl-main.696/
- Parlikar et al. (2016), *The Festvox Indic Frontend for Grapheme-to-Phoneme Conversion*: https://www.cs.cmu.edu/~awb/papers/LREC16_parlikar.pdf
- Narasimhan, Sproat & Kiraz (2004), *Schwa-deletion in Hindi Text-to-Speech Synthesis*, Max Planck publication record: https://www.mpi.nl/publications/item59025/schwa-deletion-hindi-text-speech-synthesis

These references inform future Hindi evaluation; they are not imported runtime dependencies.

1. Expand and review the Hindi pronunciation lexicon.
2. Add a tested medial-schwa deletion component with human-checked pronunciation pairs.
3. Improve anusvara/chandrabindu, nukta, conjunct, compound and borrowed-word pronunciation.
4. Add Hindi phonetic coverage cases for every consonant/vowel contrast, numbers, dates, units, punctuation and long sentences.
5. Complete native-speaker and phonetics review.
6. Freeze the exact Hindi phone inventory and tokenizer before training the in-house acoustic model.
7. Validate the same preparation path in the Android client once a real local backend is available.

No English, Hinglish, Romanized Hindi or multilingual support is planned.
## Acceptance gates

- Native Hindi reviewers must check schwa, conjunct, nukta, nasalization, loanwords and regional variation.
- Freeze a reviewed Hindi pronunciation corpus with reference readings and held-out examples.
- Measure word-level pronunciation error and coverage separately for lexicon and fallback paths.
- Do not claim complete Hindi G2P until the documented human-review and held-out evaluation gates pass.
- Approve a TTS model/backend separately; verify its actual input contract before any IPA integration.


## Numeric and INR speech-normalization improvement

The frontend preserves leading zeroes in integer tokens by reading those digits individually (for example, `007` becomes `शून्य शून्य सात`). Ordinary quantities and years keep Hindi number-grouping behavior.

INR values with up to two fractional digits are spoken as rupees and paise (for example, `₹12.50` becomes `बारह रुपये पचास पैसे`). Values with more than two fractional digits keep every decimal digit spoken; the normalizer does not round or silently discard precision. Negative INR values retain exactly one negative marker, including the greater-than-two-digit precision path; regressions cover `₹-1.234` and `₹-0.005`.
INR values with up to two fractional digits are spoken as rupees and paise (for example, `₹12.50` becomes `बारह रुपये पचास पैसे`). Values with more than two fractional digits keep every decimal digit spoken; the normalizer does not round or silently discard precision. Negative INR values retain exactly one negative marker, including the greater-than-two-digit precision path.
INR values with up to two fractional digits are spoken as rupees and paise (for example, `₹12.50` becomes `बारह रुपये पचास पैसे`). Values with more than two fractional digits keep every decimal digit spoken; the normalizer does not round or silently discard precision. Negative INR values retain exactly one negative marker, including the greater-than-two-digit precision path (regressions: `₹-1.234` and `₹-0.005`).

These transformations improve text preparation only. They do not establish acoustic model quality or native-speaker pronunciation accuracy.

## Negative INR precision — 2026-12-26

For currency values with more than two fractional digits, all decimal digits remain spoken without rounding. Negative values receive exactly one negative marker, including extended-precision values such as `₹-1.234` and `₹-0.005`. This behavior is covered by regression tests and merged in PR #72. It is a deterministic text-normalization change, not an acoustic model change.
