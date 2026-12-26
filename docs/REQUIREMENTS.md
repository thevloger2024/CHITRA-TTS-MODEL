# CHITRA Requirements Register — Canonical Current State

**Project:** MARK 39 — CHITRA TTS MODEL  
**Snapshot:** 2026-12-26  
**Latest main commit:** 65f07f0ba034fe9cf81f3a2c11b146874790b422

## Status definitions

IMPLEMENTED = source or policy exists. TESTED = named source/contract/helper tests passed, not necessarily real inference. PARTIAL = acceptance incomplete. PLANNED = not implemented. BLOCKED = prerequisite absent. RETIRED = intentionally removed. VERIFIED is reserved for end-to-end evidence on a real target system; the neural model is not in that state.

## Canonical requirements

| ID | Requirement | State | Evidence / remaining acceptance |
|---|---|---|---|
| CHI-044 | Accept Devanagari Hindi only; reject English, Hinglish, Romanized Hindi and other scripts/locales | TESTED (CI source/contracts) | HindiOnlyFrontend, strict hi-IN contract and negative-script unit tests |
| CHI-045 | Run Hindi normalization and G2P through VoiceKit before every model-backend call | TESTED (fake-backend contract only) | VoiceKit.prepare_hindi_text and PreparedHindiRequest include normalized Hindi plus Hindi phoneme words |
| CHI-046 | Provide Hindi pronunciation mapping for nukta, aspiration, retroflex/dental sounds, conjuncts, nasalization and schwa | PARTIAL | Word overrides and grapheme fallback exist; medial schwa, broad lexicon and native-speaker phonetics review remain required |
| CHI-047 | Design an independent CHITRA-owned Hindi-only acoustic model and vocoder | PLANNED / design approved | docs/HINDI_ONLY_TTS_BLUEPRINT.md; no neural model or weights yet |
| CHI-048 | Keep the in-house Hindi model local/offline and prohibit multilingual/pretrained fallback | PLANNED policy; no backend exists | Future adapter must pass offline network-denial, source/provenance and artifact-integrity checks |
| CHI-044 | Accept text synthesis requests with request ID, locale, rate, pitch, output mode and strict input validation | IMPLEMENTED in provider-neutral contract | Unit tests for both complete and streaming request validation; CI pending |
| CHI-045 | Produce a complete PCM-16 WAV and structurally validate framing, duration, sample rate and channels before returning it | IMPLEMENTED as an orchestration contract; real output BLOCKED | Deterministic malformed-WAV and metadata-mismatch tests; real model artifact and listening review still required |
| CHI-046 | Offer optional ordered PCM-16LE streaming with bounded chunks, stable format checks, stop-on-error and no silent complete-mode fallback | IMPLEMENTED as an optional provider contract | Sequence, chunk-format, partial-frame, cancellation and no-fallback tests; no real streaming provider exists |
| CHI-047 | Measure complete synthesis time, audio duration, real-time factor and first-audio latency | IMPLEMENTED as measurement fields | Measurements must be collected on an approved real runtime before setting or claiming latency targets |
| CHI-048 | Permit local execution only when a pinned runtime reports loaded state, verified artifact manifest SHA-256 and no network dependency | IMPLEMENTED as a fail-closed attestation contract; real local inference BLOCKED | Adapter must verify every artifact hash and pass cold-start/airplane-mode tests; no current model/provider is selected |

These requirements describe a model-neutral interface. They do not change CHI-038's owner-approval gate, authorize a model, or establish that speech has been generated.


## Inference engine verification update — 2026-12-26

CHI-044 through CHI-048 passed the model-neutral contract compile/unit-test matrix in GitHub Actions run #59 on Python 3.10 and 3.12. State: TESTED at the orchestration-contract level. This is not evidence of actual TTS synthesis, first-audio latency on hardware, streaming audio quality or offline model execution; the corresponding real-provider acceptance remains BLOCKED.

## External candidate research — DEC-018

| ID | Requirement | Current state | Evidence / acceptance |
|---|---|---|---|
| CHI-062 | Evaluate an owner-proposed external Hindi TTS candidate as a research-only comparison without changing CHITRA's Hindi-only product or in-house model direction | PARTIAL / DOCUMENT SCREEN COMPLETE; acquisition BLOCKED | Maya 2 Native public-source assessment is recorded in `docs/RESEARCH/MAYA2_NATIVE_EVALUATION_2026-12-26.md`; owner-PC hardware, ASSET-007 rights, immutable checkpoint pinning, full license/data review and explicit adoption decision remain pending |

