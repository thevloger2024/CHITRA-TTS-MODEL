# Testing History

## 2026-12-26 — First CI attempt and correction
- Workflow run #1: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51905259112
- Commit: 18efd50509edec51b85b2f9601e0d3a1871743a0.
- Python 3.10 and 3.12 jobs both stopped in Set up Python; compile and unit-test steps were skipped.
- Cause: malformed literal matrix-version expression in the initial workflow YAML.
- Correction: commit 6dc2fb9097295ec7eb35931401f4886c12847820 fixed the Python matrix expression and tightened the Windows runner's explicit permission/terms switches.

## 2026-12-26 — Successful GitHub Actions verification
- Workflow run #2: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51905332140
- Tested commit: 6dc2fb9097295ec7eb35931401f4886c12847820.
- Result: completed / success.
- Python 3.10 job: compileall PASS; unittest PASS, 24 tests.
- Python 3.12 job: compileall PASS; unittest PASS, 24 tests.
- Total: 48 successful test executions across the two interpreter versions.
- Covered contracts, fail-closed speaker-permission/model-terms gates, unavailable model/reference/transcript conditions, unsupported English request handling, local-only flags, WAV helper validation and provider identity/network/rights checks.

## Not tested by this CI run
- Actual IndicF5 inference or model download.
- ASSET-007 voice similarity, intelligibility or naturalness.
- End-to-end offline inference with OS networking disabled.
- Hindi normalization/G2P acceptance corpus.
- Android export/runtime/build/device playback.
- Public repository secret/artifact scan beyond the committed ignore and policy rules.

Do not interpret the contract-test pass as evidence of a trained CHITRA model, real speech synthesis, speaker similarity or Android readiness.


## 2026-12-26 — Basic tester and reference-helper local checks
- `py_compile`: tester GUI and reference helper PASS (Python 3.13 local validation only).
- Reference-helper tests: 6/6 PASS.
- FFmpeg integration check on the private 36.63 second source: a selected 8 second crop produced an 8.25 second, mono 24 kHz PCM_16 WAV with the 0.25 second tail pad.
- The personal package also includes a ready 10 second prompt WAV derived from the supplied OGG.
- Not tested: Windows GUI interaction, Python 3.10 dependency installation on the owner PC, 1.4 GB (about 1.31 GiB) model download, first IndicF5 inference, offline network trace, reference transcript correctness or voice similarity.


## 2026-12-26 — PR #1 GitHub Actions verification
- Run: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51909559110
- Python 3.10: compile PASS; unittest PASS, 30 tests.
- Python 3.12: compile PASS; unittest PASS, 30 tests.
- Added coverage includes reference-duration probing, reference-length bound, negative start rejection, source-duration boundary, overwrite protection and same-source/output protection.
- These are source/contract/helper tests only. They do not perform IndicF5 inference or assert ASSET-007 speaker similarity.


## 2026-12-26 — Post-merge main branch verification
- Run: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51909645808
- Merged code commit: 6949f00de76e5df932abacb473ac6aa9587b7298.
- Python 3.10: compile PASS; unittest PASS, 30 tests.
- Python 3.12: compile PASS; unittest PASS, 30 tests.
- Both main-branch jobs completed successfully.
- This does not substitute for a real IndicF5 model load, generated speech or owner listening evaluation.


## 2026-12-26 — Final main-branch tester revision verification
- Run: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51909845707
- Tester model-size display correction commit: b5d3884be9db1caceda0f15dc96e3ce14c1ba63d.
- Python 3.10 and 3.12 both completed successfully; 30 tests PASS in each job.


## 2026-12-26 — Windows tester startup reliability change
- Added three static contract tests for root setup/start path resolution, Windows PowerShell 5.1 compatibility, no execution-policy bypass/admin elevation, and GUI launch without a pre-existing model/reference WAV.
- First run: Python 3.12 found a test-only assertion mismatch; 32 other tests passed. The path assertion was corrected to match nested PowerShell Join-Path expressions.
- Final latest-head run: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51912577621.
- Python 3.10: compile PASS; unittest PASS (33 tests).
- Python 3.12: compile PASS; unittest PASS (33 tests).
- The repeated run 51912569533 also passed both interpreter jobs on the then-current code head.
- Actual Windows execution, App Control compatibility, first IndicF5 inference, offline network trace and ASSET-007 voice-match listening remain NOT TESTED.


## 2026-12-26 — First PR #2 CI assertion correction
- Workflow run: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51912436455.
- Python 3.12: compile PASS; 32 tests PASS, one new static path assertion FAILED because the test expected a combined path literal while the PowerShell script intentionally composes it with nested Join-Path calls.
- Corrected the static test to assert the actual two-step path construction; implementation behavior was not changed by this correction.
- Python 3.10 run was still in progress when this correction was recorded; the rerun must pass both interpreter jobs before merge.


## 2026-12-26 — Follow-up static assertion fix
- Re-inspection showed the first attempt to rewrite the new test assertion had not replaced the stale expectation; the existing test file still expected a combined path literal.
- Rewrote the test file to assert the actual nested Join-Path expressions used by both root entrypoints.
- This is a test-only correction; no implementation paths or runtime behavior changed.
- Latest-head CI is required before this PR can be merged.


## 2026-12-26 — Offline WAV diagnostics and candidate reassessment batch
- Added six audio-diagnostics tests using deterministic synthetic PCM data for valid output metadata, empty WAV, wrong sample rate, stereo rejection, clipping detection and silent WAV reporting.
- Added five Hindi evaluation-runner tests for full fake-backend corpus execution, private report creation, duplicate-ID rejection, non-Hindi corpus rejection, unavailable voice blocking, and continuation after an individual case failure.
- Added a 12-case Hindi text-only evaluation corpus; this is an input asset, not a test result.
- Added the GUI-level WAV diagnostics view; it reports objective file/audio properties only and explicitly does not claim intelligibility, naturalness or speaker similarity.
- GitHub Actions run: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51915406620 — compile PASS and unittest PASS, 44 tests on Python 3.10 and 44 tests on Python 3.12.
- The 44 tests include the six WAV diagnostics tests and five fake-backend evaluation-runner tests.
- These are source/contract/helper tests only. They do not download IndicF5, perform real synthesis, or approve ASSET-007 speaker similarity.
- No real IndicF5 inference or private voice review occurred in this work session.
- Added owner-facing `docs/TESTING_RUNBOOK.md` and blank `docs/TESTING_LISTENING_REVIEW_TEMPLATE.md`; the template must be copied into ignored local output before private notes are entered.



## 2026-12-26 — Post-merge main verification (PR #4)
- Main commit: f677965506e1434fd7b5c45ab52b17c6e18278b9.
- GitHub Actions run: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51915616345.
- Python 3.10: compile PASS; unittest PASS, 44 tests.
- Python 3.12: compile PASS; unittest PASS, 44 tests.
- Both main-branch jobs completed successfully.
- These automated tests use fake/test backends and synthetic PCM fixtures; no real IndicF5 weights were downloaded by CI, and no ASSET-007 sample, speaker-similarity or offline network-blocking result is claimed.


## 2026-12-26 — Reference integrity and pinned model verification batch
- Added three reference-selection fingerprint tests (crop changes, source content changes and invalid/missing input).
- Added six model-integrity tests (pinned manifest, same-size tampering, file-size changes, wrong revision, missing custom model code and absent manifest).
- Added two backend tests for manifest-required fail-closed state and modified-weight rejection before model load.
- Added four Windows contract tests for x64/tool/disk preflight, model revision/size/hash manifest, environment freeze and GUI transcript invalidation.
- CI result: pending; no real IndicF5 download or inference was performed in CI.

## 2026-12-26 — Latest main CI recheck before Android handoff
- GitHub Actions run: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51928457255.
- Both Python 3.10 and Python 3.12 workflow jobs completed successfully; compile and dependency-free contract-test steps passed.
- This is Python source/contract evidence only. It does not test real IndicF5 inference, ASSET-007 similarity, Android export, Kotlin/Gradle, APK installation or mobile offline operation.

## 2026-12-26 — Android handoff planning only
- No Android source/build/test was run during the architecture and prompt documentation update.
- No APK, ONNX/LiteRT/ExecuTorch export, model pack or device inference result was generated.
- Android acceptance remains NOT TESTED; M7-A through M7-F must be evidenced separately.


