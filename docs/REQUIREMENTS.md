# CHITRA Requirements Register

State meanings: PLANNED = documented, not implemented; IMPLEMENTED = source exists; TESTED = named tests passed; VERIFIED = end-to-end evidence reviewed; BLOCKED = a prerequisite is absent; RETIRED = intentionally removed by owner decision.

| ID | Requirement | Current state | Evidence / acceptance |
|---|---|---|---|
| CHI-001 | Maintain an independent MARK 39 repository and preserve source provenance | IMPLEMENTED | Project registry, source index and change audit |
| CHI-002 | Future runtime TTS must operate locally without hosted inference | PLANNED | Airplane-mode cold-start and network-denial test after a backend is approved |
| CHI-003 | No hosted TTS API or silent cloud/system-voice fallback | TESTED (contract) | VoiceKit rejects a provider that is not offline-only; future provider still requires network-trace evidence |
| CHI-004 | Preserve ASSET-007 identity; reject a mismatched provider | TESTED | Generic provider contract tests pass; real provider verification remains blocked |
| CHI-005 | Keep private source audio, transcript, keys and generated private speech out of public Git | IMPLEMENTED as repository policy | Ignore rules and repository/artifact scan still required |
| CHI-006 | Require explicit speaker permission and candidate licence acknowledgement | BLOCKED | No backend is active; keep rights gates mandatory for any future model |
| CHI-007 | Evaluate IndicF5 as first Hindi reference-conditioning candidate | RETIRED | Owner instruction 2026-12-26; model-specific adapter, runtime, downloads and integration removed from active source |
| CHI-008 | Preserve research, architecture, risk, roadmap and test evidence | IMPLEMENTED | Imported JARVIS TTS research snapshot and append-only historical logs |
| CHI-009 | Maintain reproducible Python contracts and dependency-free tests | TESTED (prior baseline) | Prior main CI run 51915616345 passed 44 tests on Python 3.10 and 3.12; this removal change requires fresh CI |
| CHI-010 | Produce valid Hindi WAV from an approved local candidate | BLOCKED | No active synthesis backend; future end-to-end WAV and listening evidence required |
| CHI-011 | Measure Hindi intelligibility, pronunciation, naturalness and speaker similarity separately | PLANNED | Frozen corpus and predeclared listening protocol; no real samples exist |
| CHI-012 | Add Hindi normalization, G2P and pronunciation dictionary | PLANNED | Unit and regression corpus |
| CHI-013 | Test long-form, chunk seams, cancellation, malformed audio and reliability | PLANNED | Stress and soak report after backend selection |
| CHI-014 | Prove inference with network disabled | BLOCKED | No inference backend is currently selected |
| CHI-015 | Evaluate Android runtime only after desktop candidate passes | BLOCKED | No active model candidate; ABI/operator/build/device evidence must follow model approval |
| CHI-016 | Publish approved model artifacts only after release gates pass | PLANNED | Provenance, licence, privacy, tests and owner release approval |
| CHI-017 | Consider fine-tuning/custom training only if measurable baseline failure justifies it | PLANNED | Permission-cleared dataset, held-out comparison and rollback |
| CHI-018 | Update plan, registries, tree, changelog, audit and test history with changes | IMPLEMENTED as governance | Same-change-set review |
| CHI-019 | Provide the former IndicF5-bound Windows synthesis GUI | RETIRED | GUI and candidate-bound workflow removed; no synthesis GUI currently exists |
| CHI-020 | Prepare a short local speaker-reference clip without timbre-altering filters and require its exact transcript | IMPLEMENTED | Reference helper and local FFmpeg script remain; owner checks transcript correctness |
| CHI-021 | Provide former root-level Windows model setup/start entrypoints | RETIRED | Root setup/start scripts and candidate-specific launch scripts removed |
| CHI-022 | Provide local objective diagnostics for PCM WAV files without claiming speaker similarity | TESTED | Standard-library diagnostics and six synthetic-signal tests retained |
| CHI-023 | Maintain a frozen Hindi text-only evaluation corpus | IMPLEMENTED | 12 Hindi cases; text inputs only, no generated audio |
| CHI-024 | Select future model candidates against ASSET-007 requirements | BLOCKED | Historical assessment is archived; no active candidate is selected |
| CHI-025 | Run a Hindi evaluation corpus through an injected permitted offline backend | TESTED (fake-backend CI only) | Generic runner creates temporary WAV/report fixtures with a fake backend; no real synthesis is claimed |
| CHI-026 | Provide a truthful owner testing procedure | IMPLEMENTED | TESTING_RUNBOOK.md now covers contracts/helpers and states that real synthesis is unavailable |
| CHI-027 | Bind the ASSET-007 transcript to the exact selected source recording and crop | IMPLEMENTED | Local SHA-256/source-stat/path/crop fingerprint invalidates stale preparation state |
| CHI-028 | Verify the retired pinned IndicF5 model files before inference | RETIRED | Candidate-specific model-integrity module and downloader removed |
| CHI-029 | Deliver native Android tester in Kotlin + Jetpack Compose | PLANNED | Gradle source, successful APK build, emulator and physical-device install |
| CHI-030 | Enforce Liquid Glass as the only UI style | PLANNED | Screen-by-screen review against docs/ARCHITECTURE.md |
| CHI-031 | Keep future inference/model loading/audio processing local/offline | PLANNED | Manifest/dependency audit plus cold start and repeated synthesis under airplane mode |
| CHI-032 | Preserve ASSET-007 as sole target identity with no fallback | PLANNED | Locked identity path; missing prerequisites block synthesis |
| CHI-033 | Integrate a complete future approved model graph into an Android-capable runtime | BLOCKED | No approved model candidate; complete graph and reference conditioning must later run locally |
| CHI-034 | Import/package a future approved versioned model pack with checksum verification | PLANNED | Exact source, revision, files, sizes and SHA-256 manifest defined after candidate approval |
| CHI-035 | Provide local Hindi text input, generation, playback, private WAV history and diagnostics | PLANNED | Native UI/instrumented tests and real local synthesis; fake-backend tests are not acceptance |
| CHI-036 | Build and deliver a test APK without committing large/private model assets | PLANNED | Successful APK, size report and install evidence |
| CHI-037 | Validate on POCO M6 5G and retain broad Android compatibility | PLANNED | Actual device/API/build/runtime, latency/RAM/storage/thermal and offline evidence |
| CHI-038 | Select and approve a replacement local TTS candidate before adding implementation | BLOCKED pending owner decision | Written decision must review Hindi fit, speaker conditioning, licence/provenance, offline/runtime feasibility and resource needs |

