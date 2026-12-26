# CHITRA Incremental Roadmap — Current State

**Snapshot:** 2026-12-26  
**Project:** MARK 39 — CHITRA TTS MODEL  
**Product contract:** Devanagari Hindi (`hi-IN`) only; local/offline inference.  
**Latest main CI:** [run #181](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51985000446) — editable install and compile passed; 255/255 dependency-free tests on Python 3.10 and 3.12.

| Milestone | Scope | Current state | Remaining acceptance gate |
|---|---|---|---|
| M0 | Governance, privacy, provenance, requirements and CI | IMPLEMENTED / TESTED | Keep current docs and MARK 37/38/39 separation. |
| M1 | Hindi frontend, G2P, VoiceKit, WAV helpers and inference contracts | TESTED / PARTIAL | Native-speaker pronunciation review, held-out language tests and real audio evaluation. |
| M1.5 | Private ASSET-007 recording intake | PARTIAL / BLOCKED | Fix R5 archive inventory; resolve transcripts/Latin tokens; human-verify word boundaries and rights; obtain multi-session data and session-disjoint splits. |
| M2 | Rasa female-neutral baseline recipe and importer | IMPLEMENTED; DATA NOT IMPORTED | Owner accepts gated Hugging Face terms and imports/verifies corpus privately. |
| M2.1 | Resumable VITS training | IMPLEMENTED / CONTRACT TESTED | Run a real short Coqui job, stop it and verify `--continue-path` restores checkpoint and optimizer state. |
| M2.2 | Separate Rasa baseline listening CLI | IMPLEMENTED / FAKE-SYNTH TESTED | Requires a real completed Rasa checkpoint and compatible Coqui runtime; output remains `Rasa baseline (not ASSET-007)`. |
| M3 | Rasa baseline VITS training | BLOCKED | Accepted dataset, verified splits, compatible isolated Python 3.10/3.11 runtime and suitable GPU/cloud environment. |
| M4 | Local ASSET-007 inference adapter software | IMPLEMENTED / FAKE-SYNTH TESTED | Supply a permitted ASSET-007 checkpoint/model pack and verify real local Coqui load. |
| M5 | ASSET-007 training/adaptation | BLOCKED | More clean multi-session recordings, exact human-reviewed alignment and purpose-specific independently reviewed rights. |
| M6 | Real offline Hindi speech and quality evaluation | BLOCKED | Generate genuine WAV from an approved checkpoint, test offline cold start and perform human listening/identity review. |
| M7 | Naturalness, pronunciation, prosody and long-form audio | PARTIAL | Held-out G2P review and audible evaluation; pitch/emotion/breath/streaming remain unsupported by the current adapter. |
| M8 | Native Android Kotlin/Jetpack Compose tester | PLANNED / BLOCKED | Build only after desktop training and real inference are accepted; physical-device offline tests required. |
| M9 | Packaging, publication and JARVIS integration | PLANNED | Provenance, privacy, licensing, release rights, reproducibility and owner approval. |

## Compute and runtime

The last recorded owner-PC preflight reports Windows 11, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM, no NVIDIA GPU/`nvidia-smi`, and no PyTorch/CUDA in the tools environment. Coqui TTS 0.22.0 requires a separate Python 3.10/3.11 environment; native Windows installation and CPU training remain unverified. A CPU flag is not evidence of useful training speed.

The original `TTS==0.22.0` package remains the pinned legacy profile. The `coqui-tts` fork is a distinct distribution; do not replace the package in place without a separate compatibility check for tokenizer, VITS, Trainer resume and Synthesizer APIs.

## Privacy, rights and model separation

- Rasa is a baseline speaker and must never be represented as ASSET-007.
- Permission flags/evidence hashes are owner-attested software inputs, not independent legal or biometric verification.
- No private audio, exact transcript, Hugging Face token, embedding, model weight or checkpoint may enter public Git.
- No training or adaptation until dataset licence/access, transcript, split, data sufficiency and speaker-rights gates pass.
- EthioDeploy remains health/status only; it is not a speech-generation host.

## 2026-12-27 execution reconciliation

The repository implementation is ready for the next owner-gated execution stage, but the acoustic model is not trained. Sequence: (1) owner accepts Rasa dataset access and keeps the read token local; (2) install-test isolated Python 3.10/3.11 Coqui with matching PyTorch/TorchAudio; (3) import the full pinned Rasa subset privately and pass dataset/tokenizer validation; (4) run a real short Coqui stop/resume smoke test; (5) train/evaluate the separate Rasa baseline; (6) only after independent data/rights remediation, pursue ASSET-007 adaptation; (7) validate real offline WAV inference and human listening before Android work. No token, private recording, transcript, checkpoint or model weight may be pushed to Git.

## 2026-12-27 — three-contributor execution coordination

Coordination is now tracked in [COORDINATION/README.md](COORDINATION/README.md), [CONTRIBUTOR_ROSTER.md](COORDINATION/CONTRIBUTOR_ROSTER.md) and [WORKSTREAM_BOARD.md](COORDINATION/WORKSTREAM_BOARD.md), with GitHub issue [#92](https://github.com/thevloger2024/CHITRA-TTS-MODEL/issues/92) as the shared handoff channel. CHI-086 covers coordination documentation only. No contributor may edit a source/test/doc path before a unique task and exact path set are claimed. One owner per path; C3 maintains the board and consolidates shared logs after review/merge. The pre-existing `fix/chi085-cpu-smoke-only-guard-20261227` branch is reserved pending creator identity/scope confirmation; it is not duplicated or modified here. Technical milestones remain governed by their existing dataset, rights, environment and real-audio gates; this coordination change does not mark any model milestone complete.
