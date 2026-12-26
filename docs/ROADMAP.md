# CHITRA Incremental Roadmap — Current State

**Snapshot:** 2026-12-26  
**Project:** MARK 39 — CHITRA TTS MODEL  
**Product contract:** Hindi (hi-IN), Devanagari input only, local/offline inference only.  
**Latest source CI:** run #123 — 175/175 tests on Python 3.10 and 175/175 on Python 3.12.

| Milestone | Scope | Current state | Remaining acceptance gate |
|---|---|---|---|
| M0 | Repository governance, privacy, provenance, logs and CI | IMPLEMENTED / TESTED | Maintain MARK 38/39 separation and keep private assets out of Git. |
| M1 | Hindi frontend, spoken-Hindi training text, Devanagari inventory, G2P, VoiceKit, inference contracts, WAV and dataset helpers | TESTED / PARTIAL | Training text normalization is tested; native-speaker G2P review, more held-out cases and real-audio tests remain. |
| M1.5 | Private ASSET-007 reference intake | PARTIAL | Four phrase reviews recorded; 101 estimated word times remain not-for-training; multi-session data and rights review required. |
| M2 | First Hindi-female-neutral Rasa baseline recipe | RECIPE SELECTED; NOT RUN | Accept gated access, authenticate locally, import complete Rasa corpus and verify splits/rights. |
| M3 | VITS baseline training | BLOCKED | Install Coqui TTS 0.22.0 in isolated Python 3.10/3.11 environment; validate corpus; obtain explicit run authorization. No checkpoint exists. |
| M4 | Local ASSET-007 inference adapter software | IMPLEMENTED / TESTED with fake synthesizer | Supply a separate permitted ASSET-007 checkpoint/model pack and compatible local Coqui runtime. |
| M5 | ASSET-007 model training/adaptation | BLOCKED | More multi-session recordings, exact word-level alignment, purpose-specific rights and a separate target-speaker training/adaptation pipeline. |
| M6 | Real Hindi synthesis, offline proof and human evaluation | BLOCKED | Load real ASSET-007 model locally, generate genuine WAV, run network-denial test and human listening. |
| M7 | Hindi G2P quality and natural voice | PARTIAL | G2P native review; real audible pitch/emotion/breath/streaming support is not available in current adapter. |
| M8 | Native Kotlin/Jetpack Compose Android tester | BLOCKED | Build only after desktop model and inference acceptance; physical-device offline tests required. |
| M9 | Packaging, release and downstream integration | PLANNED | Provenance, rights, privacy, security, reproducibility, quality and owner approval. |

## Owner-PC preflight

The latest recorded preflight reports Windows 11, Python 3.12.10 in `.venv-training`, 12 logical CPU cores, 31.59 GiB RAM, 169.99 GiB free workspace storage, no `nvidia-smi`/NVIDIA GPU, no PyTorch in the current environment and no CUDA.

The pinned Coqui TTS 0.22.0 training/runtime package requires Python 3.10 or 3.11. Keep the Python 3.12 tools/contracts environment separate. A separate `.venv-vits` has not yet been installation-tested on Windows. CPU training is unbenchmarked; CUDA must remain blocked without compatible hardware and driver.

## Mandatory data and rights gates

- Rasa is a baseline speaker, not ASSET-007. Keep its dataset/checkpoint separate from target-speaker material.
- The Rasa corpus is gated. Owner must accept its conditions and use a local private HF_TOKEN.
- ASSET-007 R5 contains only one short session. Phrase review is recorded; word-level times are estimates; all splits remain excluded.
- Permission declaration flags are owner-attested software inputs, not independent legal or biometric verification.
- Never train, adapt, package or release the target voice until transcript, data sufficiency, training-use rights and owner review pass.

## Local adapter limitations

The Coqui VITS adapter uses rate scaling, prosody-planned pauses and loudness gain. It rejects pitch changes, non-neutral emotions and breath markers; streaming is unsupported. No claim of audible naturalness or exact speaker identity can be made until a real target checkpoint is loaded and listened to.

## Android and project separation

Android direction is native Kotlin + Jetpack Compose with Liquid Glass only. Do not add fake Generate output or system-TTS/cloud fallback. MARK 38 VAANI S2S and MARK 39 CHITRA TTS remain entirely independent.


## Latest source verification

Commit `4ba951647a40c58f7ea6243ebd4ecbe13fb435c7` added spoken-Hindi normalization to the private Rasa importer and a Devanagari-only VITS training alphabet. GitHub Actions run #123 passed compile and 175 tests on each of Python 3.10 and 3.12. Training remains blocked pending gated Rasa access, a compatible private environment and explicit authorization.

## 2026-12-26 — Conversation/evidence traceability

The dated archive is at `docs/CHAT_HISTORY/2026-12-26-TTS-CHAT-ARCHIVE.md`. It records available user conversations, setup/test terminal evidence, current source map and approved research/decision pointers. This is a documentation milestone only; it does not unblock corpus access, training, ASSET-007 inference, streaming or Android.
