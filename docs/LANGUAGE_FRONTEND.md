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

## Acceptance gates

- Native Hindi reviewers must check schwa, conjunct, nukta, nasalization, loanwords and regional variation.
- Freeze a reviewed Hindi pronunciation corpus with reference readings and held-out examples.
- Measure word-level pronunciation error and coverage separately for lexicon and fallback paths.
- Do not claim complete Hindi G2P until the documented human-review and held-out evaluation gates pass.
- Approve a TTS model/backend separately; verify its actual input contract before any IPA integration.