DEC-018 authorizes research-only screening. It does not satisfy CHI-038, select a synthesis runtime, authorize downloads or establish real inference.


## Local VITS backend requirements — 2026-12-26

- **Backend software:** Implement a local Coqui VITS provider behind InferenceEngine, with no hosted API or automatic downloads. State: IMPLEMENTED; fresh CI evidence pending.
- **Speaker gate:** Accept only ASSET-007 with separate owner/training/inference rights declaration. State: IMPLEMENTED as a fail-closed metadata gate; independent provenance review remains required.
- **Artifact gate:** Verify local config, checkpoint, metadata and permission-file hashes before model load. State: IMPLEMENTED; tamper tests added.
- **Real speech:** Require an actual ASSET-007 trained checkpoint and local runtime. State: BLOCKED; no such checkpoint was available in this session.
- **Model controls:** Rate scaling and punctuation pauses are supported by this adapter; pitch shifting, non-neutral emotion, breathing audio and streaming are explicitly not supported.


## CLI invocation requirement — 2026-12-26

A local CLI must accept Hindi Devanagari text or a UTF-8 text file, load only the approved local ASSET-007 VITS bundle, emit validated WAV and never overwrite an existing output. Source and unit tests added; end-to-end CLI execution remains blocked until the local model pack exists.
| CHI-001 | Independent MARK 39 identity and provenance | IMPLEMENTED | Project registry and rules. |
| CHI-002 | Local/offline future inference; no hosted TTS or silent fallback | POLICY / GATE | Real backend needs airplane-mode and network-denial evidence. |
| CHI-003 | Fail closed on speaker identity, rights and provider readiness | TESTED (contracts) | Fake-provider tests only; no real identity verification. |
| CHI-004 | Private voice assets never enter public Git | POLICY IMPLEMENTED | Continue tracked-file scans; keep media, transcript, keys, embeddings and checkpoints private. |
| CHI-005 | Model/data/code terms and speaker-use permission | BLOCKED | ASSET-007 evidence is user-attested, not independently verified. |
| CHI-006 | IndicF5 active integration | RETIRED | Backend, downloader, integrity checker and GUI removed. |
| CHI-007 | Preserve upstream research and audit trail | IMPLEMENTED | JARVIS TTS research/provenance and append-only logs retained. |
| CHI-008 | Dependency-free Python compile/unit test baseline | TESTED | Current main tests will be reconciled to run #91; PR run #90 passed 139 tests on 3.10 and 3.12. |
| CHI-009 | Real Hindi WAV from an approved local model | BLOCKED | Local backend adapter source exists; no trained ASSET-007 checkpoint or genuine output. |
| CHI-010 | Separate intelligibility, pronunciation, naturalness and speaker similarity measures | PLANNED | Needs generated samples and human listening. |
| CHI-011 | Hindi Unicode, punctuation and numeric/date/time/currency normalization | TESTED | Hindi-only source tests pass; documented formats only. |
| CHI-012 | Long-form, chunk-seam, cancellation and soak tests | BLOCKED | Contracts exist; real audio runtime absent. |
| CHI-013 | Offline inference proof | BLOCKED | No model loaded or executed. |
| CHI-014 | Android runtime/app | BLOCKED | No app source, APK or device inference. |
| CHI-015 | Weights/checkpoint release gate | PLANNED | No artifact exists; provenance/privacy/quality/owner review required. |
| CHI-016 | ASSET-007 custom training/adaptation | BLOCKED | Insufficient one-session pilot and no word-level labels/rights re-review. |
| CHI-017 | Requirements, registries, tree, changelog, tests and audit upkeep | IMPLEMENTED as governance | This reconciliation updates canonical records. |
| CHI-018 | Former IndicF5 Windows tester and setup scripts | RETIRED | Candidate-specific flow removed. |
| CHI-019 | Private source/crop-bound reference-audio preparation | IMPLEMENTED | Local helper and SHA source/crop fingerprint; transcript still needs human exactness. |
| CHI-020 | PCM WAV objective diagnostics | TESTED | Synthetic signal tests only; not speech-quality evaluation. |
| CHI-021 | Frozen Hindi text evaluation corpus | IMPLEMENTED | 12 text-only prompts; not audio or generated speech. |
| CHI-022 | Real inference candidate/runtime selection | BLOCKED | VITS training recipe is not a deployable inference runtime; Maya remains research-only. |
| CHI-023 | Generic evaluation runner | TESTED (fake backend) | Uses test doubles and temporary audio only. |
| CHI-024 | Owner runbook/listening scorecard | IMPLEMENTED | Explains the no-checkpoint/no-active-runtime state. |
| CHI-025 | ASSET-007 source/crop/transcript fingerprint binding | IMPLEMENTED as utility | Fingerprint exists; content verification still pending. |
| CHI-026 | Hindi-only Devanagari scope | IMPLEMENTED / TESTED | English, Hinglish, Romanized Hindi and other languages deferred. |
| CHI-027 | Hindi G2P and reviewed pronunciation lexicon | PARTIAL / TESTED | Conservative rules/lexicon; schwa, broad coverage and native-speaker review remain. |
| CHI-028 | VoiceKit Hindi frontend and fail-closed request | TESTED (fake backend) | PreparedHindiRequest contract; adapter source exists, but no approved target checkpoint or real inference. |
| CHI-029 | Dependency-free/offline text frontend; IPA separate from model selection | TESTED | Python standard library; no external API. |
| CHI-030 | Natural rate/pitch/loudness/emotion controls | TESTED as metadata | No audible controls verified. |
| CHI-031 | Pause, intonation and breath markers | TESTED as metadata | Breath markers optional; no breath audio or waveform modulation. |
| CHI-032 | Audible naturalness / target-speaker review | BLOCKED | Backend adapter code exists; no trained target checkpoint or genuine output. |
| CHI-033 | Inference request and lifecycle contract | TESTED | Unit tests/fake provider. |
| CHI-034 | WAV structural validation | TESTED as contract | No model-generated WAV. |
| CHI-035 | PCM streaming/chunk/cancellation contract | TESTED as contract | No real streaming runtime. |
| CHI-036 | Synthesis timing/RTF/first-audio metrics | FIELDS IMPLEMENTED; MEASUREMENTS BLOCKED | No real model/device metrics. |
| CHI-037 | Offline runtime/checksum attestation | CONTRACT IMPLEMENTED; REAL ADAPTER BLOCKED | No model loader/provider. |
| CHI-038 | First target: Hindi female neutral | IMPLEMENTED as owner scope | No other language/speaker in this first milestone. |
| CHI-039 | Private VAD dataset preparation, manifest and audio checks | TESTED locally | R5 zip integrity/checksums pass; 4 segments total 34.29s. |
| CHI-040 | Phrase-level transcript review against VAD clips | PARTIAL — REVIEW RECORDED | R5 manifest marks all four phrases reviewed. |
| CHI-041 | Word-level alignment for training | BLOCKED | 101 estimated timestamps are not forced alignment or training labels. |
| CHI-042 | Multi-session corpus and session-disjoint split | BLOCKED | One 36.6s recording; all train/val/test splits excluded. |
| CHI-043 | VITS random-initialization Hindi-female-neutral training recipe | IMPLEMENTED as script; NOT RUN | DEC-019; no checkpoint. |
| CHI-044 | Gated Rasa source import with female/neutral/Hindi filters | BLOCKED | Owner must accept HF conditions and authenticate locally. |
| CHI-045 | Train/validation/test metadata and source hashes | IMPLEMENTED in importer; EXECUTION PENDING | No full corpus import. |
| CHI-046 | Rasa dataset integrity validation | IMPLEMENTED; TESTED with fixtures | Checks pinned revision/licence/filters, manifest, splits, text, safe paths, WAV format and SHA-256; never tests private Rasa audio. |
| CHI-047 | Rasa held-out test kept out of training | IMPLEMENTED / TESTED | Validator rejects test_split_used_for_training=true. |
| CHI-048 | Hindi grapheme inventory/barakhadi recording prompts | IMPLEMENTED as code/script | Acoustic coverage and native-speaker review pending. |
| CHI-049 | Rasa baseline speaker remains separate from ASSET-007 | POLICY IMPLEMENTED | No identity equivalence claimed. |
| CHI-050 | Private audio/transcripts/keys/checkpoints kept out of Git | POLICY IMPLEMENTED | Private archives inspected locally only. |
| CHI-051 | Read-only training host inventory | TESTED as utility | Owner PC/GPU/driver/RAM/storage not inspected. |
| CHI-052 | Separate optional training/audio/monitoring dependencies | IMPLEMENTED | Base package stays dependency-light. |
| CHI-053 | Pin PyTorch/TorchAudio/CUDA only after host check | BLOCKED | No target workstation report. |
| CHI-054 | Training-specific permission/provenance acceptance | BLOCKED | User-attested permission alone is insufficient. |
| CHI-055 | R5 cleaned master/segments WAV integrity | TECHNICAL CHECK PASS | Clean derivative 24k mono PCM16, zero full-scale samples; source master itself has full-scale peaks. |
| CHI-056 | First VITS baseline training | BLOCKED | No gated dataset import, training run or checkpoint. |
| CHI-057 | VITS baseline quality/held-out evaluation | PLANNED | Only after checkpoint and split verification. |
| CHI-058 | ASSET-007 separate adaptation with more same-speaker audio | BLOCKED | Requires more sessions, exact transcripts, rights and held-out listening. |
| CHI-059 | Android Kotlin + Jetpack Compose | PLANNED | No source/build. |
| CHI-060 | Liquid Glass-only Android design | POLICY DOCUMENTED; UI NOT BUILT | No visual implementation. |
| CHI-061 | Offline Android model pack and artifact verification | PLANNED | No selected export/runtime. |
| CHI-062 | APK build/install and POCO M6 5G checks | BLOCKED | No APK or device tests. |
| CHI-063 | Maya 2 Native external research screen | PARTIAL — DOCS ONLY | No download or inference; not adopted. |
| CHI-064 | Private R5 TTS execution pack provenance | ARCHIVED / VERIFIED INTEGRITY | 55 text seeds and old smoke scripts are historical, not active runtime. |
| CHI-065 | MARK 38/39 repository separation | AUDIT PASS | No direct cross-repo import/runtime link or identical tracked blob detected; see separate audits. |
| CHI-066 | Canonical unique requirement IDs and current status | IMPLEMENTED as governance | This register is canonical; historical IDs in old logs are archival. |

