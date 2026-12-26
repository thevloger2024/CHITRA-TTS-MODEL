# CHITRA Language Frontend — v1 foundation

Snapshot: 2026-12-26  
State: IMPLEMENTED in source; CI verification pending  
Runtime dependencies: Python standard library only  
TTS model/backend: none selected

## Purpose

A model-independent local text stage for the CHITRA pipeline. It does not download model data, call external language APIs, synthesize speech, select a voice or change the fail-closed VoiceKit behavior.

The pipeline is: Unicode text → locale/script routing → number/date/time/currency/symbol normalization → punctuation-preserving sentence segments → optional IPA metadata. Normalized grapheme text and IPA are separate outputs.

## API

    from chitra_tts.language import LanguageFrontend

    result = LanguageFrontend().process("नमस्ते! आज 26 दिसंबर 2026 है।", "hi-IN")
    print(result.normalized.normalized_text)
    print(result.phonemes.ipa_text)
    print(result.phonemes.unsupported_tokens)

TextNormalizer.normalize returns the original and normalized text, resolved language, number locale, sentence segments and warnings. PhonemeGenerator.phonemize returns per-word IPA, method/status and unsupported tokens. register_lexicon(locale, entries) adds explicitly reviewed local English pronunciations.

## Current language matrix

| Locale | Current text handling | Pronunciation stage | Limitation |
|---|---|---|---|
| hi-IN | Devanagari digits, common number expansion, ISO dates, clock times, currency/percent, selected symbols and punctuation | Devanagari IPA starter rules and small common-word override list | Not complete Hindi G2P; schwa deletion, dialects, stress, compounds and lexical exceptions need work |
| en-IN | Indian lakh/crore number grouping, decimals, ISO dates, clock times, currency/percent, symbols | Small starter IPA lexicon | Not full English pronunciation coverage |
| en-US | Western million/billion number grouping, decimals and common formatting | Same starter lexicon | Accent-specific and comprehensive lexicon are not implemented |
| hinglish | Basic Devanagari/Latin script routing | Hindi Devanagari rules plus known English lexicon words | Romanized Hindi spelling/pronunciation is not implemented |
| hi-Latn-IN | Preserves and routes Romanized text | Known dictionary entries only | Hindi transliteration/G2P not implemented |

This is not full multilingual support. Future language packs need locale-specific normalization, pronunciation resources/rules, tests and reviewed evaluation corpora before they can be advertised as supported.

## Number, date and punctuation scope

The v1 rules cover common integers, decimal digits, Indian number groups for hi-IN/en-IN, Western number groups for en-US, ISO YYYY-MM-DD dates, HH:MM clock times, selected currency markers (₹/Rs/INR, $/USD, EUR/€), percentages and selected symbols (&, +, =, @, #). Punctuation is retained as segmentation cues. Ambiguous dates, arbitrary units, URLs, email addresses, mathematical expressions and domain-specific abbreviations need dedicated rules before being expanded.

## Phoneme contract

Hindi IPA is a starter grapheme mapping with a few explicit word overrides. English IPA is dictionary-only. Unknown Latin tokens are marked missing_lexicon and returned in unsupported_tokens; they are not guessed by letter-to-sound shortcuts. Romanized Hindi is not treated as English pronunciation.

IPA is diagnostic metadata only. It must not be passed to a future model unless that model's supported input contract is explicit and tested. The current repository has no approved synthesis backend, therefore this code does not generate WAV/audio.

## Acceptance still required

- Broader Hindi lexicon and tested schwa-deletion/conjunct/nukta/nasalization rules.
- Larger native-reviewed English lexicon and accent profiles.
- Proper Romanized Hindi and robust code-switch segmentation.
- Locale packs and regression data for every additional language requested.
- Native-speaker/phonetics review before marking G2P VERIFIED.
- Backend-specific integration only after a separately approved local TTS candidate documents its accepted text/phoneme input.

The uploaded audio and any private transcript remain local and are not part of this repository change.
