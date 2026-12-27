## Current execution state — 2026-12-27 (`CHI-117`, base `main`: `cee48bf`)

- Merged on `main`: `CHI-095`–`CHI-099`, `CHI-101`–`CHI-103`, `CHI-106`–`CHI-116` (PRs #128–#131 all merged; `CHI-115` / PR #130 repaired `CHI-105` and restored green CI on Python 3.10 and 3.12).
- `DEC-023` (clarified by `CHI-117`): direct conversation with the owner is always in Hindi (Devanagari); all repository docs, instructions, rules, logs, code, commits, PRs, and technical updates stay in English.
- **Model state:** no trained model, checkpoint, loaded runtime, or genuine CHITRA WAV exists yet. Rasa corpus import and `ASSET-007` training remain blocked on owner/data/compute/rights gates.

---

## Current execution update — 2026-12-27 after CHI-094 PR #107

- **Audited main:** `ad5ff6b122191e6868c2a9621b94030c126de2aa`; main CI [run #228](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52050332608) passed on Python 3.10 and 3.12.
- **CHI-094 / PR #107:** open for owner review; latest tested source head `ab52bd72e3ebede768e56fa40a0ae4840624f22b`. Actions [run #232](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52051022521) passed editable installation, compile and **292/292 dependency-free tests** on Python 3.10 and Python 3.12.
- The utility calculates only explicitly supplied training-memory components; absent gradient/activation values remain unknown. Raw PCM sizing uses exact Decimal/integer sample-frame arithmetic. It does not estimate peak VRAM, throughput or training time.
- CHI-093 remains a research proposal; no owner-approved final architecture or architecture-specific neural source implementation is recorded.
- **Actual CHITRA model status remains NOT TRAINED:** no CHITRA-owned acoustic model/vocoder, trained checkpoint, loaded synthesis runtime or genuine CHITRA-generated WAV exists.
- Rasa import/training and ASSET-007 training remain blocked by separate owner dataset, data-quality, speaker-rights and compute/runtime gates. No private data or model artifact was accessed by CHI-094.

# Current execution state — 2026-12-27 (after PRs #103–#106)

**Audited main base:** ad5ff6b122191e6868c2a9621b94030c126de2aa. **Latest main CI:** [run #228](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52050332608) — successful; Python 3.10 and 3.12 both completed editable install, compile and dependency-free tests.

- PRs #103 (CHI-090 strict summary counts), #104 (CHI-091 importer privacy), #105 (CHI-092 documentation reconciliation) and #106 (CHI-093 architecture research) are merged.
- CHI-093 is a research proposal recommending evaluation of a small custom VITS-inspired joint acoustic model with a CHITRA-owned waveform generator; it has **not** approved a final architecture or model graph. The FastSpeech-2-style alternative remains documented.
- No CHITRA-owned neural acoustic model or vocoder implementation, trained checkpoint, loaded synthesis runtime or genuine CHITRA-generated WAV exists. Existing Coqui-based scripts/adapters are separate baseline/runtime infrastructure, not the finished in-house model.
- Rasa data import and training remain unperformed. ASSET-007 remains blocked by insufficient one-session pilot duration, inventory/transcript/alignment and rights gates. No private dataset, token, recording or model artifact was accessed by this task.
- CHI-094 adds an architecture-neutral resource estimator driven only by caller-supplied numeric assumptions. It does not select an architecture, inspect data or hardware, install dependencies or run training.
- The passing run #228 verifies the main base only. CHI-094 source changes require their own PR CI before being marked tested.

# CHITRA Requirements Register — Canonical Current State

## Authoritative current execution state — 2026-12-27

**Current main:** `760e4882d0cdf3deb2b7c3851af14b2a5b41deda`.

- **Main CI is currently BLOCKED/FAILING:** [run #220](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52005334810) fails eight strict JSON count-coercion regression cases merged test-first in CHI-090 / PR #102.
- **CHI-090 follow-up:** C2's [PR #103](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/103) has the production validator and its own [run #221](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52005498353) passed 269/269 tests on Python 3.10 and 3.12. PR #103 remains open and unmerged; therefore this fix is not yet in main.
- **CHI-091 privacy fix:** C2's [PR #104](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/104) replaces exception-message rejection keys with fixed content-free categories. Its [run #224](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52005853710) passed install, compile and both focused privacy tests on Python 3.10/3.12. The full suite still fails only the same eight CHI-090 cases on main; C2 plans to replay it from fresh main and rerun after #103 is merged.
- **Completed and merged:** CHI-087 / [PR #100](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/100) adds a deterministic CPU smoke cap of 8 training + 2 validation samples, preserving all samples on CUDA. Codex found no major/unresolved issues; PR head and merge CI passed on both Python versions. CHI-088 / [PR #99](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/99) is also merged; its CI passed on both versions.
- **Actual model state remains NOT TRAINED:** no gated Rasa corpus import, no VITS training run, no checkpoint, no loaded inference runtime and no genuine CHITRA-generated WAV exists.
- **CHITRA-owned neural acoustic model and vocoder remain NOT IMPLEMENTED.** The existing Coqui VITS recipe is a separate Rasa female-neutral baseline training recipe, not a completed in-house CHITRA acoustic model, not ASSET-007, and not evidence of a trained model.
- **ASSET-007 remains blocked:** the one-session ~34.29-second pilot has unresolved inventory, transcript/word alignment, multi-session and purpose-specific rights issues. Do not train or adapt from it.
- **Compute remains unverified:** the last owner-PC preflight found no NVIDIA/CUDA or PyTorch in the contract environment. The pinned Coqui 0.22.0 environment must be separately validated under Python 3.10/3.11; native Windows training is not verified.
- **Next gates:** owner reviews/merges PR #103; C2 refreshes/replays PR #104 and obtains a full-suite green run; only then resume CHI-092 PR #105 review/merge. The subsequent model work must first produce a reproducible CHITRA-owned acoustic-model/vocoder prototype and compute/data feasibility evidence, while preserving Hindi-only, local/offline and licensing/voice-rights gates.

**Project:** MARK 39 — CHITRA TTS MODEL  
**Snapshot:** 2026-12-26  
**Source commit tested by latest main CI:** `d49f3f497c3f6efa5a9c7cd08c61205b4e39159d`  
**Last successful CI before CHI-090 test-first merge:** [run #181](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51985000446) — editable install and compile passed; 255/255 dependency-free tests on Python 3.10 and 3.12. This is historical baseline evidence, not current main status.

## Status definitions

IMPLEMENTED = source or policy exists. TESTED = named source/contract/helper tests passed, not necessarily real inference. PARTIAL = acceptance incomplete. PLANNED = not implemented. BLOCKED = prerequisite absent. RETIRED = intentionally removed. VERIFIED is reserved for end-to-end evidence on a real target system.

## Canonical requirements

One current row per ID is maintained here. Conflicting historical rows from concurrent documentation updates are consolidated; dated source evidence remains in the append-only logs.

| ID | Requirement | State | Evidence / remaining acceptance |
|---|---|---|---|
| CHI-001 | Independent MARK 39 identity, provenance and repository | IMPLEMENTED |
| CHI-002 | Local/offline inference only; no hosted TTS, telemetry, remote voice or silent fallback | POLICY / RELEASE GATE |
| CHI-003 | Fail closed when required voice, rights, model, runtime or artifact checks fail | TESTED with contracts/fake backend |
| CHI-004 | ASSET-007 is the sole target voice; never substitute another speaker | POLICY / CONTRACT TESTED; acoustic identity unverified |
| CHI-005 | Keep recordings, transcripts, permissions, embeddings, tokens, checkpoints and generated speech out of public Git | POLICY IMPLEMENTED |
| CHI-006 | Verify speaker rights and model/data/code terms before use | BLOCKED; owner-attested evidence is not independent review |
| CHI-007 | Preserve source research, provenance and audit history | IMPLEMENTED |
| CHI-008 | Compile and test dependency-free Python source | TESTED — main run #181: 255/255 on Python 3.10 and 255/255 on Python 3.12; editable install and compile passed | Run #181 covers merged source and synthetic fixtures. It does not import Rasa, train VITS or prove audible speech. |
| CHI-009 | Generate real Hindi speech from an approved local model | BLOCKED; no trained ASSET-007 checkpoint/model pack |
| CHI-010 | Evaluate intelligibility, pronunciation, naturalness, prosody and speaker identity separately | PLANNED / BLOCKED until genuine WAV exists |
| CHI-011 | Normalize Hindi Unicode, supported numbers, dates, time, currency and punctuation | TESTED for regression cases |
| CHI-012 | Long-form synthesis, chunk seams, cancellation and soak tests | PARTIAL contract only; real-audio acceptance blocked |
| CHI-013 | Prove cold-start offline inference with network disabled | BLOCKED; no model loaded |
| CHI-014 | Build native Android Kotlin/Compose tester and offline model graph | PLANNED / BLOCKED |
| CHI-015 | Release checkpoints only after provenance, rights, privacy, quality and owner approval | RELEASE GATE |
| CHI-016 | Adapt/train an ASSET-007 voice with sufficient verified multi-session data | BLOCKED; present pilot insufficient |
| CHI-017 | Maintain requirements, registries, tree, changelog, tests and audit | IMPLEMENTED as governance |
| CHI-018 | Keep IndicF5 backend, downloader, setup and GUI retired | RETIRED by owner decision |
| CHI-019 | Prepare a private source/crop-bound reference sample without timbre-altering filters | IMPLEMENTED as local utility; transcript review remains |
| CHI-020 | Perform objective PCM WAV diagnostics without claiming speech quality or identity | TESTED as utility/contract |
| CHI-021 | Maintain a frozen Hindi text evaluation corpus | IMPLEMENTED; text prompts only |
| CHI-022 | Select the ASSET-007 inference runtime | PARTIAL: Coqui VITS 0.22.0 adapter exists; trained target pack absent |
| CHI-023 | Run evaluation only against an injected approved backend | TESTED with fake backend only |
| CHI-024 | Provide owner runbook and listening-review scorecard | IMPLEMENTED |
| CHI-025 | Bind reference preparation to exact source/crop fingerprint | IMPLEMENTED as utility |
| CHI-026 | Accept Devanagari Hindi hi-IN only; reject English, Hinglish, Romanized Hindi and other scripts | TESTED in frontend/backend contracts |
| CHI-027 | Provide Hindi G2P for nukta, aspiration, retroflex/dental, conjuncts, nasalization and schwa | PARTIAL; native-speaker and held-out review required |
| CHI-028 | Run Hindi frontend before backend calls | TESTED with fake backend |
| CHI-029 | Keep normalization and IPA metadata local and distinct from model identity | IMPLEMENTED / TESTED |
| CHI-030 | Carry rate, pitch, loudness and emotion settings through provider-neutral request | TESTED as contract; audible support is backend-specific |
| CHI-031 | Plan punctuation pauses, intonation and optional breath markers | TESTED as metadata only |
| CHI-032 | Verify audible naturalness, prosody, breath and speaker similarity with human listening | BLOCKED; no real output |
| CHI-033 | Validate complete/streaming request IDs, locale, rate, pitch and output options | TESTED as contracts |
| CHI-034 | Validate PCM-16 WAV framing, sample rate, channels and metadata | TESTED as contracts; no model WAV |
| CHI-035 | Provide ordered PCM streaming without silent complete-WAV fallback | TESTED at orchestration layer; Coqui adapter has no streaming |
| CHI-036 | Measure synthesis time, output duration, real-time factor and first-audio latency | FIELDS IMPLEMENTED; real measurement blocked |
| CHI-037 | Require loaded-state, verified manifest and no-network runtime attestation | CONTRACT IMPLEMENTED; model load unverified |
| CHI-038 | First training target is Hindi female neutral only | IMPLEMENTED as owner scope |
| CHI-039 | Prepare private VAD dataset with manifest, safe paths, format and hashes | TESTED; R5 archive integrity checked |
| CHI-040 | Review each VAD clip against exact transcript at phrase level | PARTIAL: all four R5 phrases marked reviewed |
| CHI-041 | Provide exact word-level transcript alignment for training | BLOCKED: 101 R5 word times are estimates/not-for-training |
| CHI-042 | Require sufficient multi-session data and session-disjoint splits | BLOCKED: one 36.6-second source recording |
| CHI-043 | Provide VITS-from-random-init Hindi-female-neutral baseline training recipe | IMPLEMENTED as script; not run |
| CHI-044 | Import pinned, gated Rasa Hindi female-neutral data after owner accepts access conditions | BLOCKED; no authenticated import |
| CHI-045 | Create separate train/validation/test metadata and source hashes | IMPLEMENTED in importer; real run pending |
| CHI-046 | Validate Rasa provenance, licence, filters, manifest, text, paths, WAV and SHA-256 before training | TESTED with generated fixtures |
| CHI-047 | Keep held-out Rasa test data out of training | TESTED via negative integrity test |
| CHI-048 | Cover Hindi graphemes, nukta, matras, conjuncts and barakhadi in training inventory | IMPLEMENTED as code; acoustic coverage not tested |
| CHI-049 | Keep Rasa baseline speaker separate from ASSET-007 | POLICY IMPLEMENTED |
| CHI-050 | Keep private media, transcripts, credentials and checkpoints outside Git | POLICY IMPLEMENTED |
| CHI-051 | Provide read-only host inventory for OS, Python, CPU, RAM, storage, GPU and CUDA | TESTED; host report recorded |
| CHI-052 | Separate optional training/audio/monitoring dependencies from base package | IMPLEMENTED |
| CHI-053 | Use isolated Python 3.10/3.11 environment for Coqui TTS 0.22.0 | Compatibility guard TESTED; Windows install unverified |
| CHI-054 | Review training/adaptation-specific speaker rights and provenance | BLOCKED |
| CHI-055 | Verify R5 cleaned master and VAD segment WAV integrity | TECHNICAL CHECK PASS; not transcript/identity approval |
| CHI-056 | Run VITS baseline training and save reproducible checkpoints | BLOCKED; gated corpus/host environment absent |
| CHI-057 | Evaluate baseline on held-out Hindi audio and human listening | PLANNED / BLOCKED until checkpoint |
| CHI-058 | Adapt separate ASSET-007 voice only with more clean recordings and rights | BLOCKED |
| CHI-059 | Build native Android Kotlin + Jetpack Compose application | PLANNED |
| CHI-060 | Use Liquid Glass as the only Android design language | POLICY DOCUMENTED; UI not built |
| CHI-061 | Package local model artifacts with versions and verified checksums | MODEL-PACK TOOL IMPLEMENTED; no real pack |
| CHI-062 | Build/install APK and validate POCO M6 5G airplane-mode inference | BLOCKED; no app/APK |
| CHI-063 | Keep Maya 2 Native research-only unless a separate adoption decision is made | PARTIAL docs only; no download/integration |
| CHI-064 | Archive R5 TTS execution pack as historical material | IMPLEMENTED as disposition |
| CHI-065 | Keep MARK 38 VAANI and MARK 39 CHITRA fully separate | AUDIT PASS on public tracked Git trees |
| CHI-066 | Maintain one unique canonical requirements register | IMPLEMENTED by this register |
| CHI-067 | Implement local Coqui VITS adapter for approved ASSET-007 pack | TESTED with fake synthesizer; real model absent |
| CHI-068 | Require owner/training/inference permission declaration for ASSET-007 pack | TESTED as metadata gate; not legal verification |
| CHI-069 | Verify model manifest identity/revision and required file SHA-256 | TESTED with synthetic model-pack fixtures |
| CHI-070 | Create local model metadata/manifest without downloading/uploading weights | TESTED; manifest helper only |
| CHI-071 | Provide Hindi CLI using local ASSET-007 pack and text/text-file input | TESTED as helper; end-to-end generation blocked |
| CHI-072 | Reject backend capabilities not implemented: pitch, emotion, breathing and streaming | TESTED with fake synthesizer |
| CHI-073 | Write mono PCM-16 WAV and never overwrite existing output | TESTED with CLI tests |
| CHI-074 | Install/test Coqui TTS 0.22.0 and matching PyTorch/TorchAudio on owner Windows host | BLOCKED; separate venv not installed/validated |
| CHI-075 | Require human review of real target-speaker identity from generated audio | BLOCKED; no target checkpoint/output |
| CHI-076 | Normalize Rasa training transcripts into spoken Hindi before metadata creation | IMPLEMENTED / TESTED by training-text regression suite |
| CHI-077 | Restrict VITS training alphabet to Devanagari and allowed Hindi punctuation | IMPLEMENTED / TESTED; held-out acoustic coverage pending |
| CHI-078 | Keep canonical status, requirements and latest CI evidence synchronized | IMPLEMENTED as this update |
| CHI-079 | Validate the pinned Coqui TTS 0.22.0 Hindi grapheme tokenizer for OOV symbols, exact vocabulary, blank configuration and token IDs across train/validation/held-out test text and fixed smoke prompts before VITS construction | TESTED (dependency-free Coqui-compatible fake-tokenizer CI); real Coqui/corpus execution BLOCKED | PR #62 merged as `e0e7e0a`; PR run #157 and post-merge run #158 each passed 210 tests on Python 3.10 and 3.12. Transcript output is suppressed/redacted; no dataset import/training/checkpoint/speech was performed. |
| CHI-080 | Normalize INR currency, numeric identifiers, leading zeroes and padded dates/times into natural Hindi while preserving numeric precision | IMPLEMENTED / TESTED; native-speaker review pending | PR #63 merged; tests cover rupees/paise, extra precision, leading-zero IDs and padded dates/times. Text normalization only. |
| CHI-081 | Preserve exactly one negative marker for high-precision negative INR values without rounding or dropping fractional digits | IMPLEMENTED / TESTED | PR #72 merged; CI #161/#163 passed 216 tests on Python 3.10/3.12. Regressions cover `₹-1.234` and `₹-0.005`. |
| CHI-082 | Audit the private ASSET-007 R5 ZIP for CRC, checksum coverage, manifest inventory, WAV format, transcript/alignment, rights and session-split readiness | IMPLEMENTED / TESTED with synthetic fixtures; actual R5 remains BLOCKED | PR #77 merged; CI #170 passed 224 tests on Python 3.10/3.12. Actual archive still has missing/unlisted files, a README hash mismatch, estimated word times and unresolved transcript/rights/session gates. |
| CHI-083 | Add dataset-bound VITS resume for Rasa training, fix reviewed Hindi text cases and provide a separate local Rasa baseline WAV evaluator | IMPLEMENTED / TESTED at contract level; real runtime/training BLOCKED | PR #83 merged; main CI #174 passed 241 tests on Python 3.10/3.12. Resume uses dataset SHA-256 fingerprints; Rasa CLI tests use a fake Synthesizer. Real Coqui resume, corpus import, training and WAV remain unverified. |
| CHI-084 | Prevent private evaluation text from appearing in Coqui Synthesizer logs and keep R5 checksum fixtures/test discovery valid | IMPLEMENTED / TESTED | PR #87 adds stdout/stderr suppression; PR #89 fixes literal-newline checksum fixtures and moves the privacy test into the unittest class. Main run #181 passed 255/255 tests on Python 3.10/3.12. |
| CHI-085 | Restrict CPU-only VITS execution to an explicit one-epoch, batch-size-one smoke test whenever CUDA is unavailable; retain normal training settings on CUDA | IMPLEMENTED / PR CI PENDING | Helper and trainer guard added with regression tests for GPU, CPU opt-in, rejected defaults and accepted smoke settings. |
| CHI-087 | Bound CPU-only VITS smoke to at most 8 training and 2 validation samples; preserve full data on CUDA | IMPLEMENTED / TESTED — contract CI | `limit_cpu_smoke_samples` applies the fixed deterministic cap to the lists passed to Coqui Trainer; tests cover caps, deterministic selection, empty inputs and complete CUDA samples. PR #100 run #207 passed 265/265 dependency-free tests on Python 3.10 and 3.12; real Coqui runtime/training remain untested. |

## Current engineering truth

- CHITRA has a Hindi-only Devanagari frontend, diagnostic G2P, VoiceKit preparation, inference contracts, WAV validation, prosody metadata, Rasa integrity tooling, a VITS baseline recipe and a local ASSET-007 Coqui adapter.
- CHI-083 adds dataset-fingerprint resume guards, the reviewed Hindi text fixes and a separate local Rasa baseline WAV evaluator.
- CHI-084 captures third-party Synthesizer output to prevent private test text leaking into logs; test fixtures now emit real newline-delimited checksums and the redaction test is discovered by unittest.
- Contract tests use temporary files, synthetic checkpoints and a fake Synthesizer. They do not prove real Coqui resume/optimizer restore or real speech generation.
- The gated Rasa corpus has not been imported. The owner must accept Hugging Face access conditions in their own account and run the private import locally. Rasa is not ASSET-007.
- No VITS training has run, no trained checkpoint exists, no synthesis runtime is loaded and no genuine CHITRA WAV has been generated.
- The R5 ASSET-007 archive remains blocked by manifest inventory errors, estimated/unverified word boundaries, transcript/Latin-token issues, one-session data, absent session-disjoint splits and user-attested-only permission.
- Last recorded owner-PC preflight: Windows 11, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM, no NVIDIA GPU/CUDA and no PyTorch in the tools environment. A separate Python 3.10/3.11 Coqui environment remains unverified.

## Permission and identity boundary

The local permission JSON is an owner-attestation and private-evidence-hash declaration. It does not independently establish identity, consent, legal rights or model provenance. Rasa baseline output must be labelled `Rasa baseline (not ASSET-007)` and must never be routed through the ASSET-007 production adapter or JARVIS.

## Project separation

MARK 38 is VAANI S2S; MARK 39 is CHITRA TTS. Never share code, datasets, recordings, transcripts, embeddings, checkpoints, dependencies, runtime services, private assets or development logs between projects.

## CHI-094 — Training resource estimate

The planning utilities shall calculate parameter, gradient, optimizer-state and optional caller-supplied activation memory, and uncompressed PCM dataset payload storage from explicit numeric inputs. They shall not inspect private data, infer hardware capacity, choose a model architecture, or claim training feasibility without activation and capacity inputs.
