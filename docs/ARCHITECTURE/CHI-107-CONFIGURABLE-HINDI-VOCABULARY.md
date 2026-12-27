# CHI-107 — Configurable Hindi character vocabulary and token-ID bridge

**Status:** Implementation draft; caller-owned vocabulary only  
**Base:** main at 26acad1507ea5774e0975d7ff20033580da8deff  
**Branch:** feat/chi107-configurable-hindi-vocabulary-20261227

## Purpose

Add a dependency-free bridge between already-normalized/spoken Hindi Devanagari text and integer token IDs. The caller supplies the complete ordered symbol list and explicit PAD, BOS and EOS token strings. No canonical vocabulary or final model token IDs are selected by this component.

## Contract

- Construct an immutable HindiCharacterVocabulary from a caller-provided ordered sequence.
- The sequence must contain at least one ordinary symbol from the current CHITRA Hindi training inventory and each explicit PAD/BOS/EOS string exactly once.
- PAD, BOS and EOS identities must be distinct and must not collide with ordinary Hindi inventory symbols.
- Each ordinary entry is NFC-normalized and must remain one Unicode code point present in HINDI_TRAINING_CHARACTERS. Duplicate entries after NFC normalization are rejected.
- IDs are the zero-based positions in the caller's exact ordered sequence. The bridge does not reserve fixed numeric IDs or reorder entries.
- Optional add_bos and add_eos flags control boundary IDs on encode. Decode skips PAD/BOS/EOS by default; callers can request literal special-token strings.
- Encode applies NFC normalization only, then maps each Unicode code point exactly. It performs no number expansion, normalization of spoken words, transliteration, phonemization, token merging or fallback substitution.
- Unknown or out-of-vocabulary symbols raise UnknownHindiSymbolError with only the normalized code-point position and U+XXXX identifier. Raw input text and offending characters are not included in the diagnostic.
- There is no UNK token path. Missing symbols fail closed and cannot be silently dropped.

## Unicode notes

The vocabulary is character-level, not grapheme-cluster-level. A Devanagari visual unit may consist of multiple code points. The supplied sequence must list each normalized code point separately. Some precomposed nukta forms normalize under NFC to a base consonant followed by a nukta code point; those are represented by separate entries after normalization, not as a multi-codepoint vocabulary item.

## Boundaries and non-goals

This feature does not modify the existing Hindi normalizer, phonemizer, inventory, Coqui tokenizer checks, text encoder or model config. It does not select the final Hindi vocabulary or freeze embedding IDs. It does not fit a vocabulary from training text, open Rasa/ASSET-007 data, or load transcripts. No private text, credentials, weights, checkpoints or audio are added.

The caller must pass already-prepared Hindi text from the existing upstream pipeline. The existing Hindi-only hi-IN / Devanagari input contract remains unchanged.

## Validation

The standard-library tests cover ordered ID assignment, immutable mappings, Unicode NFC round trips, optional BOS/EOS flags, special-token skipping, invalid/missing/colliding symbols, code-point-only unknown diagnostics, invalid IDs and empty text. Python 3.10/3.12 CI installs the base project without dependencies and runs this focused test module.

This contract does not prove pronunciation coverage, model compatibility, training readiness, speech generation or release readiness.
