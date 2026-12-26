# CHITRA Language Frontend — v2 language foundation

Snapshot: 2026-12-26  
Implementation state: Python 3.10/3.12 CI passed; native-speaker pronunciation review pending  
Runtime dependencies: Python standard library only  
Active TTS model/backend: none selected

## What this component does

The language frontend prepares speech text and emits diagnostic IPA metadata. It is independent of speaker identity and the TTS model. It does not download models, call online transliteration/pronunciation APIs, generate audio, select a voice or change the fail-closed VoiceKit contract.

Pipeline: Unicode normalization → locale/script routing → supported number/date/time/currency/symbol normalization → punctuation-preserving segments → optional Romanized-Hindi conversion → language-specific grapheme-to-IPA/dictionary lookup → explicit warnings and unsupported-token reporting.

Normalized source text and IPA remain separate. A future model adapter must explicitly declare whether it accepts graphemes, phonemes or another representation; this frontend never pushes IPA into a TTS model automatically.

## API

Text processing and IPA:

    from chitra_tts.language import LanguageFrontend

    result = LanguageFrontend().process("नमस्ते! आज 26 दिसंबर 2026 है।", "hi-IN")
    print(result.normalized.normalized_text)
    print(result.phonemes.ipa_text)
    print(result.phonemes.warnings)

Romanized Hindi transliteration:

    from chitra_tts.language import transliterate_romanized_hindi

    result = transliterate_romanized_hindi("Namaste, aap kaise hain?")
    print(result.transliterated_text)  # नमस्ते, आप कैसे हैं?
    print(result.unsupported_tokens)

Pack registry:

    from chitra_tts.language import LANGUAGE_PACKS, get_language_pack
    print(tuple(LANGUAGE_PACKS))
    print(get_language_pack("bn-IN"))

## Language-pack status

| Locale | Text and routing | Pronunciation path | Limitations |
|---|---|---|---|
| hi-IN | Devanagari digits, Hindi number wording, ISO dates, time, currency, percent, symbols and punctuation | Curated word lexicon + Devanagari IPA rules + final inherent-schwa deletion | Medial schwa is lexicalized only for covered words; unknown words remain conservative |
| hi-Latn-IN | Roman-Hindi detection and Hindi number formatting | Common spelling lexicon + longest-match fallback + Hindi G2P | Roman Hindi has no universal spelling; fallback is approximate |
| hinglish | Devanagari/Latin routing; known Roman-Hindi words convert while known English words remain Latin | Hindi pack + English dictionary | Unknown code-switch tokens are reported; sentence-level language switching is not fully modeled |
| en-IN | Indian grouping (lakh/crore), decimal, ISO date/time and common symbol expansion | Small English IPA dictionary | No complete English G2P, accent model or broad lexicon |
| en-US | Western grouping (million/billion) and common written forms | Starter English IPA dictionary | No complete American English G2P or accent model |
| mr-IN | Explicit Marathi locale routing | Shared Devanagari phone mapping + small Marathi word lexicon | Marathi-specific number verbalization, schwa rules and broad lexicon are incomplete |
| bn-IN | Bengali script detection and text preservation | Starter Bengali script-to-IPA inventory | Bengali lexical schwa, vowel variation and dialect rules are incomplete |
| ta-IN | Tamil script detection and text preservation | Starter Tamil script-to-IPA inventory | Context-sensitive stop voicing, allophones and dialect variants are incomplete |

The Marathi, Bengali and Tamil packs are starter frontend capabilities, not full language coverage or working TTS synthesis. Their locale-specific number/date verbalization is intentionally left unchanged rather than incorrectly borrowing Hindi or English number words.

## Hindi pronunciation accuracy

Hindi has a genuine orthographic-schwa problem: an inherent vowel is written implicitly, but whether it is pronounced depends on word structure, syllables, phonotactics and morphology. A universal "delete every medial schwa" rule is unsafe. The implementation therefore uses:

- An explicit lexicon for high-value frequent words and known medial/final schwa patterns (for example कमल, नमक, लगभग, भारत, नमस्ते, समय, लड़का and पुस्तक).
- Devanagari consonant/vowel/matra mapping, aspirates, common nukta forms, virama/conjunct parsing and nasal marks.
- Final inherent-schwa deletion in the rule-based fallback.
- An explicit warning when an uncovered word is processed by conservative rules; such a result may need a lexicon override.