## Current truth

- The owner's local run on commit `0e0b786` passed compileall and 133/133 tests on Python 3.12.10; it predates the later Rasa dataset validator and its new tests. It also emitted `ResourceWarning` messages from fake-backend temporary directories.
- Latest main commit `65f07f0` compiled successfully in CI, but run #91 failed on one case-sensitive test assertion in `test_held_out_test_cannot_be_marked_as_training_data`. The validator raised the intended held-out-data error; the test regex did not match its initial capital letter. A PR branch changes the assertion to case-insensitive and adds deterministic temporary-directory cleanup tests; its CI is pending.
- DEC-019 selects a Hindi-female-neutral VITS-from-random-initialization training recipe. The gated Rasa corpus has not been imported; the trainer has not run; no checkpoint exists.
- The active synthesis runtime is NONE. No genuine CHITRA speech WAV, voice match, real-time streaming output, audible naturalness result, Android inference or APK has been verified.
- The private R5 ASSET-007 package is kept outside Git. Phrase-level transcript review is recorded; word timestamps are estimates and permission is user-attested only. The pilot is not training-ready.

## Historical ID note

Earlier development batches reused some CHI numbers across sections and recorded multilingual experiments later superseded by the Hindi-only scope. This table is the only canonical current register. Old CHI references in append-only logs are historical, not current identifiers. IDs in this table are unique.

## Project boundary

MARK 38 is VAANI S2S. MARK 39 is CHITRA TTS. Code, datasets, recordings, transcripts, weights, dependencies, runtime services, private assets and development logs must remain separate.


## Local backend requirements — 2026-12-26

| ID | Requirement | Current status | Evidence / blocker |
|---|---|---|---|
| CHI-067 | Local Hindi VITS backend adapter for ASSET-007 | IMPLEMENTED; CI tested | Coqui TTS 0.22.0 adapter behind InferenceEngine; local files only. |
| CHI-068 | Verify ASSET-007 permission and local model-file checksums before loading | IMPLEMENTED; contract tested | Permission declaration and SHA-256 manifest checks; user attestation still needs independent rights/provenance review. |
| CHI-069 | Offline Hindi text/text-file to WAV CLI with no-overwrite output | IMPLEMENTED; CI tested | CLI uses local adapter and exclusive output creation; actual run awaits a real model pack. |
| CHI-070 | Generate genuine ASSET-007 Hindi speech and validate quality | BLOCKED | No trained target checkpoint or installed local inference runtime; current 34.29-second one-session pilot is insufficient and word alignment remains unverified. |
