# CHITRA Incremental Roadmap — Current State

**Snapshot:** 2026-12-26  
**Project:** MARK 39 — CHITRA TTS MODEL  
**Product contract:** Hindi (hi-IN), Devanagari input only, local/offline inference only.  
**Latest source CI:** run #163 — Python 3.10: 216/216 PASS; Python 3.12: 216/216 PASS. Editable package install and compile steps also passed.
**Latest source CI:** [run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755) — Python 3.10: **216/216 PASS**; Python 3.12: **216/216 PASS**. Editable package install and compile steps also passed.
Earlier source CI runs #119, #123 and #160 are retained as historical milestones; the current evidence is run #163 above.
**Latest source CI:** [run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755) — editable package installation and compile PASS; Python 3.10: **216/216 PASS**; Python 3.12: **216/216 PASS**.
**Latest merged text improvement:** PR #63 — INR rupees/paise, leading-zero identifiers, zero-padded date/time normalization; text-only improvement, not an acoustic model milestone.

Earlier CI runs #119, #123, #147, #158 and #160 are historical milestones.
**Latest source CI:** run #160 — Python 3.10: 214/214 PASS; Python 3.12: 214/214 PASS. Editable package install and compile steps also passed.
Earlier source CI runs #119 and #123 are retained as historical milestones; the current evidence is run #160 above.
**Latest source CI:** [run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755) — editable package installation and compile PASS; Python 3.10: **216/216 PASS**; Python 3.12: **216/216 PASS**.
**Latest merged text improvement:** PR #63 — INR rupees/paise, leading-zero identifiers, zero-padded date/time normalization; text-only improvement, not an acoustic model milestone.
**Current main documentation commit:** `93a886b750fd1a38ee825a5b397be1ade4563f58` (PR #74 docs-only sync).  
**Latest source commit:** `66f3126f98bfef346f8310c0d40fbbf12894285f` (PR #72 merged).  
**Latest source CI:** [run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755) — Python 3.10: **216/216 PASS**; Python 3.12: **216/216 PASS**.  
**Latest Hindi text fixes:** PR #63 (INR/paise, identifiers, dates/times) and PR #72 (one negative marker for high-precision negative INR). These are text-only improvements, not acoustic-model milestones.

Earlier CI runs #119, #123, #147, #158 and #160 are historical.
**Main baseline audited:** `172fe13ea4c3af66037801ce1a0066ba18de3691` (after PR #75).  
**Latest source commit:** `66f3126f98bfef346f8310c0d40fbbf12894285f` (PR #72).  
**Latest source CI:** [run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755) — Python 3.10: **216/216 PASS**; Python 3.12: **216/216 PASS**.  
**Latest Hindi text fixes:** PR #63 / CHI-080 (INR/paise, identifiers, dates/times) and PR #72 / CHI-081 (single negative marker for high-precision negative INR). These are text-only improvements, not acoustic-model milestones.

Earlier CI runs #119, #123, #147, #158 and #160 are historical milestones.
Earlier CI runs #119, #123, #147, #158, #160 and PR run #161 are historical verification records.

| Milestone | Scope | Current state | Remaining acceptance gate |
|---|---|---|---|
| M0 | Repository governance, privacy, provenance, logs and CI | IMPLEMENTED / TESTED | Maintain MARK 38/39 separation and keep private assets out of Git. |
| M1 | Hindi frontend, spoken-Hindi training text, Devanagari inventory, G2P, VoiceKit, inference contracts, WAV and dataset helpers | TESTED / PARTIAL | Training text normalization is tested; native-speaker G2P review, more held-out cases and real-audio tests remain. |
| M1.5 | Private ASSET-007 reference intake | PARTIAL | Four phrase reviews recorded; 101 estimated word times remain not-for-training; multi-session data and rights review required. |
| M1.1 | Hindi number/currency/identifier normalization | IMPLEMENTED / TESTED | INR rupees/paise, preservation of high decimal precision, exactly one negative marker for negative INR, leading-zero identifiers, and zero-padded dates/times are covered by regression tests; native-speaker validation remains. |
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

## EthioDeploy status-only service — DEC-021


## Latest source verification

| Milestone | Scope | Current status | Remaining acceptance gate |
|---|---|---|---|
| M0 | Repository governance, provenance, privacy and CI | IMPLEMENTED | Preserve source history; keep private data and weights out of Git. |
| M1 | Python contracts, Hindi frontend, audio helpers and fake-backend tests | TESTED | Main CI run #163 passed 216/216 dependency-free tests on Python 3.10 and 3.12; real model/audio acceptance remains pending. |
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
Commit `4ba951647a40c58f7ea6243ebd4ecbe13fb435c7` added spoken-Hindi normalization to the private Rasa importer and a Devanagari-only VITS training alphabet. GitHub Actions run #123 passed compile and 175 tests on each of Python 3.10 and 3.12. Training remains blocked pending gated Rasa access, a compatible private environment and explicit authorization.

## 2026-12-26 — Conversation/evidence traceability

The dated archive is at `docs/CHAT_HISTORY/2026-12-26-TTS-CHAT-ARCHIVE.md`. It records available user conversations, setup/test terminal evidence, current source map and approved research/decision pointers. This is a documentation milestone only; it does not unblock corpus access, training, ASSET-007 inference, streaming or Android.

## Hindi numeric normalization correction — 2026-12-26

- [x] Preserve the negative marker exactly once for INR values with more than two fractional digits.
- [x] Add regression coverage for `₹-1.234` and `₹-0.005`.
- [x] Pass Python 3.10 and 3.12 CI: run #161, 216/216 tests per interpreter.
- Scope boundary: Hindi frontend text preparation only; no TTS model, runtime, voice data or dependency changes.

## CHI-080 negative INR precision correctness — 2026-12-26

- [x] Corrected the high-precision negative INR path so the negative marker is emitted once.
- [x] Added regression cases for `₹-1.234` and `₹-0.005`.
- [x] PR #72 merged as `66f3126`; main CI #163 passed 216 tests on Python 3.10 and 3.12.
- Scope: deterministic Hindi text normalization only; native-speaker pronunciation review and real acoustic evaluation remain.
## CHI-081 — Negative INR precision correctness

- [x] Apply exactly one negative marker to INR values with more than two fractional digits.
- [x] Preserve every fractional digit; regression cases: `₹-1.234` and `₹-0.005`.
- [x] PR #72 merged; main CI run #163 passed 216 tests on Python 3.10 and 216 on Python 3.12.
- Scope: deterministic Hindi text normalization only; no acoustic-model change.
## CHI-081 — Negative INR precision correction (2026-12-26)

- [x] Preserve the negative marker exactly once for INR values with more than two fractional digits.
- [x] Preserve all fractional digits without rounding.
- [x] Add regression coverage for `₹-1.234` and `₹-0.005`.
- [x] Pass GitHub Actions run #161: 216/216 tests on Python 3.10 and 216/216 on Python 3.12.
- Source fix merged through PR #72; project-history traceability is recorded in documentation PR #75.
- No acoustic model, runtime dependency, voice data or checkpoint changed.


## ASSET-007 R5 dataset integrity milestone — 2026-12-26

- [x] Add a private ZIP CRC/SHA256 and declared-file-inventory preflight (no extraction/upload).
- [x] Add WAV format, word-time structure, Latin-token, consent and session-split gates.
- [x] Add synthetic ZIP tests for valid package, checksum tampering, inventory mismatch, unsafe paths, session overlap, rights and transcript privacy.
- [x] Run the preflight against the private R5 archive without exposing transcript/audio content.
- [ ] Rebuild R5 package so declared file inventory exactly matches included files and checksums.
- [ ] Resolve four transcript disagreement rows and confirm 13 Latin-script tokens against exact speech under Hindi-only spelling.
- [ ] Obtain human-verified word-level boundaries; current 101 estimates are not training labels.
- [ ] Independently verify speaker identity and explicit training/inference rights.
- [ ] Collect enough clean multi-session recordings and create a session-disjoint train/validation/test split.
- [ ] Re-run the preflight and clear every blocker before target-speaker training/adaptation.
