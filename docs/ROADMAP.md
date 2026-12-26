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
# CHITRA Incremental Roadmap — current status

Snapshot: 2026-12-26  
Project: MARK 39 — CHITRA TTS MODEL  
Product: Hindi (hi-IN), Devanagari input only, local/offline inference only.

| Milestone | Scope | Current status | Remaining acceptance gate |
|---|---|---|---|
| M0 | Repository governance, provenance, privacy and CI | IMPLEMENTED | Preserve source history; keep private data and weights out of Git. |
| M1 | Python contracts, Hindi frontend, audio helpers and fake-backend tests | TESTED | Main CI run #85 passed Python 3.10/3.12; user PC passed 133 tests on Python 3.12.10 before latest Rasa-validator changes. Re-run local tests after pulling the latest main. |
| M1.5 | Private local recording intake | IMPLEMENTED / PARTIAL | Prior pilot has four VAD windows totalling about 34.29 seconds from one session; transcript drafts are unverified and do not form a training corpus. |
| M2 | First Hindi-female baseline recipe | RECIPE APPROVED; NOT TRAINED | VITS from random initialization, Coqui TTS 0.22.0 toolkit, gated Rasa Hindi-female neutral corpus. This selects a training route, not an inference backend. |
| M3 | Gated data import and VITS training | BLOCKED | Owner must accept Rasa access terms, authenticate locally, complete pinned import, pass dataset integrity/transcript/rights/split review, install a separate compatible environment, and authorize a run. No checkpoint exists. |
| M4 | Real Hindi synthesis and ASSET-007 identity/quality evaluation | BLOCKED | No concrete inference provider or real generated WAV exists. A future checkpoint needs an approved local/offline adapter and listening/evaluation. |
| M5 | Hindi normalization, pronunciation lexicon and G2P | PARTIAL / CODE-TESTED | Native-speaker review, held-out pronunciation evaluation and expanded lexicon/phonology acceptance remain pending. |
| M6 | Natural pauses, pitch/rate/loudness/emotion and long-form audio | PARTIAL | Prosody metadata planner is tested. Audible controls, breathing sounds and naturalness are not verified without an actual backend. |
| M7 | Native Kotlin/Jetpack Compose Android app and local runtime | BLOCKED | Android source/build is absent. Do not build a fake Generate path. Requires a complete approved model graph and physical-device offline tests. |
| M8 | Adapt baseline to ASSET-007 | BLOCKED | Requires substantially more clean same-speaker recordings from multiple sessions, exact human-verified transcripts, rights and session-disjoint held-out evaluation. |
| M9 | Model packaging, publication and downstream integration | PLANNED | Licence, privacy, provenance, reproducibility, offline inference, listening/quality and owner release gates. |

## Current local machine

Latest owner-provided probe: Windows 11, Python 3.12.10 in `.venv-training`, Intel CPU with 12 logical cores, 31.59 GiB RAM, 169.99 GiB free workspace storage, no `nvidia-smi`/NVIDIA GPU reported, no PyTorch in the current venv, and no CUDA. Python contracts PASS; PyTorch runtime and CUDA training BLOCKED.

The VITS recipe pins `TTS==0.22.0`, which declares Python `>=3.9,<3.12`; use a separate Python 3.10/3.11 `.venv-vits`. Keep `.venv-training` as the Python 3.12 contract/tools environment. CPU training is unbenchmarked and requires explicit `--allow-cpu`; it does not make CUDA readiness PASS.

## Important model boundaries

- The Rasa studio voice is not ASSET-007. Do not claim speaker identity from a Rasa baseline.
- Maya 2 Native is research-only under DEC-018; no acquisition or integration is approved.
- IndicF5 remains retired under DEC-011.
- No model-generated speech, checkpoint or inference backend currently exists.
- MARK 38 VAANI S2S remains a separate project and must not share code, datasets, weights, configs or logs with MARK 39 CHITRA.

Maya is not selected or integrated. The in-house Hindi-female VITS training direction remains unchanged; no third-party weights/source/dependencies were acquired. Acquisition, actual reference conditioning and offline inference require a separate written approval and all acceptance gates in the evaluation report.


## Local VITS backend milestone — 2026-12-26

- [x] Add an explicit local Coqui VITS adapter and model-pack contract.
- [x] Require Hindi hi-IN, Devanagari character input and ASSET-007 identity.
- [x] Verify local model files, sizes and SHA-256 values before model loading.
- [x] Add a local permission declaration template and model-pack manifest creator.
- [x] Add backend contract tests using a fake synthesizer (not real neural inference).
- [ ] Complete the current Python 3.10/3.12 CI run.
- [ ] Install the pinned Coqui runtime with a matching local PyTorch/TorchAudio build.
- [ ] Supply an approved ASSET-007 config/checkpoint and independently evidenced rights.
- [ ] Run offline local Hindi synthesis and review the produced WAV with the owner.
- [ ] Revisit pronunciation lexicon/G2P coverage using reviewed held-out Hindi material.
- [ ] Add pitch, emotion conditioning, natural breath modeling and streaming only after model support and separate validation.
For step-by-step training prerequisites, see [TRAINING_INFRASTRUCTURE.md](TRAINING_INFRASTRUCTURE.md) and [prototype/python/training/README.md](../prototype/python/training/README.md).


## EthioDeploy status-only service — DEC-021

- Source: IMPLEMENTED on a review branch; uses only the Python standard library.
- Local verification: seven HTTP/security tests PASS on Python 3.13.5 (health, status, no synthesis route, rejected POST, HEAD, no request-target echo and port validation).
- Hosted deployment: BLOCKED pending PR review/merge and owner sign-in, GitHub App authorization and project creation in EthioDeploy.
- Explicit boundary: status/health only; no cloud TTS, model load, text/audio upload or user-content storage. The EthioDeploy Free container is not a VITS training or inference host.
