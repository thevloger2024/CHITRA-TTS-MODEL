# CHITRA Requirements Register — Canonical Current State

**Project:** MARK 39 — CHITRA TTS MODEL  
**Snapshot:** 2026-12-26  
**Latest main commit at this snapshot:** 172fe13ea4c3af66037801ce1a0066ba18de3691 (docs-only PR #75 after source commit 66f3126f98bfef346f8310c0d40fbbf12894285f).
**Latest main commit at this snapshot:** 93a886b750fd1a38ee825a5b397be1ade4563f58
**Latest main documentation commit at this snapshot:** 93a886b750fd1a38ee825a5b397be1ade4563f58 (PR #74)
**Latest main documentation commit at this snapshot:** 172fe13ea4c3af66037801ce1a0066ba18de3691 (PR #75)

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
| CHI-008 | Dependency-free Python compile/unit test baseline | TESTED | Main CI run #163: 216/216 on Python 3.10 and 216/216 on Python 3.12. |
| CHI-009 | Real Hindi WAV from an approved local model | BLOCKED | No active backend/checkpoint or genuine output. |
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
| CHI-024 | Owner runbook/listening scorecard | IMPLEMENTED | Explains no-backend state. |
| CHI-025 | ASSET-007 source/crop/transcript fingerprint binding | IMPLEMENTED as utility | Fingerprint exists; content verification still pending. |
| CHI-026 | Hindi-only Devanagari scope | IMPLEMENTED / TESTED | English, Hinglish, Romanized Hindi and other languages deferred. |
| CHI-027 | Hindi G2P and reviewed pronunciation lexicon | PARTIAL / TESTED | Conservative rules/lexicon; schwa, broad coverage and native-speaker review remain. |
| CHI-028 | VoiceKit Hindi frontend and fail-closed request | TESTED (fake backend) | PreparedHindiRequest contract; real model adapter absent. |
| CHI-029 | Dependency-free/offline text frontend; IPA separate from model selection | TESTED | Python standard library; no external API. |
| CHI-030 | Natural rate/pitch/loudness/emotion controls | TESTED as metadata | No audible controls verified. |
| CHI-031 | Pause, intonation and breath markers | TESTED as metadata | Breath markers optional; no breath audio or waveform modulation. |
| CHI-032 | Audible naturalness / target-speaker review | BLOCKED | No real synthesis backend or output. |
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
| CHI-067 | EthioDeploy deployment may expose health/status metadata only; no speech input, uploads, hosted synthesis or cloud inference | IMPLEMENTED / TESTED (local service tests) | `deployment/ethiodeploy/status_service.py`; only GET/HEAD health/status routes; write methods rejected; no text/audio storage; actual EthioDeploy deployment remains owner-authorized and pending |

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


## Prepared Hindi request consistency repair — 2026-12-26

InferenceEngine delegates normalization/G2P to `VoiceKit.prepare_request()` exactly once and passes `PreparedHindiRequest` to complete, sync-stream and async-stream providers. The streaming protocol now matches `VoiceBackend.synthesize()`. Coqui VITS remains complete-WAV only; its streaming status is false and stream requests fail closed. New regression tests are included in the active feature branch; CI result will be recorded after it completes.
## Local backend requirements — 2026-12-26

| ID | Requirement | Current status | Evidence / blocker |
|---|---|---|---|
| CHI-067 | Local Hindi VITS backend adapter for ASSET-007 | IMPLEMENTED; CI tested | Coqui TTS 0.22.0 adapter behind InferenceEngine; local files only. |
| CHI-068 | Verify ASSET-007 permission and local model-file checksums before loading | IMPLEMENTED; contract tested | Permission declaration and SHA-256 manifest checks; user attestation still needs independent rights/provenance review. |
| CHI-069 | Offline Hindi text/text-file to WAV CLI with no-overwrite output | IMPLEMENTED; CI tested | CLI uses local adapter and exclusive output creation; actual run awaits a real model pack. |
| CHI-070 | Generate genuine ASSET-007 Hindi speech and validate quality | BLOCKED | No trained target checkpoint or installed local inference runtime; current 34.29-second one-session pilot is insufficient and word alignment remains unverified. |
| ID | Requirement | State |
|---|---|---|
| CHI-001 | Independent MARK 39 identity, provenance and repository | IMPLEMENTED |
| CHI-002 | Local/offline inference only; no hosted TTS, telemetry, remote voice or silent fallback | POLICY / RELEASE GATE |
| CHI-003 | Fail closed when required voice, rights, model, runtime or artifact checks fail | TESTED with contracts/fake backend |
| CHI-004 | ASSET-007 is the sole target voice; never substitute another speaker | POLICY / CONTRACT TESTED; acoustic identity unverified |
| CHI-005 | Keep recordings, transcripts, permissions, embeddings, tokens, checkpoints and generated speech out of public Git | POLICY IMPLEMENTED |
| CHI-006 | Verify speaker rights and model/data/code terms before use | BLOCKED; owner-attested evidence is not independent review |
| CHI-007 | Preserve source research, provenance and audit history | IMPLEMENTED |
| CHI-008 | Compile and test dependency-free Python source | TESTED: run #123, 175/175 on Python 3.10 and 175/175 on Python 3.12 |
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
| CHI-080 | Normalize INR currency and standalone numeric identifiers for natural Hindi speech: rupees/paise for up to two decimals, preserve extra precision, retain leading zeroes, and normalize padded date/time digits | IMPLEMENTED / TESTED; native-speaker review pending | PR #63 merged as `3faa751`; PR CI #159 and main CI #160 passed 214 tests on Python 3.10/3.12. Extended-precision negative sign correction tracked separately as CHI-081. Text normalization only. |
| CHI-081 | Normalize negative INR values with more than two fractional digits using exactly one negative marker while preserving every fractional digit | IMPLEMENTED / TESTED | Source fix merged via PR #72 (`66f3126`); documentation audit merged via PR #75 (`172fe13`). PR CI #161 and post-merge main CI #163 passed 216 tests on Python 3.10/3.12. Regression cases cover `₹-1.234` and `₹-0.005`. Text normalization only. |

## Current engineering truth

- Latest main snapshot at this register update: `172fe13ea4c3af66037801ce1a0066ba18de3691` (PR #75 docs-only merge). Latest source CI run #163 (`51979725755`) tested source commit `66f3126f98bfef346f8310c0d40fbbf12894285f` and passed editable package installation, compile and 216/216 dependency-free tests on Python 3.10 and 216/216 on Python 3.12.

- The Hindi-only frontend, training-text normalizer, G2P metadata, VoiceKit, prosody planner, local audio helpers, Rasa importer/integrity gate, VITS baseline trainer, local Coqui VITS adapter, model-pack creator and CLI source exist.
- Latest source CI run #163 passed editable package install, compile and 216 unit/contract tests on Python 3.10 and 216 on Python 3.12. Earlier runs #123 and #160 are historical source evidence only. The local VITS tests use a fake synthesizer and generated test-only files; they do not load real Coqui weights or prove real speech.
- The Rasa import path now normalizes numbers/punctuation into spoken Devanagari Hindi before writing metadata, rejects Latin/Hinglish/other scripts, and uses a Devanagari-only training alphabet.
- PR #63/#72 extend product-text normalization for INR rupees/paise, precision-preserving long decimals, exactly one negative marker, standalone leading-zero identifiers and zero-padded dates/times; these are text-only changes and need continued native-speaker review.
| CHI-080 | Normalize INR currency and standalone numeric identifiers for natural Hindi speech: rupees/paise for up to two decimals, preserve extra precision, retain leading zeroes, normalize padded date/time digits, and emit exactly one negative marker for negative high-precision INR | IMPLEMENTED / TESTED; native-speaker review pending | PR #63 merged as `3faa751`; PR #72 merged as `66f3126`. CI #161 and post-merge #163 passed 216 tests on Python 3.10/3.12. Text normalization only; no acoustic-quality claim. |

## Current engineering truth

- Latest main snapshot at this register update: `93a886b750fd1a38ee825a5b397be1ade4563f58`. GitHub Actions post-merge push run #163 (`51979725755`) passed editable package installation, compile and 216/216 dependency-free tests on Python 3.10 and 216/216 on Python 3.12.

- The Hindi-only frontend, training-text normalizer, G2P metadata, VoiceKit, prosody planner, local audio helpers, Rasa importer/integrity gate, VITS baseline trainer, local Coqui VITS adapter, model-pack creator and CLI source exist.
- Latest main CI run #163 passed editable package install, compile and 216 unit/contract tests on Python 3.10 and 216 on Python 3.12. Earlier runs #123, #160 are historical evidence only. The local VITS tests use a fake synthesizer and generated test-only files; they do not load real Coqui weights or prove real speech.
- The Rasa import path now normalizes numbers/punctuation into spoken Devanagari Hindi before writing metadata, rejects Latin/Hinglish/other scripts, and uses a Devanagari-only training alphabet.
- PR #63/#72 extend product-text normalization for INR rupees/paise, precision-preserving long decimals, exactly one negative marker, standalone leading-zero identifiers and zero-padded dates/times; these are text-only changes and need continued native-speaker review.
| CHI-080 | Normalize negative INR values with more than two fractional digits using exactly one negative marker while preserving every fractional digit | IMPLEMENTED / TESTED (CI run #161: 216/216 on Python 3.10 and 3.12) | Fix merged via PR #72 at `66f3126`; regression cases cover `₹-1.234` and `₹-0.005` and verify one negative marker. Text normalization only; no acoustic/model quality claim. |
| CHI-080 | Normalize INR currency and standalone numeric identifiers for natural Hindi speech: rupees/paise for up to two decimals, preserve extra precision, retain leading zeroes, and normalize padded date/time digits | IMPLEMENTED / TESTED by Hindi normalization regression suite; native-speaker review pending | PR #63 merged as `3faa751`; CI #159 and #160 passed the 214-test Python 3.10/3.12 matrix. Text normalization only; no acoustic-quality claim. |
| CHI-081 | Normalize negative INR values with more than two fractional digits using exactly one negative marker while preserving every fractional digit | IMPLEMENTED / TESTED; native-speaker review remains separate | PR #72 merged as `66f3126`; main CI run #163 passed 216 tests on Python 3.10 and 3.12. Regression cases: `₹-1.234`, `₹-0.005`. Text normalization only; no acoustic-model claim. |

## Current engineering truth

- Latest main documentation snapshot: `93a886b750fd1a38ee825a5b397be1ade4563f58`; latest source commit: `66f3126f98bfef346f8310c0d40fbbf12894285f`. GitHub Actions main run #163 (`51979725755`) passed 216/216 dependency-free tests on Python 3.10 and 216/216 on Python 3.12.
| CHI-081 | Normalize negative INR values with more than two fractional digits using exactly one negative marker while preserving every fractional digit | IMPLEMENTED / TESTED (CI run #161: 216/216 on Python 3.10 and 3.12) | Fix merged via PR #72 at `66f3126`; regression cases cover `₹-1.234` and `₹-0.005` and verify a single negative marker. Text normalization only; no acoustic/model quality claim. |

## Current engineering truth

- Latest main documentation snapshot: `172fe13ea4c3af66037801ce1a0066ba18de3691`; latest source commit: `66f3126f98bfef346f8310c0d40fbbf12894285f`. GitHub Actions main run #163 (`51979725755`) passed 216/216 dependency-free tests on Python 3.10 and 216/216 on Python 3.12.

- The Hindi-only frontend, training-text normalizer, G2P metadata, VoiceKit, prosody planner, local audio helpers, Rasa importer/integrity gate, VITS baseline trainer, local Coqui VITS adapter, model-pack creator and CLI source exist.
- Latest main source CI run #163 passed 216 unit/contract tests on Python 3.10 and 216 on Python 3.12. Runs #160 and #123 are historical evidence. The local VITS tests use a fake synthesizer and generated test-only files; they do not load real Coqui weights or prove real speech.
- The Rasa import path now normalizes numbers/punctuation into spoken Devanagari Hindi before writing metadata, rejects Latin/Hinglish/other scripts, and uses a Devanagari-only training alphabet.
- PR #63 / CHI-080 extends product-text normalization for INR rupees/paise, precision-preserving long decimals, standalone leading-zero identifiers and zero-padded dates/times. PR #72 / CHI-081 fixes the negative marker to appear exactly once on higher-precision INR values. These are text-only changes and need continued native-speaker review.
- DEC-019's VITS training recipe uses gated AI4Bharat Rasa Hindi female-neutral data as a separate baseline speaker. The corpus has not been imported and training has not run.
- The local ASSET-007 adapter accepts a separate owner-attested, checksum-verified local Hindi VITS pack. No real ASSET-007 checkpoint or approved pack is available. The Rasa baseline must never be passed off as ASSET-007.
- The private R5 ASSET-007 archive passed ZIP integrity and all 23 listed checksums. Four VAD phrases are phrase-reviewed; 101 word times are estimates/not-for-training. One source recording and 34.29 seconds of VAD speech are insufficient for target adaptation/training.
- The owner-PC preflight reports Windows 11, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM, 169.99 GiB free storage, no NVIDIA GPU/`nvidia-smi`, and no PyTorch/CUDA in the current tools venv. Coqui TTS 0.22.0 needs an isolated Python 3.10/3.11 environment; Windows installation is unverified.
- The active loaded synthesis runtime remains **NONE**. No genuine CHITRA-generated Hindi WAV, audible naturalness result, ASSET-007 speaker match, Android app or APK has been verified.

## Permission and identity boundary

The local permission JSON is an owner-attestation and private-evidence-hash declaration. It does not independently establish identity, consent, legal rights or model provenance. Human/source review remains mandatory. Model-pack metadata can label a checkpoint ASSET-007; only valid source records and owner listening/identity review can support that claim.

## Project separation

MARK 38 is VAANI S2S; MARK 39 is CHITRA TTS. Never share code, datasets, recordings, transcripts, embeddings, checkpoints, dependencies, runtimes or development logs between them.

## Documentation evidence archive — 2026-12-26

The available CHITRA TTS conversation summaries and user-provided terminal evidence are indexed in `docs/CHAT_HISTORY/`. This archive is a traceability aid, not a new functional requirement and not a full account-wide chat export. It does not change the Hindi-only, local/offline, speaker-rights, privacy or model-acceptance requirements. Dates/times are included only when supported by conversation or file metadata; otherwise marked unavailable.


| CHI-082 | Audit the private ASSET-007 R5 ZIP independently for CRC, checksum coverage, complete manifest inventory, segment WAV format, word-time structure, speaker rights and session-disjoint split readiness | IMPLEMENTED / TESTED with synthetic ZIP fixtures; actual R5 audit BLOCKED | Local validate_asset007_r5_archive.py reports CRC and 23/23 SHA256 list PASS but inventory FAIL: 28 declared, 22 archive data files, 15 missing, 9 unlisted, one size/hash mismatch. Actual R5 remains quarantined; 101 timestamps are estimated, rights are user-attested only, one source session and four transcript review rows remain. No private data committed. |


## CHI-082 post-merge verification — 2026-12-26

PR #77 merged as b49141f38affafb10651197fc5977f928a6d3b4a. GitHub Actions main run #170 passed editable package installation, compile and 224/224 dependency-free tests on Python 3.10 and Python 3.12. The tests use synthetic ZIP fixtures. The actual private R5 ZIP was separately audited locally and remains BLOCKED by its declared inventory mismatch, estimated/unverified word boundaries, transcript disagreement, Hindi-script and permission/session-split gates.