## 2026-12-26 — MARK 39 identity-documentation correction
- Documentation read-back from the task branch: pending final branch verification.
- Python compile/unit tests: NOT RUN (no Python source changed).
- Android build/device checks: NOT RUN (no Android source or APK changed).
- IndicF5 model inference / ASSET-007 listening review / offline inference: NOT RUN; this task changes numbering documentation only.
- GitHub Actions: pending PR checks; no CI pass is inferred from prior runs.


## 2026-12-26 — Post-edit identity documentation read-back
- Confirmed the current project identity is MARK 39 in README.md, AGENTS.md, PROJECT_RULES.md, MARK_PROJECT_REGISTRY.md, docs/MASTER_PLAN.md and requirement CHI-001.
- Confirmed MARK 38 remains assigned to VAANI S2S MODEL in its separate repository.
- Documentation read-back from branch `docs/correct-chitra-mark39-identity-20261226`: PASS.
- Python compile/unit tests, Android build/device tests, IndicF5 inference and ASSET-007 listening: NOT RUN / NOT APPLICABLE to a documentation-only numbering correction. No source or model files were changed.
- PR #6 remains open and unmerged; no release or deployment occurred.


## 2026-12-26 — IndicF5 active integration retirement batch
- Removed model-specific backend, model-integrity code, setup/download scripts, synthesis example, Windows GUI/launchers and their model-bound tests.
- Retained generic provider/VoiceKit, local I/O, reference helper, audio diagnostics, corpus and fake-backend evaluation tests.
- Updated evaluation runner to remove Hugging Face-specific offline environment setup; future backends must enforce their own offline-only contract and pass VoiceKit validation.
- New GitHub Actions result: PENDING. Do not report this change as tested until both Python matrix jobs complete.
- No model was downloaded and no speech synthesis was run.


## 2026-12-26 — Owner-requested IndicF5 retirement PR verification
- Pull request: https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/7.
- GitHub Actions run 51958540971 tested commit `90ee2685a08c49fee5376811325853bff70164d9`.
- Python 3.10: compile source/tests PASS; dependency-free contract/unit tests PASS.
- Python 3.12: compile source/tests PASS; dependency-free contract/unit tests PASS.
- The CI run covers the source deletion, retained contracts/utilities, generic local I/O helper, updated evaluation runner and corrected compile target paths.
- Subsequent changes to the Python distribution name (restored to the pre-existing `chitra-tts-prototype` package identity) and Git sync documentation do not alter source/test logic; no Python code changed after the passing CI head.
- No model download, real TTS inference, ASSET-007 listening, Android build/inference or APK test was performed.

## 2026-12-26 — Post-merge MARK 39 IndicF5 retirement verification
- Main commit: `8e2229a765b4f232e3abd0c7859aaf9b613cdd40`.
- GitHub Actions run 51958744562 completed successfully.
- Python 3.10: compile PASS; dependency-free unit tests PASS.
- Python 3.12: compile PASS; dependency-free unit tests PASS.
- These tests validate retained contracts/helpers and fake-backend evaluation paths only. They do not prove model inference, speech quality, speaker similarity, Android build or on-device TTS.

## 2026-12-26 — Private voice dataset helper
- Environment: local Python 3.13.5 container runtime; FFmpeg available on PATH.
- Command: `python -m unittest discover -s tests -p test_private_dataset.py -v`.
- Result: PASS — 5 tests covering valid manifest ordering, path traversal rejection, duplicate segment rejection, human-verified transcript inclusion and unknown transcript rejection.
- Command: `python -m compileall -q chitra_tts scripts tests`.
- Result: PASS — changed Python source and tests compiled.
- Local media smoke test: PASS — four VAD clips converted to mono 24 kHz signed PCM-16 WAV; total duration 34.29 seconds; output format validated; no clipping-threshold samples detected.
- Full repository test suite and GitHub Actions: PENDING PR verification. No ASR, transcript accuracy, real model inference, training, speaker similarity or Android tests were performed.
## 2026-12-26 — Language frontend v1 tests added
- Added test_language_frontend.py for script routing, Devanagari digits, Hindi/English numbers, Indian currency grouping, decimal and percent expansion, ISO date/time wording, symbol/punctuation preservation, Hindi IPA overrides/rules, English starter lexicon, custom lexicon entries and unknown-word fail-explicit behavior.
- Local result: pending execution in the supported Python 3.10/3.12 CI matrix.
- These are frontend unit tests only. They do not verify speech synthesis, pronunciation quality with native speakers, model compatibility, voice identity or Android support.

## 2026-12-26 — Language frontend PR verification status
- PR #8 head: 4abce973c424b60110b48e047dcc7d1c1ade5057.
- GitHub Actions workflow-run query returned zero runs and commit check-runs returned zero; no CI PASS is recorded for this change.
- A local clone/test attempt was blocked because this execution environment could not resolve github.com. Compilation and the new 14 frontend unit tests therefore remain pending.
- This is not a synthesis test. No approved backend exists; real audio generation, language-quality review and Android validation remain blocked/planned.

## CI verification completed — Language frontend v1 (2026-12-26)
- Workflow run #28: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51960044243
- Tested source commit: 0aeb34cced0c70e0cf3ef165f74c368f8bad32a1.
- Python 3.10: compileall PASS; unittest PASS, 54 tests.
- Python 3.12: compileall PASS; unittest PASS, 54 tests.
- Both jobs and the complete workflow concluded SUCCESS. The 14 new language frontend tests passed on both versions.
- This verifies Python source/contracts and deterministic frontend unit cases only. It does not establish native-speaker pronunciation quality, complete multilingual coverage, model compatibility, TTS inference, speaker similarity or Android support.

## 2026-12-26 — Provisional transcript retention safety test
- Added a test that an unverified owner-supplied draft is preserved in annotation metadata but omitted from the verified transcript map.
- Local verification against the working patch: 6 focused private-dataset unit tests PASS; compileall PASS; local FFmpeg conversion generated four valid 24 kHz mono PCM-16 WAVs and retained all four draft entries as unverified.
- GitHub Actions for the new PR head: pending at the time of this log entry. The CI result must be checked before marking the branch fully tested.
- No acoustic transcript verification, real TTS inference, training/fine-tuning, speaker similarity or Android tests were performed.
## 2026-12-26 — Hindi-only pipeline source tests (pending CI)
- Added tests for strict rejection of English/Hinglish/other scripts, Hindi number/date/time/currency/unit normalization, Hindi G2P/akshara mapping and VoiceKit integration.
- The fake backend test double checks that the prepared backend request carries normalized Devanagari Hindi and a non-empty Hindi phone sequence.
- Local execution and GitHub Actions for this new head: PENDING. Do not mark TESTED until both Python 3.10 and 3.12 jobs pass.
- No neural model, vocoder, real inference, training, speaker similarity or Android build was run.

## 2026-12-26 — Strict Hindi-only pipeline CI verification
- Pull request #13 source head: 7840308da34ddb8316361d206e186fea465c851f.
- GitHub Actions run #49: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51963149931.
- Python 3.10: compile step PASS; dependency-free contract/unit-test step PASS.
- Python 3.12: compile step PASS; dependency-free contract/unit-test step PASS.
- The tests cover strict Hindi-only script/locale rejection, normalization, Hindi phoneme metadata and VoiceKit preparation through a fake backend.
- These checks establish source and contract behaviour only. They do not establish complete Hindi pronunciation accuracy, a trained acoustic model/vocoder, real speech generation, speaker similarity, training readiness or Android inference.


## 2026-12-26 — Language frontend v2 feature checks

- PR: #11 — https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/11.
- Tested commit: 3d2430689a4f34ab07497c469797ebd2b03f6cca.
- GitHub Actions run #44 / 51961992163: SUCCESS.
- Python 3.10: compile PASS; unittest PASS, 62 tests.
- Python 3.12: compile PASS; unittest PASS, 62 tests.
- Added coverage checks Linux memory parsing, nvidia-smi parsing, host-report aggregation with mocked hardware and missing workspace failure.
- Actual owner PC GPU, NVIDIA driver, CUDA-enabled PyTorch, model training, data access and speech inference: NOT TESTED.

- Tested feature revision: `d9f86ccffab81f5857fb1a168c16dac2467f87de`.
- GitHub Actions run: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51961924144.
- Python 3.10 and Python 3.12 jobs completed successfully.
- Scope: frontend normalization, Hindi lexical G2P regressions, Romanized-Hindi conversion, starter Indic G2P packs and unsupported-token behavior.
- These are code/unit tests; native-speaker pronunciation review, held-out locale corpus, real TTS and speaker similarity remain unverified.

## 2026-12-26 — Candidate-neutral training host preflight feature checks