The lexicon regression set is in `prototype/python/evaluation/language_pronunciation_corpus.json`. It is a development target, not a gold-standard labelled corpus. Its IPA values require independent Hindi-speaker and phonetics review before they can be used as an accuracy benchmark. A full statistical schwa-deletion model needs licensed pronunciation data, train/dev/test separation and measured held-out accuracy; it is not fabricated by this rules module.

## Romanized Hindi and Hinglish

Roman spellings such as "hai/hain", "mai/main", "nahi/nahin" and "pura/poora" vary. The converter first uses explicit common-form mappings, then a longest-match grapheme fallback for regular consonant/vowel sequences.

In Hinglish mode, known Roman-Hindi words convert and recognized English words remain Latin. In explicit Roman-Hindi mode, English words in the local allow-list remain English; ambiguous or unsupported patterns are preserved and returned in `unsupported_tokens`. The general fallback is marked approximate. It does not silently claim a spelling has only one possible reading.

For high-accuracy production transliteration, a separately approved offline model/lexicon could be evaluated later. AI4Bharat IndicXlit documents 21 Indic-language transliteration support, but it is not bundled or called by CHITRA here; no hosted service or model download has been introduced.

## English pronunciation

English IPA comes from a small explicit local dictionary. Unknown words are returned as `missing_lexicon`; the frontend does not invent pronunciation by reading letters as if they were phonemes. `register_lexicon(locale, entries)` adds reviewed local IPA entries in memory. Accent labels are routing hints only; the same small dictionary is not a full en-IN/en-US pronunciation system.

## Number and punctuation rules

The Hindi/English v1 normalizer supports common integers, decimals, Indian grouping for hi-IN/en-IN, Western grouping for en-US, ISO YYYY-MM-DD dates, HH:MM times, selected currencies (₹/Rs/INR, $/USD, EUR/€), percentages and selected symbols (&, +, =, @, #). Punctuation is retained as a boundary cue. Arbitrary units, ambiguous date formats, URLs, email addresses, mathematical expressions and locale-specific Marathi/Bengali/Tamil number wording are not expanded yet.

## Testing

Run from `prototype/python`:

    python -m compileall -q chitra_tts tests
    python -m unittest discover -s tests -v

The added regression cases cover Hindi lexical schwa, conjuncts/nukta/nasalization, Romanized Hindi, mixed English tokens, Bengali/Tamil starter mappings, Marathi lexicon and safe unsupported-token handling. Passing unit tests does not replace native-speaker review or real TTS listening.

## Research references

- Arora, Gessler & Schneider (2020), *Supervised Grapheme-to-Phoneme Conversion of Orthographic Schwas in Hindi and Punjabi*, ACL Anthology: https://aclanthology.org/2020.acl-main.696/
- Parlikar et al. (2016), *The Festvox Indic Frontend for Grapheme-to-Phoneme Conversion*: https://www.cs.cmu.edu/~awb/papers/LREC16_parlikar.pdf
- Narasimhan, Sproat & Kiraz (2004), *Schwa-deletion in Hindi Text-to-Speech Synthesis*, Max Planck publication record: https://www.mpi.nl/publications/item59025/schwa-deletion-hindi-text-speech-synthesis
- AI4Bharat, *IndicXlit* (Indic-language transliteration research): https://github.com/AI4Bharat/IndicXlit

These references inform future evaluation and are not imported runtime dependencies.

## Boundaries and acceptance gates

- Native Hindi review must check schwa, conjunct, nukta, nasalization, loanwords and regional variation.
- Romanized Hindi needs a held-out benchmark of common spellings, ambiguous tokens and code-switching.
- Bengali/Tamil/Marathi packs need native-speaker review and language-specific pronunciation corpora.
- English needs a larger licensed lexicon and accent evaluation.
- IPA must be mapped to the accepted input contract of a future approved TTS model before integration.
- No WAV, voice sample, private transcript, embedding, model weight or TTS provider is part of this frontend.
