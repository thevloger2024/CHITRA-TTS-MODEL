# CHITRA Requirements Register

State meanings: PLANNED = documented, not implemented; IMPLEMENTED = source exists; TESTED = named tests passed; VERIFIED = end-to-end evidence reviewed; BLOCKED = a required prerequisite is absent.

| ID | Requirement | Initial state | Evidence / acceptance |
|---|---|---|---|
| CHI-001 | Maintain an independent MARK38 repository and preserve source provenance | IMPLEMENTED | Project registry, source index and change audit |
| CHI-002 | Runtime TTS must operate locally without hosted inference | PLANNED | Airplane-mode cold-start and network-denial test |
| CHI-003 | No hosted TTS API or silent cloud/system-voice fallback | IMPLEMENTED in adapter design | Provider/identity gate tests plus network trace |
| CHI-004 | Preserve ASSET-007 identity; reject mismatched provider | TESTED | Provider contract tests pass in GitHub Actions |
| CHI-005 | Keep private source audio, transcript, keys and generated private speech out of public Git | IMPLEMENTED as repository policy | Ignore rules and repository/artifact scan still required |
| CHI-006 | Require explicit speaker permission and model licence acknowledgement | TESTED | Negative permission/terms tests pass; private provenance review still required before real use |
| CHI-007 | Evaluate IndicF5 as first Hindi reference-conditioning candidate | PLANNED / candidate only | Pinned revision, local inference and comparative report |
| CHI-008 | Preserve research, architecture, risk, roadmap and test evidence | IMPLEMENTED | Imported JARVIS TTS research snapshot |
| CHI-009 | Maintain reproducible Python prototype and dependency-free tests | TESTED | Latest merged main run 51915616345: compile PASS; 44/44 tests on Python 3.10 and 3.12 |
| CHI-010 | Produce valid 24 kHz mono WAV from candidate inference | PLANNED | WAV metadata and listening check after real local inference |
| CHI-011 | Measure Hindi intelligibility, pronunciation, naturalness and speaker similarity independently | PLANNED | Frozen corpus and predeclared listening protocol |
| CHI-012 | Add Hindi normalization, G2P and pronunciation dictionary | PLANNED | Unit and regression corpus |
| CHI-013 | Test long-form, chunk seams, cancellation, malformed audio and reliability | PLANNED | Stress and soak report |
| CHI-014 | Prove inference with network disabled after one-time artifact acquisition | PLANNED | Airplane mode, network trace and cold-start report |
| CHI-015 | Evaluate Android runtime only after desktop candidate passes | PLANNED | ABI/operator/build/device evidence |
| CHI-016 | Publish approved model artifacts only after release gates pass | PLANNED | Provenance, licence, privacy, tests and owner release approval |
| CHI-017 | Consider fine-tuning/custom training only if measurable baseline failure justifies it | PLANNED | Permission-cleared dataset, held-out comparison and rollback |
| CHI-018 | Update plan, registries, tree, changelog, audit and test history with changes | IMPLEMENTED as governance | Same-change-set review |
| CHI-019 | Provide a minimal Windows GUI for an owner-led local Hindi TTS listening test using ASSET-007 | IMPLEMENTED | GUI compiles; unit tests pass; actual inference and owner voice-match review remain pending |
| CHI-020 | Prepare a short local speaker-reference clip without timbre-altering filters and require its exact transcript | IMPLEMENTED | Six helper tests pass; real sample conversion verified at 24 kHz mono PCM; transcript correctness is owner-checked |
| CHI-021 | Provide root-level Windows setup/start entrypoints and allow the GUI to open before model/reference preparation | IMPLEMENTED | PowerShell entrypoints and static contract tests; Windows execution remains unverified until owner-PC launch |
| CHI-022 | Provide local objective diagnostics for a generated CHITRA PCM WAV without claiming speaker similarity | TESTED | New module validates 24 kHz mono PCM_16 and measures duration, peak/RMS, clipping, near-silence and DC offset; covered by six tests in CI run 51915406620 (Python 3.10/3.12) |
| CHI-023 | Maintain a frozen Hindi text-only evaluation corpus for repeatable voice review | IMPLEMENTED | 12 Hindi cases are registered in prototype/python/evaluation; no audio generation or listening result yet |
| CHI-024 | Select model candidates against the ASSET-007 reference-voice requirement | TESTED (research review) | DEC-008 rejects Indic-Speak as a target path because its current card states no voice cloning; IndicF5 remains evaluation-only |
| CHI-025 | Run a frozen Hindi evaluation corpus locally using only the selected, permitted, offline voice backend | TESTED (fake-backend CI) | Runner validates corpus structure, generates private per-case WAVs, writes an atomic diagnostics report and keeps results in ignored local output; five tests pass in CI run 51915406620. Real IndicF5 inference remains blocked pending owner-PC setup/reference. |
| CHI-026 | Provide a complete owner-run Windows testing and human listening acceptance procedure | IMPLEMENTED | TESTING_RUNBOOK.md and blank listening-review template cover setup, one-sample generation, 12-case generation, output privacy and separate human quality/identity checks |
| CHI-027 | Bind the ASSET-007 transcript to the exact selected source recording and crop | IMPLEMENTED | Local SHA-256/source-stat/path/crop fingerprint invalidates prepared state and transcript on any source or selection change; focused unit tests added |
| CHI-028 | Verify pinned IndicF5 model files before local inference | IMPLEMENTED | Windows downloader checks exact 1,402,789,408-byte weight size, creates local manifest for config/model code/weights, and backend verifies SHA-256 before model loading; focused tests added |

## Android application requirements added 2026-12-26

| ID | Requirement | Initial state | Evidence / acceptance |
|---|---|---|---|
| CHI-029 | Deliver native Android tester in Kotlin + Jetpack Compose | PLANNED | Gradle source, successful APK build, emulator and physical-device install |
| CHI-030 | Enforce Liquid Glass as the only UI style | PLANNED | Screen-by-screen review against docs/ARCHITECTURE.md; no futuristic/cyberpunk/HUD/neon/alternate theme |
| CHI-031 | Keep all inference, model loading and audio processing local/offline | PLANNED | Manifest/dependency audit plus cold start and repeated synthesis under airplane mode and OS network denial |
| CHI-032 | Preserve ASSET-007 as sole target identity with no fallback | PLANNED | Locked identity path; missing prerequisites block synthesis; owner listening review rejects mismatch |
| CHI-033 | Integrate the complete pinned IndicF5 graph into an Android-capable runtime | BLOCKED pending export proof | Complete graph and reference conditioning run locally; output compared with desktop baseline |
| CHI-034 | Import/package a versioned model pack with checksum verification | PLANNED | Required files, pinned revision, SHA-256 manifest and corrupt/partial-pack rejection tests |
| CHI-035 | Provide local Hindi text input, generation, playback, private WAV history and diagnostics | PLANNED | UI/instrumented tests and real local synthesis; fake-backend tests are not acceptance |
| CHI-036 | Build and deliver a test APK without committing large/private model assets | PLANNED | Successful APK, size report and install evidence; use Release/Actions artifact if GitHub file limit is exceeded |
| CHI-037 | Validate on POCO M6 5G and retain broad Android compatibility | PLANNED | Actual device/API/build/runtime, latency/RAM/storage/thermal and offline evidence |