- Tested feature revision: `9886010db8fe1f6d530014b50e729e601dbbf735`.
- GitHub Actions run: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51962111731.
- Python 3.10 and Python 3.12 jobs completed successfully.
- Scope: deterministic parser and read-only host inventory tests; optional tooling profile kept separate from the base package.
- The CI host is not the owner's training computer. Real GPU/CUDA availability, model selection, data rights and training remain blocked.

## 2026-12-26 — Combined main verification

- The combined integration commit is expected to trigger the repository Python 3.10/3.12 workflow.
- Until that workflow completes successfully, the integrated main state is CI-PENDING. Earlier feature-branch checks do not substitute for the combined-main run.
- No real model inference, generated WAV, speaker-similarity, Android, or training result is claimed.

## 2026-12-26 — Natural voice prosody CI verification

- Initial natural voice revision: PR #12; GitHub Actions run #48 passed on Python 3.10 and 3.12.
- Windows CRLF line/paragraph classification regression was then corrected; the final prosody suite contains 12 tests.
- Final code revision tested: e6bb6806c93762faa29ebe3e651a7457dbf6bb19.
- GitHub Actions run #54: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51963338115 — SUCCESS.
- Python 3.10: compile source/tests PASS; complete dependency-free unittest suite PASS.
- Python 3.12: compile source/tests PASS; complete dependency-free unittest suite PASS.
- The 12 prosody tests passed on both Python versions as part of the full suite.
- This verifies source/contracts and deterministic metadata only. No speech WAV, real synthesis, ASSET-007 listening review, naturalness/emotion accuracy, breath audio or Android inference was performed.

## 2026-12-26 — Synchronized Natural Voice branch CI

- Synchronized branch commit: d68ae4d3fc6641fe2ddcc1e8d8d2beef8e440188.
- Current main parent: bf3e1b343fca3a398ea27fc1c69aef5a514b1e1b.
- GitHub Actions run #56: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51963745902 — SUCCESS.
- Python 3.10 and Python 3.12 compile and complete dependency-free unittest jobs both passed.
- This is the final source/contract check on the synchronized PR branch; it does not include speech generation, acoustic naturalness, breath audio, speaker similarity or Android inference.

## 2026-12-26 — Hindi-female training preparation source verification

- Added focused Hindi inventory tests and local importer/trainer scripts.
- Static API reference checked against Coqui TTS v0.22.0 VITS recipe/config/data-loader source.
- GitHub Actions for this feature commit: pending; update only with actual CI results.
- Dataset import was not executed because the Hugging Face dataset files are gated and owner acceptance/token are not available in this session.
- VITS training, generated audio, WER/CER, human pronunciation review, ASSET-007 similarity and Android offline inference: NOT RUN.
## 2026-12-26 — Hindi-only scope correction: fresh verification pending

- Replaced multilingual frontend tests with Hindi-only tests for Devanagari routing, Hindi numbers/dates/currency, lexical schwa cases, conjunct/nukta/nasalization and explicit unsupported-token handling.
- Removed the active Romanized-Hindi module and non-Hindi runtime packs.
- Earlier v2 CI runs verified the previous multilingual implementation only; they are not evidence for the current Hindi-only head.
- Current Hindi-only compile/unit-test CI: PENDING.
- Native Hindi speaker/phonetics review, held-out pronunciation accuracy, TTS inference and Android tests: NOT RUN / BLOCKED.
## 2026-12-26 — Inference engine contract tests added

- Added `tests/test_inference_engine.py` for no-backend fail-closed behavior, missing/unverified/network-dependent runtime rejection, complete-WAV framing and metadata checks, metrics, ordered streaming, first-chunk timing, no-fallback behavior, invalid chunk/frame handling and lifecycle delegation.
- The new test provider and generated WAV fixture are deterministic test doubles; they are not a speech model or generated voice samples.
- Compile and full Python 3.10/3.12 GitHub Actions matrix: PENDING at this log entry.
- Real local inference, actual streaming, ASSET-007 listening, latency benchmarking and Android tests: NOT RUN; no approved backend exists.


## 2026-12-26 — Inference engine CI verification

- GitHub Actions workflow run #59: SUCCESS.
- Python 3.10: compile source/tests and dependency-free contract tests both SUCCESS.
- Python 3.12: compile source/tests and dependency-free contract tests both SUCCESS.
- PR: https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/14.
- This verifies the model-neutral interface and test doubles only. Real model synthesis, real streaming audio, first-audio hardware latency, model artifact hashing by a concrete adapter, ASSET-007 listening and Android inference remain NOT TESTED/BLOCKED.


## 2026-12-26 — Main-branch post-merge verification

- GitHub Actions push run #61 on merge commit `d06778b83f18a13fa363511749688a1cce98bb37`: SUCCESS.
- Python 3.10 and Python 3.12: compile source/tests and dependency-free contract tests both SUCCESS.
- This confirms the merged model-neutral inference contract on main. It does not test a real model/provider or claim generated speech.

## 2026-12-26 — Training dependency profiles split

- Simplified requirements-training-tools.txt to minimal local preparation packages.
- Isolated SciPy/librosa and TensorBoard into separate optional requirements files.
- This changes requirements/documentation only; no local Windows installation or package-index diagnostic was executed by the repository automation.
- The 62/62 Python 3.10/3.12 unit-test evidence from run #44 remains valid for source code; this profile split awaits the PR's subsequent CI run.
- This changes requirements/documentation only; no local Windows installation or package-index diagnostic was executed by repository automation.
- The earlier Python 3.10/3.12 CI evidence remains valid for unchanged source; this requirements split awaits the follow-up PR CI run.

## 2026-12-26 — Maya 2 Native public-source evaluation

- Reviewed the model card, source repository, engine documentation and voice-cloning example.
- Documentation-only checks: candidate identity, Hindi support, reference conditioning inputs, runtime prerequisites, memory measurements, public license declarations, component licenses, training-data disclosure and advertised natural-voice controls.
- No code was changed; therefore no Python unit/compile test was run for this documentation-only batch.
- Owner PC/GPU inventory, immutable artifact pin/checksum verification, complete dependency license scan, offline cold-start, model inference, Hindi corpus audio evaluation, ASSET-007 speaker comparison and human listening review: NOT RUN / BLOCKED.
- No model weights or private media were downloaded or used.


## 2026-12-26 — Main Hindi pipeline repair CI verification

- Tested main commit: `0e0b7867027cd87c093ec798baa5ab91010ecf71`.
- GitHub Actions workflow run #85: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51967157882.
- Python 3.10: compile source/tests PASS; dependency-free unit tests PASS.
- Python 3.12: compile source/tests PASS; dependency-free unit tests PASS.
- This verifies the current Hindi-only frontend/VoiceKit/inference contract source and its fake-backend tests. It does not download Rasa audio, run VITS training, generate speech, validate an ASSET-007 voice match, or verify Android inference.


## 2026-12-26 — Backend adapter contract tests and CI status

The current-main commit e65c1f82ae6de10c72ff173d55f14aadef03f18c previously failed the Python compile step on both Python 3.10 and 3.12 in five source files; the unit-test step was skipped. The feature branch incorporates the subsequent main-branch syntax repairs and the latest Hindi frontend/VoiceKit changes before adding the backend.

Added tests with an injected fake Coqui synthesizer and a temporary test-only pack. Coverage includes local bundle metadata, SHA-256 verification before loader invocation, ASSET-007-only identity, permission fail-closed behavior, VITS character-input config, rate duration scaling, WAV assembly and explicit rejection of unsupported pitch/emotion/breathing. These tests do not install or execute Coqui, do not use trained weights and do not demonstrate acoustic quality or speaker similarity.

Fresh GitHub Actions results for the final feature-branch head must be checked before marking CI passed. Real Coqui runtime integration, actual ASSET-007 model inference and offline performance are still untested.


## GitHub Actions run #88 — 2026-12-26 — backend integration result

Run: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51968060367  
Checked commit: ce77eb53b71726c761a97cc69bf8a422104eb473  
Python matrix: 3.10 and 3.12.

Both jobs passed the compile step. The 9 tests in test_local_vits_backend.py passed, including pack metadata/load, local runtime attestation, generated PCM-16 WAV from a test-only fake synthesizer, rate scaling, ASSET-007 permission gate, checkpoint tamper detection, wrong-speaker rejection and unsupported phoneme config rejection. These tests do not execute Coqui or real model weights.

