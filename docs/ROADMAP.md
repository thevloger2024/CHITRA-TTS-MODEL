# CHITRA Incremental Roadmap

| Milestone | Scope | Exit gate | Current state |
|---|---|---|---|
| M0 | Repository bootstrap, imported research, governance, registries and CI | Clean tree, provenance and privacy boundary | IMPLEMENTED |
| M1 | Python contracts, local utility and fake-backend tests | Compile and unit tests pass in supported matrix | TESTED on main; GitHub Actions run #85 passed Python 3.10 and 3.12 |
| M2 | Select a new local model candidate | Separate owner-approved decision, licences, speaker rights, Hindi fit and offline feasibility | VITS Hindi-female training path selected by DEC-019; no trained checkpoint/runtime |
| M3 | Import gated Hindi-female Rasa audio and train VITS from scratch | Full licensed import, separate train/val/test, reproducible checkpoint | BLOCKED until owner accepts HF conditions and authenticates; trainer prepared |
| M4 | ASSET-007 identity and Hindi speech-quality review | Frozen corpus, blind listening and separate speaker-similarity review | BLOCKED; no real synthesis samples |
| M5 | Hindi normalization, Devanagari text processing and Hindi G2P | Frozen Hindi pronunciation corpus, native-speaker review and held-out acceptance | PARTIAL IMPLEMENTATION; frontend CI passes, phonetic coverage and human quality review remain pending |
| M6 | Long-form robustness, cancellation, audio diagnostics and prosody | Metadata planner tests pass; after backend approval, real audio quality/error budget passes | PARTIAL IMPLEMENTATION; deterministic pause/emotion/intonation planning added; audible quality remains BLOCKED |
| M7 | Native Kotlin/Compose Android app and on-device local model runtime | Approved complete graph synthesizes with ASSET-007 in airplane mode on POCO M6 5G | BLOCKED pending M2–M4; Android source absent |
| M8 | Adapt the Hindi-female baseline to ASSET-007 | More same-speaker clean audio, verified transcripts, rights and held-out identity review | BLOCKED; current 36.6-second reference is insufficient |
| M9 | Model packaging, Hugging Face publication and downstream integration | Licence/security/provenance/release approval | PLANNED |

Milestones are intentionally small. Do not skip a gate because a later phase is attractive. The repository must not install, download or invoke a model until M2 is approved.

## Android delivery sub-gates
- M7-A — Native app foundation: Kotlin + Jetpack Compose, Liquid Glass-only UI, local file picker, text entry, local history and diagnostics. No speech is claimed.
- M7-B — Model portability: prove the complete future approved model graph, tokenizer/frontend, reference conditioning and decoder/vocoder can run under one Android runtime.
- M7-C — Local asset lifecycle: import a future approved versioned model pack; verify revision, files, sizes and SHA-256; bind the exact transcript to the source/crop fingerprint.
- M7-D — Real inference: run Hindi samples and the frozen corpus on device with network disabled; review the voice.
- M7-E — Device acceptance: cold start, repeat generation, resource release, memory, latency, thermals, battery and longer utterances.
- M7-F — Test APK: build, lint, install and capture logs/evidence. Keep weights and private voice artifacts out of Git.

Passing M7-A does not imply M7-B through M7-F passed. The app must never play another voice when the engine is blocked.

## M1.5 — Private voice dataset preparation
- State: IMPLEMENTED / TESTED locally for preparation; annotation and training BLOCKED.
- Scope: convert VAD clips to 24 kHz mono PCM-16, emit a private manifest and human transcript template, and validate local files.
- Exit gates still open: exact transcripts, broader permission-cleared recordings, session-aware split, speaker-rights review and approved offline model selection.
## 2026-12-26 — M5 language frontend progress

M5 has moved from PLANNED to PARTIAL IMPLEMENTATION. Dependency-free code now covers the first normalization and routing foundation plus test scaffolding. The acceptance gate is not yet passed: full Hindi schwa/lexicon coverage, English lexicon breadth, Romanized Hindi and additional locale packs still require work and reviewed evaluation data. No synthesis backend is selected or connected.

