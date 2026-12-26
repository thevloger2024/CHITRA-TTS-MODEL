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

## Language frontend requirements added 2026-12-26

| ID | Requirement | Initial state | Evidence / acceptance |
|---|---|---|---|
| CHI-038 | Provide deterministic Unicode text normalization and punctuation-preserving sentence segmentation without external runtime services | IMPLEMENTED; CI pending | Unit tests for NFC, Devanagari digits, whitespace and sentence segments |
| CHI-039 | Expand common Hindi/English numbers, decimals, percentages, ISO dates, clock times and currency markers using locale-aware rules | IMPLEMENTED; CI pending | Regression tests for Hindi/English and Indian grouping; ambiguous formats remain outside v1 |
| CHI-040 | Provide Hindi Devanagari grapheme-to-IPA starter rules and reviewed common-word overrides | PARTIAL IMPLEMENTATION; CI pending | Unit tests plus future native-speaker/phonetics review; full schwa deletion and lexicon remain pending |
| CHI-041 | Provide English pronunciation lookup without guessing unsupported words | DEFERRED (Hindi-only scope) | Not included in the active language registry; reconsider only after Hindi quality gates |
| CHI-042 | Provide an extensible locale/lexicon path for mixed and future multilingual input without claiming unimplemented language support | DEFERRED (Hindi-only scope) | Current registry exposes hi-IN only; any additional locale requires a separate owner-approved milestone |
| CHI-043 | Keep language preparation independent from the selected voice/model and do not pass IPA to a backend without an approved input contract | IMPLEMENTED by separation | No synthesis backend exists; integration requires a separate reviewed adapter change |

## Language frontend verification update — 2026-12-26

- CHI-038 text normalization and sentence segmentation: TESTED by the Python 3.10/3.12 CI matrix.
- CHI-039 common number, date/time, currency, decimal and percent expansion: TESTED by the Python 3.10/3.12 CI matrix. Coverage is limited to the documented v1 formats.
- CHI-040 Hindi IPA: PARTIAL IMPLEMENTATION; starter mapping unit tests pass, but full Hindi phonology and native-speaker/phonetics review remain pending.
- CHI-041 English IPA: PARTIAL IMPLEMENTATION; starter dictionary and unknown-word reporting tests pass, but complete English lexicon/G2P is not claimed.
- CHI-042 language routing/custom lexicon extension: basic routing tests pass. Additional language packs are not implemented or claimed.
- CHI-043 model/voice independence: IMPLEMENTED in the optional frontend API; IPA is not implicitly passed to a TTS backend.
- Evidence: GitHub Actions run #28, 54/54 tests passed on Python 3.10 and 3.12. See LOGS/TESTING_HISTORY.md.

## Language frontend v2 expansion — 2026-12-26

| ID | Requirement | Initial state | Evidence / acceptance |
|---|---|---|---|
| CHI-044 | Improve Hindi IPA with curated schwa, conjunct, nukta and nasalization regressions | PARTIAL IMPLEMENTATION | Lexical overrides and conservative fallback tests; native-speaker review and a held-out gold corpus remain required |
| CHI-045 | Convert common Romanized Hindi into Devanagari without silently altering ambiguous/unsupported tokens | DEFERRED (Hindi-only scope) | Romanized-Hindi module removed from active source because fallback transliteration was approximate |
| CHI-046 | Add local Bengali and Tamil starter G2P packs and explicit Marathi Devanagari pack | DEFERRED (Hindi-only scope) | These packs are not exposed or included in the active runtime registry |
| CHI-047 | Prevent Hindi/English number-word rules from being applied to Marathi/Bengali/Tamil without locale data | DEFERRED (Hindi-only scope) | No Marathi/Bengali/Tamil language path is active in this milestone |
| CHI-048 | Keep all language processing dependency-free/offline and keep IPA separate from TTS provider requests | IMPLEMENTED by design | Standard-library-only modules; no external API, model, download or backend added |

## Language frontend v2 verification — 2026-12-26

| ID | Verified state | Evidence / remaining boundary |
|---|---|---|
| CHI-044 | TESTED (code-level) | Hindi lexical schwa, conjunct, nukta and nasal regression tests pass; native-speaker review and a held-out gold corpus remain pending |
| CHI-045 | TESTED (code-level) | Romanized-Hindi common forms, fallback, English preservation and unsupported-token cases pass; transliteration is still approximate for unfamiliar spellings |
| CHI-046 | TESTED (starter packs) | Marathi, Bengali and Tamil routes pass basic tests; locale-specific phonology, lexicons and quality review remain PARTIAL |
| CHI-047 | TESTED | Marathi/Bengali/Tamil numeric/date forms remain unchanged; no Hindi/English number reading is incorrectly borrowed |
| CHI-048 | TESTED (source contract) | No network/API/model dependency added; IPA remains separate from VoiceKit |
- Evidence: GitHub Actions run #42, 70/70 tests PASS on Python 3.10 and 3.12, including compileall. See LOGS/TESTING_HISTORY.md.

  
## Owner language scope correction — 2026-12-26

DEC-015 supersedes the active multilingual direction in DEC-014. CHITRA's only active language pack is Hindi (hi-IN), with Devanagari input. CHI-041, CHI-042 and CHI-045–CHI-047 are deferred, not acceptance work for the current milestone. Latin tokens embedded in Hindi text must be explicitly reported as unsupported. The latest Hindi-only source change needs its own fresh Python 3.10/3.12 CI result; prior v2 CI evidence is historical and must not be reused.