The full unit-test step failed in both matrix jobs: 149 tests ran, 147 passed and 2 Rasa dataset validation assertions failed because expected English phrases are case-sensitive and do not match the raised error wording. The two failing assertions are test_held_out_test_cannot_be_marked_as_training_data (expected "held-out test"; message starts "Held-out test") and test_path_traversal_is_rejected (expected "safe wavs"; message uses the Hindi phrase "सुरक्षित wavs"). Compile and backend-specific tests are therefore PASS; overall CI remains FAIL until those validator message/test expectations are reconciled and the suite reruns.
## 2026-12-26 — Rasa corpus integrity gate tests

- Added dependency-free test fixtures that create temporary mono PCM-16 WAVs at the required sample rate.
- Added checks for valid manifest/CSV/WAV matching, SHA-256 tampering, metadata mismatch, Latin/Hinglish transcripts, path traversal and held-out test protection.
- CI on Python 3.10 and 3.12 is pending for this change set.
- These tests validate importer/trainer safeguards only; they are not evidence of a downloaded corpus, TTS training, speech quality or speaker similarity.


## 2026-12-26 — Cleanup and VITS compatibility regression tests (PR branch)

- Added two tests for inference fake-backend TemporaryDirectory cleanup: explicit close and garbage-collection cleanup.
- Added three dependency-free tests for the VITS TTS 0.22.0 Python compatibility gate: Python 3.10/3.11 accepted; Python 3.12 and incomplete version tuple rejected.
- These tests have not yet been executed in owner environment or CI at this log entry. Do not report them as passing until the new PR workflow is green.
- The owner's previous local result remains: compileall PASS; 133/133 tests PASS on Python 3.12.10, with ResourceWarning notices from fake temporary directories; this predates the cleanup patch and latest Rasa-validator tests.


## 2026-12-26 — Main CI #91 failure diagnosis and assertion fix

- Inspected the failed Python 3.10 and 3.12 jobs on main commit `65f07f0`: compile steps passed and 139 tests ran; one Rasa-validator test failed only because the regex expected lowercase `held-out test` while the correct error begins with uppercase `Held-out test`.
- Updated the assertion to use a case-insensitive regex. This changes no validator behavior or safety gate.
- The same run still showed the fake-backend `TemporaryDirectory` ResourceWarnings. Deterministic close/GC cleanup is included in this PR branch.
- Re-run CI on this branch is pending; do not mark either correction TESTED until both Python matrix jobs pass.

## GitHub Actions run #51971618503 — 2026-12-26 — Hindi-only VITS training text hardening

