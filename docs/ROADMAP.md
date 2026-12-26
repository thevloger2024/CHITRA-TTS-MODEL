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
| M7 | Android export/runtime evaluation | Physical-device offline benchmark passes | PLANNED |
| M8 | Optional speaker adaptation / training | Authorized data and held-out improvement proven | PLANNED; not started |
| M9 | Model packaging, Hugging Face publication and integration | Licence/security/provenance/release approval | PLANNED |

Milestones are intentionally small. Do not skip a gate because a later phase is attractive. An untested candidate remains a candidate.