## Canonical extension requirements (unique IDs; 2026-12-26)

| ID | Requirement | Current state | Evidence / acceptance |
|---|---|---|---|
| CHI-039 | Provide deterministic Unicode text normalization and punctuation-preserving sentence segmentation without external runtime services | TESTED | Hindi/English and script-routing unit tests in the Python 3.10/3.12 CI matrix |
| CHI-040 | Expand supported-locale common numbers, decimals, percentages, dates, times, currency markers and symbols | TESTED (documented formats only) | Regression cases; ambiguous formats and locale-specific gaps are explicit |
| CHI-041 | Provide Hindi Devanagari G2P starter rules and curated pronunciation overrides | PARTIAL / TESTED | Lexicon and grapheme regression tests; full schwa/phonology and native-speaker review remain pending |
| CHI-042 | Provide explicit starter English pronunciation lookup and report unknown words | PARTIAL / TESTED | Limited dictionary and unsupported-token cases; not full English G2P |
| CHI-043 | Provide locale routing and custom lexicon extension without claiming unimplemented speech languages | TESTED (frontend only) | Locale-specific routing/normalization tests; no TTS synthesis claim |
| CHI-040 | Expand Hindi common numbers, decimals, percentages, dates, times, currency markers and symbols | TESTED (documented formats only) | Regression cases for hi-IN; ambiguous formats remain explicit |
| CHI-041 | Provide Hindi Devanagari G2P starter rules and curated pronunciation overrides | PARTIAL / TESTED | Lexicon and grapheme regression tests; full schwa/phonology and native-speaker review remain pending |
| CHI-042 | Provide explicit starter English pronunciation lookup and report unknown words | DEFERRED (Hindi-only scope) | English starter dictionary removed from active runtime due incomplete pronunciation coverage |
| CHI-043 | Provide Hindi-only routing and custom Hindi lexicon extension | TESTED (frontend only; fresh CI pending) | Active registry exposes hi-IN only; other locales are not runtime-supported |
| CHI-044 | Keep language preparation independent from selected voice/model and never pass IPA without an approved input contract | IMPLEMENTED / TESTED | VoiceKit request contract remains unchanged; IPA is diagnostic metadata |
| CHI-045 | Prepare a private local voice dataset from VAD segments with safe paths, hashes and transcript-verification gate | TESTED (local helper) | `chitra_tts/private_dataset.py`; focused unit suite and FFmpeg local smoke test |
| CHI-046 | Bind exact human-verified transcript text to each clip; never promote an unverified draft | BLOCKED for verified labels | Four draft entries remain unverified; phrase-level mapping is not word-level forced alignment |
| CHI-047 | Keep the one-session pilot out of training until sufficient data, leakage-safe splits, permission and model gates pass | BLOCKED | 34.29 seconds from one session; no split, no training authorization, no active backend |
| CHI-048 | Improve Hindi G2P regressions for schwa, conjuncts, nukta and nasalization | PARTIAL / TESTED | Lexical and rule regression tests pass; native-speaker and held-out gold review pending |
| CHI-049 | Convert common Romanized Hindi conservatively and preserve ambiguous/unsupported tokens | PARTIAL / TESTED | Common-form lexicon and fallback tests; spellings remain ambiguous and approximate |
| CHI-050 | Provide starter Marathi, Bengali and Tamil text-to-IPA packs with explicit partial status | PARTIAL / TESTED | Basic script/G2P regression tests; locale phonology, lexicons and native-speaker review incomplete |
| CHI-051 | Prevent Hindi/English number verbalization from being borrowed for Marathi/Bengali/Tamil without locale rules | TESTED | Regression tests confirm unsupported locales preserve numeric forms and warn |
| CHI-049 | Convert common Romanized Hindi conservatively and preserve ambiguous/unsupported tokens | DEFERRED (Hindi-only scope) | Romanized-Hindi transliterator removed from active runtime because fallback spellings were approximate |
| CHI-050 | Provide starter Marathi, Bengali and Tamil text-to-IPA packs with explicit partial status | DEFERRED (Hindi-only scope) | No Marathi, Bengali or Tamil pack is exposed by the active runtime registry |
| CHI-051 | Prevent Hindi/English number verbalization from being borrowed for Marathi/Bengali/Tamil without locale rules | DEFERRED (Hindi-only scope) | No non-Hindi locale is active in this milestone |
| CHI-052 | Keep all frontend processing dependency-free/offline and IPA separate from provider requests | TESTED (source contract) | Standard-library-only modules; no hosted API, model or download added |
| CHI-053 | Provide a read-only candidate-neutral host inventory for Python, CPU, RAM, storage, NVIDIA GPU and PyTorch/CUDA | IMPLEMENTED / TESTED | `training_preflight.py` and Python 3.10/3.12 CI tests |
| CHI-054 | Keep optional audio/data/training utilities isolated from the dependency-free TTS contract package | IMPLEMENTED | Separate `requirements-training-tools.txt`; base `pyproject.toml` dependencies remain empty |
| CHI-055 | Pin a compatible PyTorch/CUDA/TorchAudio stack only after model/runtime approval and host inspection | BLOCKED | Requires named candidate, OS/interpreter/driver compatibility and official version pairing |
| CHI-056 | Verify permission-cleared dataset, data sufficiency, storage, reproducible splits and held-out evaluation before training | BLOCKED | Private owner-controlled multi-session corpus and explicit training rights/evaluation record required |

