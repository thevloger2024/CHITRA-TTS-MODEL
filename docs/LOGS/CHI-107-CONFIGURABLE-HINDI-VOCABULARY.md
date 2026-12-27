# CHI-107 — Configurable Hindi character vocabulary implementation log

Date: 2026-12-27  
Contributor: C3 — CHITRA repository coordinator  
Base: 26acad1507ea5774e0975d7ff20033580da8deff  
Branch: feat/chi107-configurable-hindi-vocabulary-20261227

## Implementation

- Added an immutable caller-configured Hindi character vocabulary.
- Required caller-supplied ordered symbols plus distinct explicit PAD/BOS/EOS token strings; every reserved token must appear exactly once.
- Derived IDs only from the caller's sequence order. The object freezes its symbols as a tuple and exposes a read-only token-to-ID mapping.
- Added NFC-normalizing character-level encode/decode with optional BOS/EOS and default special-token skipping.
- Unknown/out-of-inventory input fails closed with position and Unicode code-point diagnostics only; raw transcript text is not echoed.
- No changes were made to Hindi normalization, inventory, phonemizer, text encoder, model config, tokenizer validation or base dependencies.

## Local validation

- python -m unittest discover -s tests -p test_hindi_token_ids.py -v: 14 tests passed on the local Python 3.13.5 runtime.
- Tests cover ordered IDs, immutability, NFC, reserved-token membership, boundaries, diagnostics, invalid input and decode IDs.
- CI on Python 3.10 and 3.12 is pending.

## Safety / scope

- Dependency-free; no PyTorch or TorchAudio dependency.
- No dataset, private transcript, recording, credential, model weights or checkpoint was read or committed.
- No training, inference, speech generation, GPU/cloud use or release action occurred.
- The feature does not freeze the final Hindi vocabulary or tokenizer IDs and does not integrate the values into model config.
- MARK 37 JARVIS, MARK 38 VAANI, CHI-104 batching, CHI-106 acoustic frontend and C2 CHI-097 reserved paths are untouched.
