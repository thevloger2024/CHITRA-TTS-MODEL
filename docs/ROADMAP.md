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
