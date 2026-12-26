# CHITRA Incremental Roadmap — current state

Snapshot: 2026-12-26  
Project: MARK 39 — CHITRA TTS MODEL  
Product contract: Hindi (hi-IN), Devanagari input only, local/offline speech generation only.

| Milestone | Scope | Current state | Exit gate / remaining work |
|---|---|---|---|
| M0 | Repository governance, provenance, privacy rules and CI | IMPLEMENTED | Keep source history, private media and model artifacts separated. |
| M1 | Python contracts, Hindi frontend, utility and fake-backend tests | TESTED | Main CI run #85 passed Python 3.10 and 3.12; owner local run passed 133/133 tests on Python 3.12.10. The test-double temporary-directory warning is being fixed in the follow-up branch. |
| M1.5 | Private local recording intake and transcript template | IMPLEMENTED / PARTIAL | The prior pilot contains four VAD windows totalling about 34.29 seconds from one session. Transcripts remain unverified; this is not a training corpus. |
| M2 | First Hindi-female baseline recipe | APPROVED RECIPE; NOT RUN | VITS from random initialization using Coqui TTS 0.22.0 as the trainer and gated AI4Bharat Rasa Hindi-female neutral data. This is a training recipe, not an inference runtime or a trained checkpoint. |
| M3 | Gated dataset import, integrity checks and VITS training | BLOCKED | Owner must accept the Rasa access terms, authenticate locally, complete the pinned import, verify data/source-speaker rights, obtain a session-safe split and separately authorize the run. No checkpoint exists. |
| M4 | Real Hindi WAV generation and ASSET-007 identity/quality review | BLOCKED | No inference backend is installed or selected. A future checkpoint still needs a local inference adapter, offline cold-start test, Hindi corpus audio and human listening review. |
| M5 | Hindi Devanagari normalization and G2P | PARTIAL / TESTED | Code tests pass; lexicon/phonology coverage, native-speaker review and held-out pronunciation acceptance remain open. English, Hinglish and Romanized Hindi are not active product features. |
| M6 | Natural pauses, pitch/rate/loudness/emotion and long-form robustness | PARTIAL | Deterministic prosody metadata is implemented and tested. Audible modulation, real breathing sounds and quality are unverified until a real backend exists. |
| M7 | Native Kotlin/Jetpack Compose Android tester and offline runtime | BLOCKED | Android source/build is absent; start only after a complete approved local model graph is available. Physical-device acceptance is required on POCO M6 5G. |
| M8 | Adapt the Hindi-female baseline to ASSET-007 | BLOCKED | Requires substantially more clean same-speaker recordings, exact human-verified transcripts, separate sessions/splits and explicit training-use rights. The current short one-session intake is insufficient. |
| M9 | Model packaging, publication and downstream integration | PLANNED | Requires licence, privacy, provenance, reproducibility, listening/quality, offline runtime and owner release approval. |

## Current owner-PC training facts

The latest owner-provided preflight reported Windows 11, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM, 169.99 GiB free workspace storage, no `nvidia-smi`, and no PyTorch in `.venv-training`. Python contracts are ready; PyTorch runtime and CUDA training are blocked.

The current VITS recipe pins `TTS==0.22.0` and must use a separate Python 3.10 or 3.11 environment. Keep the Python 3.12 `.venv-training` for contract tests and preparation tools. The trainer has an explicit `--allow-cpu` switch, but CPU training speed on this computer is unbenchmarked; a CPU PyTorch runtime would not make CUDA readiness pass.

## Training gates

1. Accept the gated AI4Bharat Rasa dataset conditions in the owner's own Hugging Face account. Keep `HF_TOKEN` local; never share it in chat or commit it.
2. Run the pinned importer only after access is granted. Reject partial imports. Keep the Rasa speaker separate from ASSET-007 identity claims.
3. Verify exact human transcripts, audio integrity, source provenance and intended training-use rights. Preserve official test data outside training.
4. Confirm non-empty train/validation/test splits and reproducible hashes. The current ASSET-007 pilot is not enough for scratch training or adaptation.
5. Create a separate Python 3.10/3.11 VITS environment and install a matched CPU or CUDA PyTorch/TorchAudio build. Do not modify the working contract-test environment.
6. Run only after explicit experiment authorization. Record code revision, package versions, device, seed, config, dataset manifest hash and checkpoint hashes.
7. A trained Rasa-baseline checkpoint is not an ASSET-007 voice model. ASSET-007 adaptation and review are separate gates.

## Android delivery sub-gates

- M7-A — Native Kotlin + Jetpack Compose shell with the required Liquid Glass-only UI; no fake audio.
- M7-B — Prove the complete approved model graph, tokenizer/frontend and vocoder are compatible with one offline Android runtime.
- M7-C — Import a versioned local model pack and verify every artifact hash.
- M7-D — Generate real Hindi samples with networking disabled and review the voice.
- M7-E — Test cold start, repeat generation, memory, latency, thermals, battery and long utterances.
- M7-F — Build, lint, install and retain APK evidence. Keep private recordings and model weights out of Git.

Passing M7-A does not imply model portability, inference or physical-device acceptance.

## Research boundary

Maya 2 Native is a documentation/source research comparison only under DEC-018. No Maya code, weights or dependencies are approved for acquisition or integration. IndicF5 remains retired. The active CHITRA inference backend remains None until a separate approved local implementation passes offline inference and human evaluation.