## 2026-12-26 — Language frontend CI result

The initial M5 frontend batch is TESTED at the code/unit-test level: GitHub Actions run #28 passed compileall and 54/54 tests on Python 3.10 and 3.12. M5 remains PARTIAL IMPLEMENTATION because complete G2P, broader lexicons, Romanized Hindi, additional languages and native-speaker review have not passed their acceptance gates.
## Hindi-only scope change — 2026-12-26

The product target is strictly Hindi (hi-IN); the previous v1 English, Hinglish, Romanized-Hindi and locale-routing experiments are no longer part of the active product contract. M5 now focuses only on Devanagari Hindi normalization, lexicon, akshara/phoneme mapping, schwa deletion and Hindi-native review.

The owner approved an in-house Hindi-only model design. This does not mean the acoustic model or vocoder exists. Next gates are to expand/verify the Hindi G2P, curate a much larger permission-cleared Hindi corpus, freeze the phone inventory and design an original acoustic model/vocoder. Actual training remains BLOCKED until data sufficiency and ASSET-007 training-use rights are evidenced. No imported checkpoint or multilingual fallback is allowed.


## 2026-12-26 — Additional foundation milestones

- Language frontend v2: IMPLEMENTED and tested in the Python 3.10/3.12 CI matrix on the feature revision; pronunciation coverage remains partial and native-speaker evaluation is pending.
- Training host preflight: IMPLEMENTED and tested in the Python 3.10/3.12 CI matrix; actual owner-computer inventory, model/runtime approval and training remain BLOCKED.

## 2026-12-26 — Natural voice prosody foundation

M6 now includes a dependency-free prosody settings contract and deterministic sentence-level metadata planner. Focused tests cover pauses, intonation, emotion overrides, loudness/rate/pitch metadata, Windows CRLF handling and optional breath markers. Actual audio modulation, breath sounds, model support and human-like quality remain blocked until an approved local backend is selected and evaluated.

## 2026-12-26 — M5 scope correction: Hindi-only

The current active M5 language target is Hindi (hi-IN), Devanagari input only. Romanized Hindi, Hinglish, English, Marathi, Bengali and Tamil are deferred because their previous starter implementations did not meet a reliable pronunciation-quality bar. Earlier v2 expansion notes are historical. Next acceptance work is Hindi native-speaker review, a reviewed held-out corpus, error/coverage measurement and fresh CI for the Hindi-only code. Devanagari script alone cannot distinguish Hindi from other languages using that script. No synthesis backend is active.
## 2026-12-26 — Inference orchestration foundation

Added the model-neutral inference contract beneath M1: validated text/control requests; complete PCM-16 WAV validation; synthesis/audio-duration/real-time-factor metrics; optional ordered raw-PCM streaming with first-audio latency timing; bounded chunk validation; and local runtime load/unload/stop hooks. Streaming never falls back to complete generation, and local readiness requires a checksum-attested offline runtime.

State: source implemented; CI pending. M1's new tests must pass on Python 3.10 and 3.12. M2 remains BLOCKED because no replacement model is approved; M3 remains BLOCKED because no real local inference backend or playable Hindi WAV exists. Do not report latency targets, real generation or streaming as verified from fake-provider tests.


## 2026-12-26 — Inference engine contract CI result

GitHub Actions run #59 passed compilation and the full dependency-free test suite for Python 3.10 and 3.12. The model-neutral inference contract is TESTED. M2 model selection and M3 real local inference remain BLOCKED; no speech-generation, Android, speaker-identity or hardware latency claims are made.

## 2026-12-26 — DEC-018 Maya 2 Native research-only screen

The owner approved a public-source evaluation only. The report confirms Hindi support and a reference-audio + exact-transcript cloning interface, while identifying blockers around Linux/CUDA hardware, artifact pinning, training-data provenance, ASSET-007 permission re-check and several Natural Voice controls not exposed by the documented API.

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