Commit tested: `2171f8662e7af315146e07a20402aa54649bcd94` (PR #37 code changes).
Python matrix: 3.10 and 3.12; both jobs passed compileall and the full dependency-free unittest suite.
Coverage added for the Devanagari-only VITS character inventory, spoken-form normalization of numerals/dates/currency, numeric-only Hindi, Latin/Hinglish rejection, unsupported script/symbol rejection and importer preprocessing.
These are source/contract tests only. No gated Rasa files were imported; no Coqui training, checkpoint creation, neural inference, generated WAV or voice-quality assessment was performed.

## 2026-12-26 — EthioDeploy status-service tests

- Environment: Python 3.13.5, isolated temporary test workspace.
- Command: `python -m compileall -q deployment test_ethiodeploy_status_service.py` followed by `PYTHONPATH=<workspace> python -m unittest -v <status-test-module>`.
- Result: compileall PASS; 7/7 tests PASS.
- Covered health JSON, status-only / local-offline declaration, permanently unavailable synthesis, missing synthesis route, POST rejection, no request-body echo, HEAD response, non-echo 404 and invalid port handling.
- The tests execute the HTTP service locally. They do not test EthioDeploy's build system, account connection or a live hosted deployment; they do not execute a TTS model.
## Final local backend and Rasa integrity CI — 2026-12-26

- PR #34 repaired the malformed nested `assertRaisesRegex` context managers in the Rasa held-out dataset validation test.
- GitHub Actions run #114 (PR verification): https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51970698269 — Python 3.10 and 3.12 both passed compileall and the full dependency-free contract test suite.
- GitHub Actions run #115 (main verification): https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51970767296 — Python 3.10 and 3.12 both passed compileall including the standalone scripts directory and **162/162 tests**.
- The local backend tests use an injected fake synthesizer and test-only bytes. They verify provider contracts and WAV assembly; they do not import Coqui, load real ASSET-007 weights, or validate naturalness/speaker similarity.
- Correction to the earlier run #88 note: the backend test file contained **10** tests at that revision, not 9. The full run #88 was still correctly recorded as 147/149 due to two Rasa validator wording assertions; later syntax/assertion fixes were covered by runs #114/#115.
- Real local model load, offline cold-start, CPU/GPU performance, genuine ASSET-007 waveform, pronunciation, naturalness, speaker similarity and Android deployment remain unverified/blocked pending the owner-approved model pack and compatible runtime.


## Latest hardened-main CI — run #119 — 2026-12-26

- Tested main commit: `43355f65ac7599f9344353ea2009ab2893e6c93c` (local VITS model-pack identity/manifest hardening).
- GitHub Actions run #119: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51971420912.
- Python 3.10: compile package/tests/scripts PASS; dependency-free contract tests PASS, 168/168.
- Python 3.12: compile package/tests/scripts PASS; dependency-free contract tests PASS, 168/168.
- This confirms current source, model-pack validation and test contracts compile and pass. The fake synthesizer fixtures do not load Coqui runtime or ASSET-007 checkpoint and do not demonstrate genuine neural speech generation, pronunciation, naturalness or speaker similarity.
## GitHub Actions run #51971618503 — 2026-12-26 — Hindi-only VITS training text hardening

Commit tested: `2171f8662e7af315146e07a20402aa54649bcd94` (PR #37 code changes).
Python matrix: 3.10 and 3.12; both jobs passed compileall and the full dependency-free unittest suite.
Coverage added for the Devanagari-only VITS character inventory, spoken-form normalization of numerals/dates/currency, numeric-only Hindi, Latin/Hinglish rejection, unsupported script/symbol rejection and importer preprocessing.
These are source/contract tests only. No gated Rasa files were imported; no Coqui training, checkpoint creation, neural inference, generated WAV or voice-quality assessment was performed.


## 2026-12-26 — Spoken-Hindi training text and VITS character inventory

- Source commit: `4ba951647a40c58f7ea6243ebd4ecbe13fb435c7`.
- Added `normalize_hindi_training_text()` for Rasa metadata creation: supported numerals, dates, time, currency and punctuation are normalized into spoken Devanagari Hindi.
- Latin/Hinglish, other scripts, pipe delimiters and unsupported graphemes are rejected instead of transliterated or silently dropped.
- Tightened the VITS training inventory to the configured Devanagari alphabet and allowed punctuation.
- GitHub Actions run #123: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51971723181.
- Python 3.10: compile PASS; unittest PASS, 175/175.
- Python 3.12: compile PASS; unittest PASS, 175/175.
- No gated Rasa data import, training, checkpoint creation, Coqui weight loading, real speech generation or ASSET-007 listening review was performed.

## GitHub Actions run #51972375172 — 2026-12-26 — Rasa spoken-Hindi integrity

Commit tested: `1f961144356f50d93811e63862fec25cf7718e07` (PR #44 source changes). Python 3.10 and Python 3.12 both passed compileall and the complete dependency-free unittest suite. Coverage adds rejection of raw Devanagari/ASCII numerals at training preflight and duplicate source-audio rejection. These are source/data-integrity tests only; gated corpus import, Coqui installation, VITS training, checkpoint creation and genuine speech generation were not performed.

## GitHub Actions run #51973097624 — 2026-12-26 — Rasa duplicate-audio post-merge verification

Merged source commit: `65e51e2855266a2917224309737ca64b44a378de`. Post-merge Python 3.10 and Python 3.12 matrix jobs both passed compileall and the complete dependency-free unittest suite. Test coverage includes exact byte-identical WAV detection across separate audio paths/splits; fixture WAV payloads are intentionally distinct. This validates source/data-integrity contracts only, not near-duplicate speech similarity, model training, genuine synthesis or speaker identity.


## 2026-12-26 — Main CI run #147

- Python 3.10: editable package metadata install PASS, compile PASS, 184/184 dependency-free tests PASS.
- Python 3.12: editable package metadata install PASS, compile PASS, 184/184 dependency-free tests PASS.
- No real Coqui model, private Rasa audio, trained checkpoint, speaker similarity or Android device was exercised.
## 2026-12-26 — User-provided local Windows verification transcript (historical evidence)

- Source: Library upload `Pasted text(1).txt`, created 2026-12-26 20:52:58 IST.
- Captured environment: Windows 11 build 10.0.26300, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM and Intel UHD Graphics. `nvidia-smi` was absent; PyTorch was not installed and CUDA was unavailable.
- `python -m compileall -q chitra_tts tests` completed successfully.
- `python -m unittest discover -s tests -v`: 133 tests ran in 0.878 seconds; result `OK`. Temporary-directory ResourceWarning messages did not fail the run.
- This is user-provided terminal evidence, not a fresh rerun for this documentation change. It is distinct from GitHub Actions run #123 (175/175 on Python 3.10 and 175/175 on Python 3.12).
- Preflight reported Python contracts PASS, PyTorch runtime BLOCKED and CUDA training BLOCKED. No real model inference or speech generation was established.


## 2026-12-26 — PR #55 frontend merge regression and restoration

- PR #55 merge introduced malformed duplicate/incomplete blocks in `kit.py`, `language/__init__.py`, `language/normalization.py` and `language/phonemizer.py`; the main compile step failed before unit tests.
- Restored those four files to the known-good source snapshot `4de4c1b14ebe64ad2b03a286ef3d70fa3a369423`; no source behavior was intentionally changed by the restore.
- Main GitHub Actions run #153: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51974680213.
- Python 3.10: editable package install PASS, compile PASS, 191/191 tests PASS.
- Python 3.12: editable package install PASS, compile PASS, 191/191 tests PASS.
- These tests cover package/source contracts and generated fixtures. No Rasa import, VITS training, real Coqui model load, genuine CHITRA WAV or ASSET-007 identity/listening test was performed.


## 2026-12-26 — Authoritative status reconciliation

- Main run #153: editable package install PASS; compile PASS; Python 3.10 191/191 and Python 3.12 191/191.
- The suite covers source, importer safeguards, frontend, VoiceKit, inference orchestration, fake Coqui VITS adapter and status-service contracts.
- CI does not download/import the gated Rasa corpus, install the Coqui model runtime, train a checkpoint, load genuine weights or generate speech.
- PR #55's malformed frontend merge was restored from the known-good snapshot before run #153; the compile and full suite then passed.
- No real ASSET-007 checkpoint, genuine CHITRA Hindi WAV, speaker similarity or naturalness/listening result exists.


## 2026-12-26 — CHI-079 tokenizer preflight validation

- PR #62 test head: `4b0d3041c85030a16483bc3eaadfa0cedb18a6b4`; follow-up ownership-record head: `229360cf0e7ecd1dcd0202223ba197525e6e1274`.
- PR CI run #157 passed on Python 3.10 and Python 3.12: source compile, editable installation with `--no-deps`, and 210 dependency-free tests on each version.
- PR #62 merged as `e0e7e0ab38e959d589652772757da2266e5b88ce`.
- Main post-merge CI run #158 passed on Python 3.10 and Python 3.12: 210 tests on each version.
- Coverage includes OOV detection, private transcript output suppression, exact vocabulary checks, duplicate/unexpected/missing symbols, missing/out-of-range blank IDs, token-ID bounds, token-count checks and fail-closed train/validation/test/smoke paths.
- Not tested: actual Coqui TTS 0.22.0 package execution against the gated local corpus, dataset import, GPU inference, VITS training, checkpoint generation, speech quality or speaker identity.



## 2026-12-26 — Hindi INR/identifier normalization and current main verification

- PR #63 tested commit `5fb09c1c5f7ac051eb7ec90a8e5427ccc3ccde89`; GitHub Actions run #159 passed Python 3.10 and Python 3.12.
- PR #63 merge commit / current main at this verification: `3faa75155e56763763ddb2fc9373e45d8de9fcdf`.
- Post-merge main CI run #160 passed both matrix jobs: editable package install, compile, and 214 dependency-free tests on Python 3.10 and 214 on Python 3.12.
- Coverage includes rupees/paise conversion, extra decimal precision preservation, negative INR, leading-zero numeric identifiers, ordinary-number grouping, and padded time/date normalization.
- This does not test native-speaker linguistic quality, real Coqui tokenizer against gated data, model training, checkpoint inference or generated speech.

## 2026-12-26 — PR #63 post-merge main verification

- Main commit: `3faa75155e56763763ddb2fc9373e45d8de9fcdf`.
- GitHub Actions run #160: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51978455567.
- Python 3.10: editable install PASS, compile PASS, 214/214 dependency-free tests PASS.
- Python 3.12: editable install PASS, compile PASS, 214/214 dependency-free tests PASS.
- Covered new regressions for INR/paise, preserving numeric identifier zeroes, high-precision decimal preservation, and natural zero-padded date/time alongside prior contracts.
- No gated corpus, real Coqui tokenizer/model, VITS training, checkpoint, genuine WAV, speaker match or Android inference was tested.
## 2026-12-26 — PR #67 documentation reconciliation

- Scope: documentation-only synchronization of canonical requirements, current status, navigation and tracked-file tree.
- No source or test files changed in PR #67; the repository workflow does not trigger on docs-only changes because its path filters cover `prototype/python/**` and the workflow file.
- Latest source CI before the documentation PR: run #160 (`51978455567`) on source commit `3faa75155e56763763ddb2fc9373e45d8de9fcdf`; editable package install and compile passed, with 214/214 tests on Python 3.10 and 214/214 on Python 3.12.
- PR #67 was read-back checked and merged as `2c767427d9b9cefbc2c60178574f8ebb0f7ae71f`. The earlier source CI evidence remains tied to the source commit it actually tested; no separate docs-test result is claimed.

## 2026-12-26 — CHI-080 negative INR precision regression

- Added coverage for `₹-1.234` and `₹-0.005`; assertions preserve all fractional digits and require exactly one `ऋण` marker.
- PR #72 merged the source/test fix at `66f3126f98bfef346f8310c0d40fbbf12894285f`.
- GitHub Actions run #161 (`51979544922`): Python 3.10 — editable install PASS, compile PASS, 216/216 dependency-free tests PASS; Python 3.12 — editable install PASS, compile PASS, 216/216 tests PASS.
- The tests cover deterministic text normalization only. No real Coqui runtime, checkpoint, genuine WAV, speaker identity or acoustic quality was tested.

## 2026-12-26 — CHI-080 negative INR precision regression
- PR #72 head: `ca053d68c04f5350e50682a48bc580c22329679c`; CI run #161 passed Python 3.10 and 3.12.
- Post-merge main: `66f3126f98bfef346f8310c0d40fbbf12894285f`; CI run #163 passed Python 3.10 and 3.12.
- Both matrix jobs passed editable package installation, compile and 216/216 dependency-free tests.
- Added assertions for exactly one `ऋण` marker in `₹-1.234` and `₹-0.005`, while preserving fractional digits.
- No Coqui runtime, gated dataset, VITS training, checkpoint, genuine WAV or speaker-quality test was performed.

## 2026-12-26 — PR #72 / CHI-081 main CI verification

- Tested PR source head: `ca053d68c04f5350e50682a48bc580c22329679c`; main merge/source commit: `66f3126f98bfef346f8310c0d40fbbf12894285f`.
- GitHub Actions main run #163: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755.
- Python 3.10: **216/216 tests PASS**; job log reports `OK`.
- Python 3.12: **216/216 tests PASS**; job log reports `OK`.
- Regression coverage includes negative INR extended precision `₹-1.234` and `₹-0.005`, single negative marker, and preservation of all fractional digits.
- This is text/software contract verification only; it does not exercise gated Rasa data, the real Coqui tokenizer/model, VITS training, a target checkpoint, genuine speech audio or speaker identity.
## 2026-12-26 — CHI-081 negative INR precision regression

- Added regression coverage for `₹-1.234` and `₹-0.005`; tests verify all fractional digits remain present and exactly one `ऋण` marker is emitted.
- PR #72 merged the source/test fix at `66f3126f98bfef346f8310c0d40fbbf12894285f`.
- GitHub Actions run #161 (`51979544922`): Python 3.10 — editable install PASS, compile PASS, 216/216 tests PASS; Python 3.12 — editable install PASS, compile PASS, 216/216 tests PASS.
- This validates deterministic text normalization only. No Coqui runtime, trained checkpoint, genuine WAV, speaker identity or acoustic quality was tested.


## 2026-12-26 — Current main source verification and CHI-081 final record

- Source commit tested by main CI run #163: `66f3126f98bfef346f8310c0d40fbbf12894285f`.
- Python 3.10: editable package installation PASS, compile PASS, 216/216 dependency-free tests PASS.
- Python 3.12: editable package installation PASS, compile PASS, 216/216 dependency-free tests PASS.
- Coverage includes the CHI-081 regressions for `₹-1.234` and `₹-0.005`; negative marker occurs exactly once and no fractional digit is rounded/discarded.
- Documentation-only PR #75 then merged as `172fe13ea4c3af66037801ce1a0066ba18de3691`. It did not change source code and did not require a separate Python CI run.
- Not tested: actual Coqui install/tokenizer on gated local corpus, Rasa import, VITS training, checkpoint creation, real speech inference, speaker identity/quality, or Android device inference.

## 2026-12-26 — PR #72 post-merge main CI run #163

- Current main documentation commit: `172fe13ea4c3af66037801ce1a0066ba18de3691`; tested source merge commit: `66f3126f98bfef346f8310c0d40fbbf12894285f`.
- GitHub Actions run #163: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755.
- Python 3.10: **216/216 dependency-free tests PASS**; job completed successfully.
- Python 3.12: **216/216 dependency-free tests PASS**; job completed successfully.
- PR #72 regression tests cover `₹-1.234` and `₹-0.005`, exactly one negative marker and preservation of all fractional digits.
- This verifies deterministic text/software contracts only; no gated Rasa data, real Coqui tokenizer/model, VITS training, target checkpoint or genuine speech was tested.


## 2026-12-26 — ASSET-007 R5 archive preflight

- Added chitra_tts.asset007_archive and scripts/validate_asset007_r5_archive.py. The tool opens the ZIP in place, checks CRC, SHA256 list coverage/hashes, exact package-inventory coverage, required segment WAV format, word-time structure and aggregate readiness gates. It never extracts, writes back, uploads or emits transcript/audio content.
- Added synthetic ZIP tests for a valid package, checksum mismatch, declared-inventory mismatch, unsafe path rejection, private transcript redaction, overlapping session splits, user-attested-only permission and estimated/unverified word boundaries.
- GitHub Actions PR run #166: Python 3.10 and 3.12 both passed editable package installation, compile, and 224/224 dependency-free tests.
- The real private R5 audit is not a CI fixture and is not included in Git. It was checked locally using the Library archive only.
- Actual R5 sanitized result: CRC PASS; 23/23 checksum entries PASS; inventory FAIL (28 declared, 22 archive data files, 15 missing, 9 unlisted, one present README size/SHA mismatch); four VAD WAVs technically PASS; 101 estimated word-time rows and zero verified boundaries; four transcript disagreement rows; 13 Latin tokens; one source recording/34.29 seconds; permission user-attested only; no session-disjoint split; training BLOCKED.
- No real Coqui model, target checkpoint, training or synthesis is run by this validator.


## 2026-12-26 — R5 archive preflight post-merge verification

- PR #77 merged to main as b49141f38affafb10651197fc5977f928a6d3b4a.
- GitHub Actions push run #170: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51982173699.
- Python 3.10: editable package install PASS, compile PASS, 224/224 dependency-free tests PASS.
- Python 3.12: editable package install PASS, compile PASS, 224/224 dependency-free tests PASS.
- The eight R5 preflight tests use generated synthetic ZIP fixtures. They do not include or open the private R5 archive; the actual archive audit is a separate local Library inspection.
- No Coqui runtime, trained checkpoint, VITS training or speech generation was performed.

## 2026-12-26 — CHI-084 post-merge main verification

- PR #87 added Coqui Synthesizer stdout/stderr suppression in the local Rasa baseline evaluator.
- PR #89 fixed the two newline-formatting errors in the R5 synthetic ZIP checksum fixtures and moved the output-redaction test into the unittest class.
- GitHub Actions main run #181: Python 3.10 — editable install PASS, compile PASS, 255/255 tests PASS; Python 3.12 — editable install PASS, compile PASS, 255/255 tests PASS.
- Regression coverage includes R5 manifest/transcript/alignment fixture checks and baseline evaluator private-text output suppression.
- These tests do not import the private R5 archive/Rasa dataset, load real Coqui weights, train VITS or generate genuine CHITRA speech.

## 2026-12-27 — CHI-085 CPU-only training policy

- Added tests covering CUDA full-training allowance, CPU without opt-in, CPU rejection of default settings, CPU rejection of multi-epoch or larger-batch runs, and acceptance of exactly one epoch/batch size one.
- Updated the trainer and runbook to enforce the CPU smoke-only rule.
- Pull-request CI result: pending at the time this history entry was written. Do not treat the existing main run #181 (255 tests) as verification of CHI-085.
- No training runtime, private corpus import, checkpoint or generated WAV was involved.

## 2026-12-27 — Contributor Git workflow documentation change

- Scope: documentation/governance only (`AGENTS.md`, `PROJECT_RULES.md`, contributor coordination issue #97 and project logs).
- No Python, package, unit, model-runtime, training or inference tests were run; no application source changed.
- Existing CI evidence remains attached to the source commits and CI runs recorded above; it is not new evidence for this governance change.

## 2026-12-27 — CHI-087 bounded CPU sample tests (RED phase)

- Added four tests proving the CPU sample cap (at most 8 train / 2 validation), deterministic selection, unchanged complete CUDA lists and safe empty-list handling.
- GitHub Actions PR #100, run #52004324255: editable package installation PASS and compileall PASS on Python 3.10 and Python 3.12.
- The full dependency-free suite ran 265 tests on each interpreter. Exactly the four new `CpuTrainingSampleLimitTests` failed with ImportError because `limit_cpu_smoke_samples` was deliberately absent before the production implementation. This confirms the RED phase; it is not a final task failure and does not establish GREEN.
- The helper and trainer integration have now been added. A fresh post-implementation CI run on the PR head is required before the milestone can be marked TESTED.
- No Coqui installation, private corpus import, training, checkpoint creation, real inference or audio generation occurred.

## 2026-12-27 — CHI-087 bounded CPU sample correction (GREEN phase)

- GitHub Actions PR #100 run #207 (`52004674636`), head `39891aaae35d00abc64a34d90e2143b2ffbbd6fc`.
- Python 3.10: editable package install PASS, compileall PASS, dependency-free unittest suite PASS — 265/265.
- Python 3.12: editable package install PASS, compileall PASS, dependency-free unittest suite PASS — 265/265.
- All four new sample-limit regressions passed, including deterministic 8/2 CPU caps, unchanged full CUDA lists and empty sequence behavior.
- This verifies source/contract behavior only. No private Rasa import, Coqui runtime install, VITS training, checkpoint creation, real synthesis or generated WAV was performed.

## 2026-12-27 — CHI-088 private manifest validator verification

- GitHub Actions PR #99 run [#195](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52004112150): Python 3.10 — editable install PASS, compile PASS, 264/264 tests PASS; Python 3.12 — editable install PASS, compile PASS, 264/264 tests PASS.
- Tests use synthetic JSON and placeholder WAV fixtures only. They verify strict input validation, not actual ASSET-007 archive readiness, real Coqui, model training, inference or audio quality.
- PR #99 remains open pending owner review/approval.


## 2026-12-27 — CHI-094 initial verification state

- Added synthetic tests for default FP32/Adam memory arithmetic, explicit activation and workspace accounting, capacity comparisons, missing-activation unknown state, invalid inputs, and mono/stereo PCM storage arithmetic.
- PR CI on Python 3.10 and 3.12 is pending. Do not mark this change TESTED until both matrix jobs pass.
- No runtime installation, hardware probe, private data access, neural training, checkpoint creation or speech generation was performed.


## 2026-12-27 — CHI-094 PR #107 final source verification

- Latest tested source head: ab52bd72e3ebede768e56fa40a0ae4840624f22b; GitHub Actions run #232: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52051022521.
- Python 3.10: editable install PASS, compile PASS, dependency-free unittest suite PASS — 292/292.
- Python 3.12: editable install PASS, compile PASS, dependency-free unittest suite PASS — 292/292.
- This run includes strict input validation, explicitly unknown omitted gradient/activation components, exact Decimal/integer PCM sample-frame arithmetic, formatting and CLI tests.
- These are source/contract tests only. No hardware benchmark, runtime installation, private dataset import, neural training, checkpoint, synthesis or WAV generation was performed.


## 2026-12-27 — CHI-094 final compatibility verification (PR #107)

- Intermediate CI is retained transparently: run #235 failed five tests during the first compatibility reconciliation; run #236 failed six tests while the expected contracts were still being aligned; run #237 failed one remaining unknown-component assertion. None of these runs is counted as a pass.
- The current branch was corrected and verified at head `40a2bc1831d08971beb256137a838dab219146f3` by Actions [run #240](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52052023915).
- Python 3.10: editable installation PASS, compileall PASS, dependency-free unittest suite PASS — **298/298**.
- Python 3.12: editable installation PASS, compileall PASS, dependency-free unittest suite PASS — **298/298**.
- The suite covers default planning assumptions, custom parameter/gradient/optimizer sizes, activations, workspaces, safety factor, capacity states (including zero available memory), PCM size/margin, validation boundaries and JSON report no-overwrite behaviour.
- These are source/contract tests only. No host hardware benchmark, runtime installation, private dataset import, neural training, checkpoint creation, inference or genuine WAV generation was performed.


## 2026-12-27 — CHI-099 stochastic duration synthetic tests (GREEN)

- Added synthetic tests for conditional distribution shapes, finite mean/log-scale, valid-token masks, zeroed padded parameters, and variable-length batch invariance when convolution biases are non-zero.
- Added checks for gradient flow, Gaussian NLL arithmetic, padding exclusion, invalid/zero/fractional/non-finite targets, mask/shape validation, fixed-seed reproducibility, stochastic seed variation, temperature-zero deterministic sampling and positive bounded integer conversion.
- Dedicated optional CPU-only PyTorch workflow targets Python 3.11 and 3.12. The base dependency-free environment remains separate.
- Dedicated Actions run #1: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058444950 — Python 3.11: 15/15 PASS; Python 3.12: 15/15 PASS. Editable base package install, optional CPU-only PyTorch install and compileall passed on both jobs.
- Parent neural run #12: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058444808 — Python 3.11 and 3.12: 19/19 PASS each.
- Base workflow run #255: https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058444799 — Python 3.10 and 3.12: 302 tests run and passed on each; four optional neural tests skipped because PyTorch is absent from the base dependency-free environment.
- The CHI-099 dedicated suite ran 15 tests on each optional neural CI interpreter.
- No real audio, private Rasa/ASSET-007 data, optimizer run, training, checkpoint, generated WAV, speaker assessment or production inference was exercised.


## 2026-12-27 — CHI-099 task-ID correction

- The original CHI-098 waveform-discriminator claim (issue #92 comment 8112064822) was earlier than the stochastic-duration claim. The waveform discriminator retains CHI-098.
- Stochastic duration was re-registered as CHI-099 (issue #92 comment 8112189109) with distinct code/test/workflow and task documentation paths.
- Superseded PR #112 was closed without merge; its branch remains unchanged. The clean CHI-099 branch/PR receives a fresh CI run. No source behavior changed in this task-ID correction.


## 2026-12-27 — CHI-098 / CHI-099 merged-component and latest-main verification

### CHI-098 waveform discriminator
- PR #111 dedicated run #1: Python 3.11 — 10/10 PASS; Python 3.12 — 10/10 PASS.
- PR #111 merged by repository owner `amanpandit67` at 04:49:52Z as `713e294a20db5d5aa58ffc09272fc7d96be0d2ec`.

### CHI-099 stochastic duration
- Corrected PR head run #3 [52058897552](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058897552): Python 3.11 — 15/15 PASS; Python 3.12 — 15/15 PASS.
- Merge-commit stochastic run #4 [52058961897](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058961897): Python 3.11 — 15/15 PASS; Python 3.12 — 15/15 PASS.
- Merge-commit parent neural run #15 [52058962009](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058962009): Python 3.11 — 19/19 PASS; Python 3.12 — 19/19 PASS.
- PR #113 merged by repository owner `amanpandit67` at 04:49:40Z as `75b34eaea45c290ccd2da405bb2186b0a35caaf9`.

### Latest main
- Base run #259 [52058980265](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058980265): Python 3.10 — 303 tests passed (5 optional skips); Python 3.12 — 303 tests passed (5 optional skips).
- Neural run #16 [52058980317](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058980317): Python 3.11 — 19/19 PASS; Python 3.12 — 19/19 PASS.
- All reported tests use synthetic fixtures/tensors. No data training, checkpoint or genuine CHITRA audio was produced.


## 2026-12-27 — CHI-098 / CHI-099 merged-component and latest-main verification

### CHI-098 waveform discriminator
- PR #111 dedicated run #1: Python 3.11 — 10/10 PASS; Python 3.12 — 10/10 PASS.
- PR #111 merged by repository owner `amanpandit67` at 04:49:52Z as `713e294a20db5d5aa58ffc09272fc7d96be0d2ec`.

### CHI-099 stochastic duration
- Corrected PR head run #3 [52058897552](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058897552): Python 3.11 — 15/15 PASS; Python 3.12 — 15/15 PASS.
- Merge-commit stochastic run #4 [52058961897](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058961897): Python 3.11 — 15/15 PASS; Python 3.12 — 15/15 PASS.
- Merge-commit parent neural run #15 [52058962009](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058962009): Python 3.11 — 19/19 PASS; Python 3.12 — 19/19 PASS.
- PR #113 merged by repository owner `amanpandit67` at 04:49:40Z as `75b34eaea45c290ccd2da405bb2186b0a35caaf9`.

### Latest main
- Base run #259 [52058980265](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058980265): Python 3.10 — 303 tests passed (5 optional skips); Python 3.12 — 303 tests passed (5 optional skips).
- Neural run #16 [52058980317](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058980317): Python 3.11 — 19/19 PASS; Python 3.12 — 19/19 PASS.
- All reported tests use synthetic fixtures/tensors. No data training, checkpoint or genuine CHITRA audio was produced.


## 2026-12-27 — CHI-103 documentation verification

- Documentation-only research task; no Python source or tests changed, so no model/unit test is claimed or required for the note itself.
- Cross-checked Kaggle's official notebook documentation for 12-hour CPU/GPU editing sessions, 20 GB auto-saved output and P100/T4 x2 hardware profiles; cross-checked its official efficient-GPU documentation for the variable weekly free GPU quota guidance.
- Cross-checked Google's official Colab FAQ for dynamic/non-guaranteed free GPU access, unpublished usage limits and the up-to-12-hour free notebook runtime statement.
- No environment preflight, CUDA probe, data import, Coqui runtime installation, training, checkpoint creation, WAV synthesis or human listening test was run by this documentation task. Those remain explicit next-stage gates.


### CHI-103 verification addendum — CHI-102 runtime evidence observed

- Dedicated Coqui runtime-install workflow run #1 `52059724622`: Python 3.10 — PASS; Python 3.11 — PASS. Both jobs installed matching CPU-only PyTorch/TorchAudio and pinned `TTS==0.22.0`, passed dependency consistency, Synthesizer import/API inspection and isolated compatibility tests.
- Main Coqui runtime-install workflow run #2 `52059849573`: Python 3.10 — PASS; Python 3.11 — PASS.
- Main Python contract workflow run #266 `52059849592`: Python 3.10 and Python 3.12 jobs completed successfully (workflow-level success; this entry does not infer a test count not reported here).
- This evidence concerns CPU runtime installation/API compatibility only. It does not establish CUDA compatibility, GPU availability, dataset import, real training, checkpoint generation, WAV synthesis or speech quality.
- CHI-103 itself remains documentation-only; its PR head had no GitHub check runs at the time of this addendum, so no CHI-103 test pass is claimed.


## 2026-12-27 — CHI-102 Coqui runtime install verification

### Dedicated optional runtime workflow
- Run #1 [52059724622](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52059724622): Python 3.10 — install/API checks and 8/8 focused tests PASS; Python 3.11 — install/API checks and 8/8 focused tests PASS.
- Each environment installed the existing pinned `TTS==0.22.0`, matching CPU-only PyTorch/TorchAudio, `pip check` reported no broken requirements, the Synthesizer import succeeded and the required adapter constructor parameters were present.
- This workflow intentionally used CPU-only Torch builds. It does not test Kaggle, CUDA, model loading or speech generation.

### Base contract workflow
- Run #264 [52059724619](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52059724619): Python 3.10 — 320 tests passed, six optional skips; Python 3.12 — 320 tests passed, six optional skips.


## 2026-12-27 — CHI-107 dedicated CI setup correction (CHI-108)

- PR #122 dedicated workflow run #1 [52061842397](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52061842397) did **not** execute tests: Python 3.10 and 3.12 jobs both stopped at `actions/setup-python` because the YAML contained a literal backslash before the matrix expression. Package install, compile and unittest steps were skipped.
- Base contract workflow run #271 [52061842409](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52061842409) succeeded for Python 3.10 and 3.12; editable metadata install, compile and full dependency-free test steps completed successfully.
- CHI-108 corrects the dedicated workflow expression only. A new run on the correction branch/PR is required to verify that both jobs execute the focused token-ID suite successfully.
- Do not describe the initial setup failure as a failing token-ID test, and do not describe the corrected workflow as green until the rerun is complete.

## 2026-12-27 — CHI-106 to CHI-111 integration verification on main

### Focused component workflows
- CHI-106 acoustic frontend PR run #1 [52061063373](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52061063373): Python 3.11 — 18/18 PASS; Python 3.12 — 18/18 PASS.
- CHI-107 Hindi token-ID corrected PR run #3 [52062285129](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52062285129): Python 3.10 — 14/14 PASS; Python 3.12 — 14/14 PASS.
- CHI-109 feature normalization run #1 [52062994459](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52062994459): Python 3.11 — 20/20 PASS; Python 3.12 — 20/20 PASS.
- CHI-110 text-tokenizer corrected run #2 [52063836034](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52063836034): Python 3.10 — 15/15 PASS; Python 3.12 — 15/15 PASS.
- CHI-111 acoustic pipeline corrected PR run #2 [52065572826](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52065572826): Python 3.11 — 11/11 PASS; Python 3.12 — 11/11 PASS.
- CHI-111 post-merge main run #3 [52065660152](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52065660152): Python 3.11 — 11/11 PASS; Python 3.12 — 11/11 PASS.
- Current main neural run #24 [52065660127](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52065660127): Python 3.11 — 19/19 PASS; Python 3.12 — 19/19 PASS.

### Current base-suite blocker
- Main Python contract run #286 [52065660131](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52065660131): Python 3.10 and 3.12 both failed during compileall, before unit tests, with `SyntaxError: '(' was never closed` in prototype/python/tests/test_kaggle_synthetic_cuda_preflight.py.
- This syntax issue is in the separately owned CHI-105 Kaggle-preflight test. It is not a CHI-111 regression. The same repository state also has invalid JSON in the Kaggle notebook and malformed duplicate top-level keys/empty step in its workflow; owner repair and a new full base CI run are required.
- Do not treat the focused CHI-111/parent neural passes as evidence that the full dependency-free suite is green.

All neural component checks use synthetic tensors and CPU-only CI. No real-data training, checkpoint, genuine WAV, speaker assessment, GPU/cloud session or production inference was performed.
## 2026-12-27 — CHI-123 training audit and current-main verification

### Owner-provided Colab evidence (read-only audit)
- Acoustic-statistics artifact exists and reports 5,466,850 frames, 22,050 Hz, 80 mel channels and train_only split.
- Single checkpoint step 500: sidecar SHA-256 and size matched; safe weights-only load passed; all model modules and both optimizer states were present.
- Metrics reached step 675; no later checkpoint file existed. This records logged progress, not saved model/optimizer state after step 500.
- No training process was listed; Tesla T4 utilization was 0% at the time of audit.
- This audit did not generate or listen to speech and is not a quality test.

### GitHub Actions on main 147544fd86b4da52f9210577a1c13657f4b85a16
- Python contract run #305: Python 3.10 PASS; Python 3.12 PASS.
- Neural component run #34: Python 3.11 PASS; Python 3.12 PASS.
- Full custom model/trainer run #8: Python 3.11 FAIL; Python 3.12 FAIL. One synthetic smoke CLI test fails because progress JSONL output is mixed with the final JSON stdout and json.loads raises JSONDecodeError: Extra data.

### Resume acceptance gap
- Source inspection confirms the checkpoint omits batch position, batch size and RNG state; resume restores model/optimizer plus step/epoch and restarts the saved epoch iteration. Exact step-675 resume is NOT TESTED / NOT SUPPORTED by the current contract.
- No local unit tests were run for this documentation-only task. The task's GitHub Actions PR checks are the code/test gate; the private Colab runtime was not accessed or modified by C3.


## 2026-12-27 — CHI-124 local compile and dependency-free test run
- Branch: `fix/chi124-exact-resume-and-cli-json-20261227`
- Commands:
  - `python3 -m compileall -q prototype/python/chitra_tts prototype/python/scripts prototype/python/tests` -> PASS (exit 0)
  - `PYTHONPATH=prototype/python python3 -m unittest discover -s prototype/python/tests -p "test_*.py" -q` -> PASS (`Ran 374 tests in 1.095s`, `OK (skipped=18)`)
- Note: PyTorch is not installed in the base devbox environment, so the 18 torch-dependent tests (including `test_chitra_full_model_and_trainer.py`) are skipped locally and verified by GitHub Actions (`chitra-full-model-tests.yml`) on PR push.


## 2026-12-27 — CHI-128 custom model-pack CLI & Rasa baseline 12-case evaluator verification
- Branch: `feat/chi128-custom-pack-and-baseline-eval-20261227`
- Commands:
  - `python3 -m compileall -q prototype/python deployment` -> PASS (exit 0)
  - `PYTHONPATH=prototype/python python3 -m unittest discover -s prototype/python/tests -p "test_*.py" -q` -> PASS (`Ran 376 tests in 1.155s`, `OK (skipped=19)`)
  - `PYTHONPATH=prototype/python /home/antigravity/.chitra_venv/bin/python -m unittest prototype/python/tests/test_custom_pack_and_baseline_eval.py -v` (PyTorch `2.16.0+cpu`) -> PASS (`Ran 2 tests`, 0 skipped; verified 5-artifact SHA-256 pack + `synthesize_chitra_custom.py` + 12/12 `hindi_baseline_corpus.json` `evaluate_chitra_custom_baseline.py`)
## 2026-12-27 — CHI-126 full PyTorch + dependency-free local verification
- Branch: `fix/chi126-full-model-tests-and-pending-gates-20261227`
- Commands:
  - `PYTHONPATH=prototype/python /home/antigravity/.chitra_venv/bin/python -m compileall -q prototype/python deployment` -> PASS (exit 0)
  - `PYTHONPATH=prototype/python /home/antigravity/.chitra_venv/bin/python -m unittest discover -s prototype/python/tests -p "test_*.py" -v` (PyTorch `2.16.0+cpu`) -> PASS (`Ran 496 tests in 23.592s`, `OK (skipped=1)`)
- Verified `test_chitra_full_model_and_trainer.py` (all 8 tests, including `test_exact_resume_matches_uninterrupted_run`, `test_resume_rejects_mismatched_batch_size`, `test_synthetic_smoke_cli_runs_end_to_end`, and `test_synthesize_chitra_custom_cli_runs_end_to_end`).
- Scope note: CPU-only synthetic verification; real Rasa GPU training, held-out listening review, ASSET-007 adaptation, and Android/device inference remain gated in `docs/PENDING_GATES.md`.
## 2026-12-27 — CHI-127 ChitraCustomVitsBackend verification
- Branch: `feat/chi127-custom-vits-backend-adapter-20261227`
- Commands:
  - `python3 -m compileall -q prototype/python deployment` -> PASS (exit 0)
  - `PYTHONPATH=prototype/python python3 -m unittest prototype/python/tests/test_chitra_custom_backend.py -v` -> PASS (`Ran 4 tests`, 3 passed, 1 torch-dependent skipped)
  - `PYTHONPATH=prototype/python /home/antigravity/.chitra_venv/bin/python -m unittest prototype/python/tests/test_chitra_custom_backend.py -v` (PyTorch `2.16.0+cpu`) -> PASS (`Ran 4 tests in 3.177s, OK`, 0 skipped; verified 12/12 `hindi_baseline_corpus.json` cases + `analyze_wav`)

## 2026-12-30 — CHI-129 documentation-only verification

- Scope is documentation, repository instructions and coordination records only.
- No Python/source tests, model tests, training, inference or audio-generation test was run because no executable source was changed.
- Review requirements: verify all added/updated paths, confirm the research is labelled non-authoritative, confirm DEC-022 and privacy/rights boundaries remain unchanged, and inspect the branch/PR diff for unintended source or private-asset changes.
- CI status must be read from the CHI-129 pull request after it is opened; no CI pass is claimed by this entry.


## 2026-12-31 — CHI-132 documentation-only integrity checks

- Confirmed exactly 110 prompt entries, unique IDs `001`–`110`, and 10 entries in each of 11 batches.
- Confirmed the latest strict length limit (2–4 whitespace-separated words) for every prompt in Batches 07–11; maximum observed count: 4 words.
- Recorded four first-person masculine forms requiring feminine correction before use with the female narrator: IDs 008, 021, 025 and 030.
- No Python/source/model tests, audio capture, audio/text alignment review, dataset import, training or inference were run; this was a documentation-only task.