## Verification and scope notes

- The v2 language feature revision passed its Python 3.10 and 3.12 CI checks. This is code/unit-test evidence only; native-speaker quality, complete language coverage and generated speech are not verified.
- The training-preflight feature revision passed its Python 3.10 and 3.12 CI checks. The owner's actual host/GPU was not inspected by this CI job.
- No model candidate, synthesis backend, checkpoint, real TTS inference, speaker-similarity result, Android build or training run is claimed.

## Natural voice and prosody requirements added 2026-12-26

| ID | Requirement | Initial state | Evidence / acceptance |
|---|---|---|---|
| CHI-057 | Carry validated loudness and emotion controls in the model-independent voice request while preserving existing rate/pitch controls | TESTED | ProsodySettings validation and VoiceRequest backward-compatible defaults |
| CHI-058 | Produce deterministic sentence-level prosody metadata with exact source-text preservation and punctuation-aware intonation | TESTED | 12 focused unit tests; Python 3.10/3.12 repository CI |
| CHI-059 | Plan adjustable natural pauses at commas, clauses, sentences, lines and paragraph breaks | TESTED as metadata | Pause-position/duration and scaling tests; actual silence insertion remains backend-dependent |
| CHI-060 | Provide opt-in breath-placement metadata without synthesizing or claiming natural breath audio | TESTED as metadata | Disabled-by-default markers and long-segment/paragraph tests; actual breath audio remains BLOCKED |
| CHI-061 | Verify human-like acoustic quality and audible pitch/speed/loudness/emotion control with an approved local backend and human review | BLOCKED | Approved backend, real offline Hindi WAV, listening review and reproducible quality evidence required |

