# CHI-079 — Coqui Hindi VITS tokenizer preflight

**Project:** MARK 39 — CHITRA TTS MODEL  
**Status:** Source implemented in the feature branch; fresh PR CI pending.  
**Scope:** A fail-closed training-input safeguard for the pinned Coqui TTS 0.22.0 character tokenizer.

## Purpose

Coqui TTS 0.22.0's grapheme tokenizer can discard out-of-vocabulary (OOV) symbols and record them in `not_found_characters`. Its encoder also prints the full input string when it encounters an OOV symbol. If not intercepted, a training transcript could be silently shortened and private corpus text could be printed in logs.

CHI-079 prevents those conditions before VITS model construction. It does not change the model architecture, language scope, speaker, dataset decision or training recipe.

## Input and output contract

Inputs are:
- The configured Coqui `TTSTokenizer` instance.
- A mapping with non-empty `train`, `validation` and `test` text iterables.
- The frozen fixed VITS smoke-sentence set.
- The expected CHITRA Hindi grapheme inventory and required special tokens: pad, EOS, BOS and blank.

A passing report contains only counts: records per split, smoke-prompt count, vocabulary size, blank-enabled state, validated token-ID count and OOV count (zero). It never contains source transcript text.

A failure reports the split/line or smoke line and Unicode code points for OOV/invalid vocabulary symbols. Coqui stdout/stderr is captured and discarded; third-party exception text is redacted.

## Validation performed

1. Verify that the tokenizer exposes an inspectable list vocabulary and character-to-ID mapping.
2. Verify vocabulary symbols are valid and unique.
3. Require an exact match between the configured Hindi character inventory plus required special tokens and the actual vocabulary. Extra Latin/foreign symbols are rejected.
4. Verify every required symbol maps to its correct in-range token ID.
5. Require grapheme input, no unreviewed text cleaner, explicit blank configuration and a valid blank ID when blank insertion is enabled.
6. Tokenize every line in train, validation and held-out test, as well as every fixed smoke sentence.
7. Detect any `not_found_characters`, empty token sequence, invalid/out-of-range token ID or unexpected encoded length.
8. Suppress Coqui's OOV print output and redact third-party exception messages.
9. Repeat the same checks against the tokenizer generated from the actual `VitsConfig`; require the direct and config-derived reports to match.
10. Set the VITS model's `num_chars` from the validated tokenizer vocabulary size rather than relying on the library default.

## Integration

The training entrypoint calls the dataset integrity/text gates first, checks the installed Coqui distribution is exactly `TTS==0.22.0`, and validates the tokenizer before importing training-only audio/model objects. The model/output directory is not created until all preflight gates pass.

After the approved Rasa corpus has been imported and validated locally and the separate Python 3.10/3.11 Coqui environment is installed, run this non-training check from `prototype/python`:

~~~powershell
.\.venv-vits\Scripts\python.exe scripts/train_hindi_female_vits.py --dataset-dir private_voice/rasa_hindi_female --validate-tokenizer-only
~~~

The command still requires the owner-approved local dataset and pinned Coqui package. It exits before trainer dataset loading, model construction and training.

## Files

- `prototype/python/chitra_tts/tokenizer_validation.py` — vocabulary and text/token validation.
- `prototype/python/tests/test_tokenizer_validation.py` — Coqui-compatible fake tokenizer regression tests.
- `prototype/python/scripts/train_hindi_female_vits.py` — preflight integration, validation-only option and vocabulary-size binding.
- `prototype/python/training/README.md` and `docs/VOICE/HINDI_FEMALE_MODEL_TRAINING.md` — owner instructions.
- `docs/REGISTRIES/DEVELOPMENT_TASK_OWNERSHIP.md` — task ownership and handoff.
- Related requirements, dependency/model registries, project tree, roadmap, status and append-only logs.

## Dependencies and tests

No new package, model weights, pretrained checkpoint, cloud endpoint, downloader, private dataset, token or generated audio is added. The helper uses the existing Coqui 0.22.0 tokenizer contract and Python standard-library facilities.

The new tests use a fake Coqui-compatible tokenizer to cover OOVs in training and held-out data, smoke prompts, output suppression/redaction, missing/empty inputs, exact vocabulary and special-token validation, duplicate/unexpected symbols, blank IDs and token-ID bounds. They do not install Coqui, access gated Rasa audio or prove a real model run. The fresh branch's Python 3.10/3.12 CI result must be recorded separately after it completes.

## Limits and preserved gates

- A successful tokenizer preflight means only that the configured vocabulary does not lose these input symbols.
- It does not establish native-speaker pronunciation accuracy, acoustic learning, naturalness, speaker identity, model training, checkpoint creation or real speech synthesis.
- Rasa remains a separate female-neutral baseline speaker, not ASSET-007.
- Gated corpus access, source-speaker/data rights, a compatible training environment and explicit training authorization remain required.
- No MARK 37 JARVIS or MARK 38 VAANI repository is changed.
