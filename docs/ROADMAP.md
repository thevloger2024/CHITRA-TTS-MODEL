# CHITRA Incremental Roadmap

| Milestone | Scope | Exit gate | Current state |
|---|---|---|---|
| M0 | Repository bootstrap, imported research, governance, registries and CI | Clean tree, provenance and privacy boundary | IMPLEMENTED; CI PASS |
| M1 | Python contract and adapter source verification | Compile and unit tests pass in the supported matrix | TESTED on main at PR #4 merge; reference/model integrity branch adds focused test coverage and awaits CI |
| M2 | Isolated IndicF5 environment and pinned model files | Dependency check, exact weight size, local SHA-256 manifest and licence review | IMPLEMENTED: Python 3.10 x64/tool/disk preflight, dependency freeze, expected weight-size check, local model manifest and verify-before-load path; BLOCKED pending successful owner-PC setup and gated model download |
| M3 | First local Hindi inference | Valid WAV generated while network is disabled; owner listens to ASSET-007 result | BLOCKED: no model weights in this work runtime; the GUI now binds the exact reference transcript to a SHA-256 source/crop fingerprint, but owner-PC setup, transcript verification and first offline inference are pending |
| M4 | Voice identity and Hindi speech quality | Frozen corpus, blind listening and speaker-similarity review | PLANNED; 12-case Hindi text corpus prepared, no generated samples reviewed |
| M5 | Hindi normalization, G2P and lexicon | Frozen pronunciation suite passes | PLANNED |
| M6 | Long-form, streaming, cancellation and audio diagnostics | Robustness/error budget passes | PARTIAL IMPLEMENTATION: objective PCM WAV diagnostics added; robustness/streaming tests still PLANNED |
| M7 | Native Kotlin/Compose Android app + complete on-device model runtime | APK installs; complete pinned IndicF5 graph synthesizes with ASSET-007 in airplane mode on POCO M6 5G; performance/reliability gates pass | PLANNED; Android source absent; export/runtime BLOCKED pending proof |
| M8 | Optional speaker adaptation / training | Authorized data and held-out improvement proven | PLANNED; not started |
| M9 | Model packaging, Hugging Face publication and integration | Licence/security/provenance/release approval | PLANNED |

Milestones are intentionally small. Do not skip a gate because a later phase is attractive. An untested candidate remains a candidate.

## Android delivery sub-gates
- M7-A — Native app foundation: Kotlin + Jetpack Compose, Liquid Glass-only UI, local file picker, text entry, local history and diagnostics. No speech is claimed yet.
- M7-B — Model portability: prove the complete pinned IndicF5 graph, custom model code, tokenizer/frontend, reference conditioning and decoder/vocoder can run under one Android runtime. Do not port only part of the graph.
- M7-C — Local asset lifecycle: import/bundle a versioned model pack; verify revision, files, sizes and SHA-256; select private ASSET-007 audio locally; bind the exact transcript to the source/crop fingerprint.
- M7-D — Real inference: run a Hindi sample and the frozen 12-case corpus on device with network disabled; compare baseline and review the voice.
- M7-E — Device acceptance: cold start, repeat generation, resource release, memory, latency, thermals, battery and longer utterances.
- M7-F — Test APK: build, lint, install and capture logs/evidence. Store the APK as a repository file only within GitHub's ordinary file limit; otherwise use a Release/Actions artifact. Keep weights and private voice artifacts out of Git.

Passing M7-A does not imply M7-B through M7-F passed. The app must never play another voice when the engine is blocked.