## Natural voice verification update — 2026-12-26

- CHI-057 through CHI-060 are tested at the request/metadata-contract level.
- GitHub Actions run #48 verified the earlier 11-test version on Python 3.10 and 3.12; the 12-test CRLF-corrected version is verified separately in TESTING_HISTORY after run #54.
- CHI-061 remains BLOCKED. Source CI does not synthesize speech or verify audible naturalness, real breathing, ASSET-007 similarity, or acoustic emotion/pitch/loudness effects.

## Combined-branch verification update — 2026-12-26

- After synchronizing with current main, GitHub Actions run #56 on merge commit d68ae4d3fc6641fe2ddcc1e8d8d2beef8e440188 passed both Python 3.10 and 3.12 compile/unit-test jobs.
- CHI-057 through CHI-060 remain TESTED at source/metadata-contract level; CHI-061 remains BLOCKED until approved local inference and human listening validation.

## Hindi-female first-model requirements — 2026-12-26

| ID | Requirement | Current state | Evidence / acceptance |
|---|---|---|---|
| CHI-063 | First deliverable is Hindi-only female neutral-speech model; defer English and other languages | IMPLEMENTED as owner scope | DEC-019 and Hindi-female training document |
| CHI-064 | Acquire only licence-cleared Hindi female neutral speech from pinned Rasa revision | BLOCKED | Importer exists; owner must accept gated Hugging Face conditions and authenticate |
| CHI-065 | Keep train, validation and held-out test splits separate; record audio hashes and provenance | IMPLEMENTED in importer; execution pending | Local manifest and separate metadata files after full import |
| CHI-066 | Train VITS from random initialization with grapheme coverage for Hindi script | IMPLEMENTED as training script; NOT RUN | Local Coqui recipe; checkpoint and held-out tests required |
| CHI-067 | Cover vowels, consonants, matras, nukta forms, nasal marks, conjuncts and barakhadi prompts | IMPLEMENTED as inventory/script | Unit tests and real acoustic coverage still require verification |
| CHI-068 | Keep Rasa baseline speaker separate from ASSET-007 and never claim identity equivalence | IMPLEMENTED as pipeline guard/documented gate | Separate speaker provenance and later target-speaker adaptation |
| CHI-069 | Keep dataset files, transcripts, tokens, checkpoints and logs outside public Git | IMPLEMENTED as repository policy | Ignore rules plus repository/artifact scan |

## Verification and scope notes

