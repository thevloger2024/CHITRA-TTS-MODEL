# CHITRA Incremental Roadmap

| Milestone | Scope | Exit gate | Current state |
|---|---|---|---|
| M0 | Repository bootstrap, imported research, governance, registries and CI | Clean tree, provenance and privacy boundary | IMPLEMENTED |
| M1 | Python contracts, local utility and fake-backend tests | Compile and unit tests pass in supported matrix | TESTED on prior main; this removal batch requires fresh CI |
| M2 | Select a new local model candidate | Separate owner-approved decision, licences, speaker rights, Hindi fit and offline feasibility | BLOCKED; no active candidate; IndicF5 retired |
| M3 | Controlled artifact acquisition and first offline Hindi inference | Valid local WAV generated with network disabled | BLOCKED until M2 approval |
| M4 | ASSET-007 identity and Hindi speech-quality review | Frozen corpus, blind listening and separate speaker-similarity review | BLOCKED; no real synthesis samples |
| M5 | Hindi normalization, G2P and lexicon | Frozen pronunciation suite passes | PLANNED |
| M6 | Long-form robustness, cancellation and audio diagnostics | Reliability and quality error budget passes | PLANNED; generic WAV diagnostics implemented |
| M7 | Native Kotlin/Compose Android app and on-device local model runtime | Approved complete graph synthesizes with ASSET-007 in airplane mode on POCO M6 5G | BLOCKED pending M2–M4; Android source absent |
| M8 | Optional speaker adaptation/custom training | Authorized data and held-out improvement proven | PLANNED; not started |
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

## 2026-12-26 — M5 language frontend progress

M5 has moved from PLANNED to PARTIAL IMPLEMENTATION. Dependency-free code now covers the first normalization and routing foundation plus test scaffolding. The acceptance gate is not yet passed: full Hindi schwa/lexicon coverage, English lexicon breadth, Romanized Hindi and additional locale packs still require work and reviewed evaluation data. No synthesis backend is selected or connected.

## 2026-12-26 — Language frontend CI result

The initial M5 frontend batch is TESTED at the code/unit-test level: GitHub Actions run #28 passed compileall and 54/54 tests on Python 3.10 and 3.12. M5 remains PARTIAL IMPLEMENTATION because complete G2P, broader lexicons, Romanized Hindi, additional languages and native-speaker review have not passed their acceptance gates.

## 2026-12-26 — Training infrastructure preparation

M1-T is IMPLEMENTED at the host-diagnostics/scaffolding level: a read-only Python host preflight, parser tests and an optional candidate-neutral audio/data tools profile are present. The profile does not install PyTorch or select CUDA. Local host verification and CI are still pending at this log point.

M2 remains BLOCKED: no model/runtime is approved. M8 custom training remains NOT STARTED until a candidate, speaker/data permissions, dataset split, exact dependency lock and resource feasibility are approved. A preflight pass cannot move either gate automatically.

## 2026-12-26 — M1-T CI verification

GitHub Actions PR run #44 (run ID 51961992163) completed SUCCESS on Python 3.10 and Python 3.12. Compile checks passed and all 62 unit tests passed in each interpreter, including the new memory/GPU parser and host-report assembly/workspace validation tests.

The CI runner is not the owner's training computer. NVIDIA hardware, local driver, CUDA-enabled PyTorch, private dataset readiness and actual training remain NOT VERIFIED/BLOCKED. M2 model selection and M8 training have not started.
