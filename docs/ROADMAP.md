# CHITRA Incremental Roadmap

| Milestone | Scope | Exit gate | Current state |
|---|---|---|---|
| M0 | Repository bootstrap, imported research, governance, registries and CI | Clean tree, provenance and privacy boundary | IMPLEMENTED; CI PASS |
| M1 | Python contract and adapter source verification | Compile and unit tests pass in the supported matrix | TESTED; merged main commit f677965: 44/44 tests on Python 3.10 and 3.12; main run 51915616345 PASS |
| M2 | Isolated IndicF5 environment and pinned model files | Dependency check, model hashes and licence review | IMPLEMENTED: root PowerShell entrypoints + GUI startup fix; BLOCKED pending successful owner-PC setup, gated model access confirmation, model download, hashes and resolved dependency verification |
| M3 | First local Hindi inference | Valid WAV generated while network is disabled; owner listens to ASSET-007 result | BLOCKED: no model weights in this work runtime, no verified exact reference transcript, permission/provenance discrepancy still needs reconciliation, and first offline inference not run |
| M4 | Voice identity and Hindi speech quality | Frozen corpus, blind listening and speaker-similarity review | PLANNED; 12-case Hindi text corpus prepared, no generated samples reviewed |
| M5 | Hindi normalization, G2P and lexicon | Frozen pronunciation suite passes | PLANNED |
| M6 | Long-form, streaming, cancellation and audio diagnostics | Robustness/error budget passes | PARTIAL IMPLEMENTATION: objective PCM WAV diagnostics added; robustness/streaming tests still PLANNED |
| M7 | Android export/runtime evaluation | Physical-device offline benchmark passes | PLANNED |
| M8 | Optional speaker adaptation / training | Authorized data and held-out improvement proven | PLANNED; not started |
| M9 | Model packaging, Hugging Face publication and integration | Licence/security/provenance/release approval | PLANNED |

Milestones are intentionally small. Do not skip a gate because a later phase is attractive. An untested candidate remains a candidate.