- The v2 language feature revision passed its Python 3.10 and 3.12 CI checks. This is code/unit-test evidence only; native-speaker quality, complete language coverage and generated speech are not verified.
- The training-preflight feature revision passed its Python 3.10 and 3.12 CI checks. The owner's actual host/GPU was not inspected by this CI job.
- No model candidate, synthesis backend, checkpoint, real TTS inference, speaker-similarity result, Android build or training run is claimed.


## Owner language scope correction — 2026-12-26

DEC-017 supersedes the active multilingual direction recorded in DEC-015. Only Hindi (hi-IN) in Devanagari is active. English, Romanized Hindi, Hinglish, Marathi, Bengali and Tamil are deferred rather than presented as working languages. Latin tokens embedded in Hindi text must be reported as unsupported. Fresh Python 3.10/3.12 CI is required for this reduced source state; earlier v2 CI is not evidence for the current Hindi-only code.
## Inference engine requirements added 2026-12-26

| ID | Requirement | Initial state | Evidence / acceptance |
|---|---|---|---|
| CHI-038 | Provide deterministic Unicode text normalization and punctuation-preserving sentence segmentation without external runtime services | IMPLEMENTED; CI pending | Unit tests for NFC, Devanagari digits, whitespace and sentence segments |
| CHI-039 | Expand common Hindi/English numbers, decimals, percentages, ISO dates, clock times and currency markers using locale-aware rules | IMPLEMENTED; CI pending | Regression tests for Hindi/English and Indian grouping; ambiguous formats remain outside v1 |
| CHI-040 | Provide Hindi Devanagari grapheme-to-IPA starter rules and reviewed common-word overrides | PARTIAL IMPLEMENTATION; CI pending | Unit tests plus future native-speaker/phonetics review; full schwa deletion and lexicon remain pending |
| CHI-041 | Provide English pronunciation lookup without guessing unsupported words | PARTIAL IMPLEMENTATION; CI pending | Starter lexicon tests; unsupported Latin words must be returned explicitly |
| CHI-042 | Provide an extensible locale/lexicon path for mixed and future multilingual input without claiming unimplemented language support | IMPLEMENTED; CI pending | Locale routing and custom-lexicon tests; each new locale needs its own rules and corpus |
| CHI-043 | Keep language preparation independent from the selected voice/model and do not pass IPA to a backend without an approved input contract | IMPLEMENTED by separation | No synthesis backend exists; integration requires a separate reviewed adapter change |

## Language frontend verification update — 2026-12-26

- CHI-038 text normalization and sentence segmentation: TESTED by the Python 3.10/3.12 CI matrix.
- CHI-039 common number, date/time, currency, decimal and percent expansion: TESTED by the Python 3.10/3.12 CI matrix. Coverage is limited to the documented v1 formats.
- CHI-040 Hindi IPA: PARTIAL IMPLEMENTATION; starter mapping unit tests pass, but full Hindi phonology and native-speaker/phonetics review remain pending.
- CHI-041 English IPA: PARTIAL IMPLEMENTATION; starter dictionary and unknown-word reporting tests pass, but complete English lexicon/G2P is not claimed.
- CHI-042 language routing/custom lexicon extension: basic routing tests pass. Additional language packs are not implemented or claimed.
- CHI-043 model/voice independence: IMPLEMENTED in the optional frontend API; IPA is not implicitly passed to a TTS backend.
- Evidence: GitHub Actions run #28, 54/54 tests passed on Python 3.10 and 3.12. See LOGS/TESTING_HISTORY.md.

## Transcript and training status — 2026-12-26

| Requirement | Updated state | Evidence |
|---|---|---|
| CHI-040 — Exact transcript for each clip | BLOCKED for verified labels; provisional owner-supplied draft preserved | Private dataset stores draft separately; `text` remains null and all four `verified` flags remain false |
| CHI-041 — Training-ready permission-cleared corpus | BLOCKED | One 34.29-second session, four coarse VAD windows, no session split, no training-specific rights re-review and no approved model candidate |

No training run has been started. These states must not be changed to TESTED/VERIFIED based solely on draft text or audio-file format checks.
## Hindi-only product requirements

| ID | Requirement | Current state | Evidence / acceptance |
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
