# MARK 38 — CHITRA TTS MODEL

An independent, local-first text-to-speech research and engineering project. CHITRA is being developed in small, reviewable milestones; the first target is natural Hindi synthesis with a verifiable speaker-reference path and a later offline Android feasibility evaluation.

**Repository:** https://github.com/thevloger2024/CHITRA-TTS-MODEL  
**Primary source research:** MARK 37 — JARVIS, `docs/TTS_RESEARCH_2026`  
**Snapshot:** 2026-12-26

## Current truthful status

- PR #4 is merged to `main` at `f677965506e1434fd7b5c45ab52b17c6e18278b9`. Main CI run 51915616345: compile PASS and 44/44 unit tests PASS on Python 3.10 and 3.12.

- The JARVIS Hindi/offline TTS research pack is being carried forward with its source provenance.
- AI4Bharat IndicF5 is the first proof-of-concept candidate, not a final production selection.
- The local reference-conditioned Python adapter is prototype code; it is not a model trained by CHITRA.
- No new model has been trained or fine-tuned; no real CHITRA/ASSET-007 synthesis result or Android inference has been verified.
- A minimal Windows test GUI, root-level PowerShell setup/start entrypoints, private-reference preparation helper, Hindi corpus runner and WAV diagnostics are implemented. The reference transcript is tied to a source/crop SHA-256 fingerprint, and pinned model files are hash-verified before loading. The first real IndicF5 inference and ASSET-007 listening review are still pending.
- Hindi is the initial prototype scope. English and Hinglish are not claimed as working in this prototype.
- Model weights, private voice recordings, exact private reference transcripts, generated voice samples, unlock keys and credentials do not belong in this public repository.

## Non-negotiable engineering rules

1. Runtime synthesis must be local/offline. No hosted TTS API, cloud inference, telemetry or silent cloud fallback.
2. Keep the original reference immutable. Work only with separately verified local copies.
3. A speaker-reference recording is not a trained TTS model. Reference conditioning, speaker adaptation/fine-tuning and training from scratch must never be conflated.
4. The backend must fail closed when the selected voice, model, local runtime, rights or reference material is unavailable. Never substitute Android system TTS or a different speaker.
5. Pin model/runtime revisions and verify code, weights, dataset and speaker permissions separately before use or redistribution.
6. Work in small milestones; preserve completed work; update the plan, registries, changelog, audit and test history in the same change.
7. A research note, CI pass, adapter interface or model card is not evidence of real synthesis or Android readiness.

## Start here

- [Project rules](PROJECT_RULES.md)
- [Agent instructions](AGENTS.md)
- [Project plan](docs/MASTER_PLAN.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Requirements](docs/REQUIREMENTS.md)
- [Roadmap](docs/ROADMAP.md)
- [Documentation index](docs/INDEX.md)
- [Current model-candidate reassessment](docs/RESEARCH/CURRENT_MODEL_REASSESSMENT_2026-12-26.md)
- [Frozen Hindi evaluation corpus](prototype/python/evaluation/hindi_baseline_corpus.json)
- [Imported JARVIS research pack](docs/RESEARCH/JARVIS_TTS_RESEARCH_2026/README.md)
- [ASSET-007 status reconciliation](docs/VOICE/ASSET-007_STATUS_RECONCILIATION.md)
- [Windows tester quick start](docs/WINDOWS_TESTER_QUICKSTART.md)
- [Owner testing runbook](docs/TESTING_RUNBOOK.md)
- [Private listening review template](docs/TESTING_LISTENING_REVIEW_TEMPLATE.md)
- [Prototype Python guide and Windows test GUI](prototype/python/README.md)

## Development principle

Build, run and verify one small capability at a time. The first milestone is to preserve research provenance, establish reproducible source/tests and verify the adapter's safety contracts. Model downloads are one-time artifact acquisition only; inference must then be testable with networking disabled. Publish any approved CHITRA model artifact to Hugging Face only after its tests, provenance, licensing, privacy and release gates pass.

## Native Android tester handoff
- Complete Android architecture: docs/ARCHITECTURE.md.
- One-shot native Android build/integration prompt: docs/GOOGLE_AI_STUDIO_MASTER_PROMPT.md.
- The Android app and Android model runtime are not yet implemented in this repository. This documentation handoff does not claim an APK or offline mobile inference.
- Mandatory design: Liquid Glass only. Mandatory runtime: local/offline, ASSET-007 only, no cloud speech or voice substitution.
