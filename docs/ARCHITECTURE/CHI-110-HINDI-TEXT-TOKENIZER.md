# CHI-110 — Raw Hindi text to caller-configured token IDs

**Base:** main at 25bbf1d7c1cf1c18aef07c8e417f76a400537023.  
**State:** integration wrapper and 15 dependency-free tests added; Python 3.10/3.12 CI pending.

## Pipeline contract

HindiTextTokenizer composes two existing CHITRA components without changing either:
1. TextNormalizer.normalize(text, language="hi-IN") validates Hindi and expands numbers, dates, time, currency, quantities and supported punctuation into spoken Devanagari.
2. HindiCharacterVocabulary.encode(spoken_text) maps every codepoint to the caller's existing IDs.

The wrapper returns an immutable HindiTokenizationResult with spoken normalized text, token IDs, language, number locale, sentence segments and token count. It does not retain the original raw transcript in this result. PAD/BOS/EOS insertion and their IDs are solely controlled by the supplied vocabulary configuration.

## Decoding

decode(token_ids) delegates to the same vocabulary and returns the normalized spoken text. It cannot reconstruct whether the input was originally written with digits, a date, currency formatting, or another written shorthand.

## Error handling

Hindi-script/locale validation and vocabulary coverage errors fail closed. Tokenizer-level exceptions are sanitized and never echo raw transcript text. The wrapper never drops an unknown symbol or inserts a silent UNK token.

## Boundaries

No default vocabulary or token-ID order is defined. Existing normalization, token-ID mapping, phonemizer, language frontend, text encoder, model configuration, batch collator and training scripts are unchanged. No corpus fitting or private dataset/transcript access occurs. The tokenizer is dependency-free; the base package dependencies remain unchanged.
