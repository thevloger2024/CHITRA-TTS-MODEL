# Change Audit

## 2026-12-26 — Initial repository bootstrap

### Before
- CHITRA-TTS-MODEL existed as an empty public GitHub repository.
- No default-branch files or commits were present before the README bootstrap commit.

### Added
- MARK38 project governance, source provenance, plan, architecture, requirements, roadmap and decision records.
- Original eight-file JARVIS TTS research snapshot.
- Model, asset, dependency registries and project tree.
- ASSET-007 source-status reconciliation note.
- CHITRA-namespaced Python provider contracts, IndicF5 adapter prototype, local-only demo helper, scripts and unit tests.
- Privacy-oriented ignore rules and Python CI workflow.

### Preserved
- Existing JARVIS repository contents and history were not modified.
- Imported research documents remain traceable to MARK37 JARVIS.
- Imported implementation is identified as prototype code, not a CHITRA-trained model.

### Explicitly not added
- Private ASSET-007 media or exact reference transcript.
- Encryption keys, credential files or encrypted private voice payloads.
- Model weights, downloaded runtime binaries or generated voice samples.
- Android app integration, APK, fine-tuning or trained checkpoint.
- Hosted TTS/API integration.

### Isolation
Only CHITRA-TTS-MODEL is the target of this change. No other MARK repository was modified.


## Follow-up evidence and source capture
- Added the original TTS provider contract specification as a source snapshot.
- Verified GitHub Actions run #2: compile and 24 unit tests pass on Python 3.10 and 3.12.
- Recorded the first-run workflow matrix error and its correction; the initial failure is not hidden.


## 2026-12-26 — Basic tester implementation

### Added
- Minimal Windows Tkinter test UI at prototype/python/tester_app.py.
- Local reference prompt trim/resample helper and six unit tests.
- PowerShell launch entry point; CI compile scope includes the GUI/helper.

### Privacy and preservation
- No private source voice, prepared reference WAV, transcript, model weights or generated audio was committed.
- A private personal test archive is delivered separately from the public repository.
- Existing JARVIS and all unrelated MARK repositories remain untouched.

### Verification boundary
- GUI/helper Python syntax passed; six helper unit tests passed; local FFmpeg sample conversion passed.
- No IndicF5 weights were downloaded in this environment and no real speech synthesis or voice similarity was verified.


## 2026-12-26 — Windows tester startup reliability

### Before
- The inner tester launcher refused to open unless both model weights and the prepared reference WAV were already present, even though the GUI contains a reference-preparation workflow.
- The public repository did not contain the root-level launcher filenames used by the personal ZIP instructions.

### Added / changed
- Added `SETUP-CHITRA-TEST.ps1` at the project root to call the pinned environment setup and one-time model download in order.
- Added `START-CHITRA-TEST.ps1` at the project root to open the existing GUI.
- Added `docs/WINDOWS_TESTER_QUICKSTART.md`.
- Changed `prototype/python/scripts/run_chitra_tts_tester.ps1` to require only the Python environment and GUI source; missing model files produce a warning rather than blocking the GUI.
- Added `prototype/python/tests/test_windows_entrypoints.py` for launcher contracts.
- Updated README, documentation index, roadmap, master plan, requirements and project tree.

### Safety / privacy
- No execution-policy bypass, administrator elevation or security-control change was introduced.
- No private voice audio, exact transcript, unlock key, generated speech or model weights were uploaded to GitHub.
- MARK 37 JARVIS and all unrelated MARK repositories remain untouched.

### Verification boundary
- Static launcher contracts are added to CI; actual Windows PowerShell execution, policy behavior, Python install, model download and IndicF5 inference remain pending.


## 2026-12-26 — Model candidate reassessment and offline WAV diagnostics

### Added
- `docs/RESEARCH/CURRENT_MODEL_REASSESSMENT_2026-12-26.md` with current official candidate evidence and DEC-008 rationale.
- `prototype/python/evaluation/hindi_baseline_corpus.json` and its README (12 text-only Hindi cases; no private audio).
- `prototype/python/chitra_tts/audio_diagnostics.py` for local 24 kHz mono PCM_16 metadata and signal-level checks.
- `prototype/python/tests/test_audio_diagnostics.py` with six synthetic-signal tests.
- `prototype/python/chitra_tts/evaluation.py` as a local-only runner for the frozen Hindi corpus.
- `prototype/python/tests/test_hindi_evaluation.py` with five fake-backend/temporary-file tests.
- GUI action `Run 12-case Hindi evaluation`; all generated WAVs and reports remain under the ignored local output folder.
- GUI action `Analyze generated WAV`, with explicit messaging that technical diagnostics do not score pronunciation, naturalness or speaker similarity.
- Updated model/dependency registries, roadmap, requirements, README, index, tree, decision log and Python guide.

### Decision and boundaries
- IndicF5 remains the first ASSET-007 reference-conditioning candidate; it is not a final selection or CHITRA-trained model.
- Indic-Speak is not selected for ASSET-007 because its current card says no voice cloning; no alternate voice fallback is added.
- No hosted inference or paid Hugging Face compute job was started.
- No private voice media, transcript, embeddings, generated output WAV or credentials were committed.

### Verification boundary
- GitHub Actions run 51915406620: compile PASS; unittest PASS, 44 tests on both Python 3.10 and 3.12.
- Added owner-facing testing runbook and blank listening scorecard; private completed notes must remain in ignored local output.
- Actual Windows setup, model download, local inference, offline network-denial, exact reference transcript validation and target-speaker listening remain NOT TESTED.



## PR #4 merge verification — 2026-12-26
- PR #4 squash-merged to main as f677965506e1434fd7b5c45ab52b17c6e18278b9.
- CI run 51915616345 passed compile and all 44 tests on each Python version (3.10 and 3.12).
- Recursive main tree scan found no audio files and no model/checkpoint files.
- All generated sample WAVs, private transcripts, speaker data, embeddings and access credentials remain outside public Git.


## 2026-12-26 — Reference integrity and pinned model verification

### Added / changed
- Added local source fingerprinting (resolved path, size, mtime, SHA-256, crop start and duration) to the reference preparation helper.
- Updated the GUI to invalidate both prepared reference state and transcript whenever the source path or crop changes; both single-sample and full-corpus actions revalidate the fingerprint before inference.
- Added `chitra_tts/model_integrity.py` to create/validate a pinned local manifest and verify SHA-256 hashes for `config.json`, `model.py` and `model.safetensors`.
- Updated the IndicF5 backend to require a valid manifest and hash-check model files before calling Transformers.
- Updated the Windows model downloader to enforce the expected model weight byte size, create the manifest after download, verify hashes and refuse a corrupted previously-manifested model.
- Added preflight checks for Python 3.10 x64, Git, FFmpeg, FFprobe and minimum free space; setup also records a package freeze in the ignored virtual environment.
- Added focused tests for reference fingerprinting, model manifest integrity and Windows setup contracts.

### Privacy / safety
- Only hashes and local model file metadata are recorded in the local ignored model folder. No audio or transcript content is hashed into public records.
- No model weights, voice sample or private recording was uploaded to GitHub.

## 2026-12-26 — Android architecture and single-prompt handoff

### Added / changed
- Expanded docs/ARCHITECTURE.md with the complete local TTS pipeline, Android presentation/domain/engine/artifact/voice/audio layers, offline security, packaging and acceptance gates.
- Added docs/GOOGLE_AI_STUDIO_MASTER_PROMPT.md as the single complete prompt for native Android app generation and on-device candidate-model integration.
- Updated master plan, requirements, roadmap, documentation index, model/dependency registries, project rules, decision log, README and project tree.

### Preserved
- Existing Python adapter, Windows tester, research, tests and prior history.
- IndicF5 remains an upstream evaluation candidate, not a CHITRA-trained checkpoint.
- ASSET-007 remains the only target voice path; no alternate speaker/system-TTS fallback was added.
- Private voice data, transcripts, model weights and generated samples remain outside public Git.

### Verification boundary
- This is documentation/handoff work only. No Kotlin/Gradle source, Android model export, Android inference, APK build or device test was performed.
- Android status remains PLANNED/BLOCKED until complete runtime and physical-device offline evidence exists.
- Only CHITRA-TTS-MODEL was modified; MARK 37 JARVIS and other MARK projects remain untouched.


## 2026-12-26 — Canonical project-number correction

- **Before:** The current CHITRA identity documents used MARK 38, colliding with VAANI S2S MODEL's explicit MARK 38 assignment.
- **After:** CHITRA TTS MODEL is registered as MARK 39; VAANI S2S MODEL remains MARK 38.
- **Evidence:** Owner's explicit project mapping; VAANI README + MARK-38-MASTER-PLAN.md; CHITRA project identity documents. The previous bootstrap entry is retained as history and marked as an original numbering error by this addendum.
- **Files:** README.md, AGENTS.md, PROJECT_RULES.md, MARK_PROJECT_REGISTRY.md, docs/MASTER_PLAN.md, docs/REQUIREMENTS.md, docs/DECISIONS/DECISION_LOG.md, docs/LOGS/CHANGELOG.md, docs/LOGS/CHANGE_AUDIT.md, docs/LOGS/TESTING_HISTORY.md.
- **Isolation:** Only `thevloger2024/CHITRA-TTS-MODEL` is in scope. MARK 37 JARVIS and MARK 38 VAANI were read for identity verification only; neither repository was modified.
- **Runtime impact:** None. No application/runtime/model/media/CI/deployment change.
- **Rollback:** Revert this documentation-only PR; keep the historical bootstrap entries unchanged.


## 2026-12-26 — Owner-requested retirement of IndicF5 from active CHITRA source

### Before
- The active CHITRA Python prototype exported an IndicF5 backend and model-integrity verifier.
- PowerShell setup/download and synthesis launchers installed candidate-specific dependencies and fetched pinned model files.
- The Windows tester GUI invoked that backend and exposed model-dependent generation/evaluation actions.
- Android handoff documentation instructed a future app generator to integrate the same candidate.

### Removed from active source
- IndicF5 backend and backend export.
- Pinned model-integrity helper and its tests.
- Candidate-bound model setup/download, synthesis example, root setup/start entrypoints and Windows tester GUI/launch scripts.
- Candidate-specific backend and launcher tests.

### Preserved
- Dependency-free VoiceBackend/VoiceKit contracts and fail-closed behavior.
- Generic private local I/O, reference-audio preparation/fingerprinting, WAV diagnostics, Hindi text corpus and fake-backend evaluation runner/tests.
- Historical research, imported JARVIS provenance, prior decision records, changelog entries and test history, clearly labelled as archival where they could otherwise be mistaken for active instructions.
- Existing ASSET-007 privacy and permission requirements and Liquid Glass Android design requirement.

### Safety / isolation
- No alternate model, speaker, system TTS, hosted endpoint or cloud fallback was added.
- No private voice media, transcripts, generated speech, model weights, credentials or local caches were committed.
- Only CHITRA-TTS-MODEL was modified. MARK 37 JARVIS, MARK 38 VAANI and all other MARK repositories were left untouched.

### Verification boundary
- Source/contract/helper CI must pass on the updated PR branch before this change is considered tested.
- No real IndicF5 inference, replacement-model inference, Android inference, APK build or ASSET-007 listening review was performed by this change.


## Post-change verification — PR #7
- GitHub Actions run 51958540971 completed successfully on both Python 3.10 and 3.12 for the source-removal commit.
- Retained active Python files were scanned for IndicF5, model-integrity loader, old GUI and setup/download references; no matches were found.
- Recursive Git tree check found no IndicF5 backend, model-integrity source, candidate-bound GUI, model setup/download script, synthesis example or candidate-specific tests.
- No real TTS, model inference, Android build or device inference was performed.

## Final verification — MARK 39 IndicF5 retirement
- PR #7 was squash-merged to main as `8e2229a765b4f232e3abd0c7859aaf9b613cdd40`.
- Recursive main tree scan found no IndicF5 backend, candidate-specific model-integrity helper, candidate downloader/setup, synthesis example, Windows generation GUI/launcher or candidate-specific test paths.
- Active Python source/tests/scripts were scanned for IndicF5/model-integrity/old GUI/download references; no matches were found.
- No model weights or private voice files were present in tracked Git tree.
- No alternate model/provider/system-TTS/cloud fallback was added. JARVIS, VAANI and all unrelated MARK repositories were not modified.

## 2026-12-26 — Private voice dataset preparation foundation
- Target: `thevloger2024/CHITRA-TTS-MODEL` only; branch `feat/private-voice-dataset-prep-20261226`.
- Added `chitra_tts/private_dataset.py`, a CLI, focused tests and private dataset preparation documentation; updated the plan, architecture, requirements, roadmap, registries, tree, runbook and append-only logs.
- The local pilot contains four VAD windows / 34.29 seconds of audio. The transcript is pending; VAD windows are not sentence-aligned. Data split, training readiness and training authorization remain false.
- Safety review: private source/derived audio, exact transcript, private hashes, embeddings, generated speech and credentials are excluded from Git; existing `.gitignore` rules remain in place. No binary or private audio payload was added to the commit.
- Local verification: five focused unit tests passed; local FFmpeg smoke preparation produced four mono 24 kHz PCM-16 WAVs with no samples at the digital clipping threshold.
- Not performed: ASR, real TTS inference, speaker-similarity review, training/fine-tuning, model selection, Android build or physical-device tests. GitHub Actions status is pending until the PR run completes.
## 2026-12-26 — Language frontend v1 foundation

### Before
- The current main branch had dependency-free provider contracts and local utilities but no text normalization or G2P package.
- No active TTS model/backend was selected after DEC-011/DEC-012.

### Added
- Optional model-independent package at prototype/python/chitra_tts/language.
- Hindi/English locale-aware text expansion and punctuation segmentation.
- Hindi Devanagari IPA starter rules, small reviewed overrides and limited English dictionary lookup.
- Explicit unsupported-token reporting and local custom lexicon registration.
- Dependency-free language frontend tests and documentation.

### Boundaries
- No TTS provider was added or activated; VoiceKit behavior is unchanged.
- IPA is diagnostic metadata only and is not passed to any model.
- No hosted API, runtime network call, third-party package, model weight, private recording or transcript was added.
- This is PARTIAL IMPLEMENTATION pending CI and language-quality review, not VERIFIED multilingual speech synthesis.

## 2026-12-26 — Provisional transcript handling and training gate
- PR #9 follow-up retains owner-supplied Hindi/Hinglish transcript wording only as unverified draft metadata in the private dataset; public Git contains no transcript text or private audio.
- Updated `private_dataset.py` to store `transcript_draft` separately, reserving `text` for entries explicitly human-verified. Added a unit test for this fail-closed behaviour.
- Training remains BLOCKED: one 34.29-second session, four VAD windows, transcript acoustic verification pending, no session-safe split, no training-specific rights review and no active approved model candidate.
- No ASR, TTS inference, training/fine-tuning, embeddings or speaker-similarity testing performed.
## 2026-12-26 — Hindi-only CHITRA pipeline
- Target: thevloger2024/CHITRA-TTS-MODEL, branch feat/hindi-only-tts-pipeline-20261226.
- Added strict Hindi script/language validation, Hindi-only text normalization, G2P/akshara metadata and a prepared model request contract.
- Connected the processing path to VoiceKit; no backend is installed, so no real synthesis is claimed.
- Added an in-house Hindi-only acoustic-model/vocoder blueprint under owner direction. No third-party model code/checkpoint/weights, multilingual runtime or external API was added.
- Private audio/transcripts/embeddings/weights remain outside Git. MARK 38 VAANI and MARK 37 JARVIS were not modified.
- Unit tests and GitHub Actions are pending verification for this branch head. Pronunciation quality remains PARTIAL; no acoustic model, vocoder, training or inference exists.

## 2026-12-26 — Hindi-only pipeline CI verification
- Target: MARK 39 CHITRA only, PR #13, source head 7840308da34ddb8316361d206e186fea465c851f.
- GitHub Actions run #49 passed compile and dependency-free unit tests on Python 3.10 and Python 3.12.
- Tree audit: no WAV/OGG/MP3/FLAC media files and no private_voice dataset-media paths are tracked.
- The implementation remains a Hindi-only frontend/model-boundary change. No approved acoustic model, vocoder, real inference, speaker similarity, training or Android build was delivered.


## 2026-12-26 — Language v2 and training preflight feature integration

- Imported the previously CI-tested multilingual frontend revision and the separately CI-tested candidate-neutral host-preflight revision into current main without copying any VAANI files or assets.
- Kept the active CHITRA scope explicitly marked partial: Hindi/English and Romanized Hindi paths are starter implementations; Marathi/Bengali/Tamil packs are limited G2P metadata, not complete speech languages.
- Merged overlapping documentation into the current private-dataset-aware main baseline and renumbered CHI-039 through CHI-056 and DEC-014 through DEC-016 to avoid duplicate identifiers.
- Preserved the local-only dataset boundary; no private audio, transcript, reference candidate, weights or generated speech was added to the repository.
- CI source evidence is from the tested feature commits noted in TESTING_HISTORY; current combined main commit will receive its own CI run.

The final code head for PR #11 is 3d2430689a4f34ab07497c469797ebd2b03f6cca. GitHub Actions run #44 (51961992163) passed compile and 62/62 unit tests on both Python 3.10 and 3.12. The additional tests exercise report assembly with mocked resources and invalid workspace handling. No live GPU or PyTorch CUDA hardware verification is implied.


## 2026-12-26 — Optional dependency installability correction

The owner's Windows Python 3.12 setup reported that its configured package source exposed no SciPy candidate. Official PyPI metadata confirms a Windows x86-64 CPython 3.12 wheel exists for SciPy 1.11.2; this indicates an index/network resolution issue is plausible and Python 3.12 incompatibility is not established. The minimal tools profile has therefore been separated from optional SciPy/librosa audio analysis and TensorBoard monitoring. No package source credentials were requested or exposed.
## 2026-12-26 — Natural voice / prosody metadata foundation

### Added
- Dependency-free ProsodySettings with validated loudness, emotion, pause scale, optional breathing markers and per-segment emotion labels.
- Backward-compatible VoiceRequest.prosody with a neutral default; existing rate/pitch fields remain unchanged.
- plan_prosody() and VoiceKit.plan_prosody() for text-preserving segment, intonation and pause metadata.
- Optional breath-placement markers disabled by default; no breath audio is generated.
- Twelve focused unit tests and owner-facing natural-voice documentation. Requirements assigned unique IDs CHI-057 through CHI-061.

### Boundaries
- No synthesis backend, model candidate, hosted API, system-TTS fallback or alternative voice was added.
- Audible controls, human-like quality and breath sounds are not verified and remain blocked.
- The planner returns metadata only; no generated WAV or private voice data is introduced.

## 2026-12-26 — Hindi-female VITS training preparation

### Added
- Hindi grapheme inventory, barakhadi coverage tests and ASSET-007 recording prompt generator.
- Pinned authenticated importer for Rasa Hindi female neutral subset; train/validation/test separation and per-WAV hashes.
- VITS from-scratch trainer and local-only optional dependencies.

### Guardrails
- Owner-approved scope is Hindi female neutral only; English/multilingual work deferred.
- Rasa is gated and third-party; importer will not bypass Hugging Face conditions.
- Rasa speaker is not ASSET-007; future adaptation must use separate, verified target-speaker audio.
- Private data, transcripts, tokens and checkpoints are excluded from Git.

### Not completed
- No Rasa audio downloaded; no dataset import verified; no training run or checkpoint; no synthesis or listening evaluation.
## 2026-12-26 — Owner-requested Hindi-only language scope

### Scope
- Active language is Hindi (hi-IN), Devanagari input only.
- Romanized Hindi, Hinglish, English, Marathi, Bengali and Tamil are deferred from the active runtime.
- The reason is quality: the prior English dictionary was limited and Romanized-Hindi fallback was approximate. The owner requested Hindi as the sole required language, so incomplete optional packs were removed rather than advertised.
### Source changes
- Restricted normalization and language routing to Hindi.
- Kept Hindi G2P lexicon/rule fallback; Latin-script tokens in mixed text are explicit unsupported tokens.
- Removed Romanized-Hindi code/export and removed non-Hindi language registry entries.
- Replaced multilingual test seeds with Hindi-only regression tests/corpus.
### Verification boundary
- The earlier v2 CI run verified the previous multilingual source only; it is not evidence for the current Hindi-only state.
- Fresh CI is PENDING. Native Hindi pronunciation review and held-out accuracy measurement remain pending.
- No model/backend, API, audio or private voice material was added.
## 2026-12-26 — Model-neutral inference orchestration audit

### Before
- Existing VoiceKit accepted text and returned complete audio from an injected provider, with fail-closed identity/offline/rights checks.
- It had no reusable streaming API, local model load/unload contract, first-audio timing field or synthesis real-time-factor report.
- The active model registry contained no selected model or backend following IndicF5 retirement.

### Added
- A model-neutral `InferenceEngine` with strict request validation for text, locale, rate, pitch, format and mode.
- Complete PCM-16 WAV structural validation before the artifact is returned.
- Optional ordered PCM-16LE streaming, bounded chunk checks, stable-format enforcement, first-audio timing and stop-on-error; no silent stream-to-complete fallback.
- Local runtime attestation requiring model ID/revision, runtime, device, loaded state, a 64-character artifact-manifest SHA-256 and no network requirement.
- Unit tests that use clearly labelled fake providers only.

### Boundaries
- No model candidate, concrete provider adapter, model weight, new third-party dependency, remote service, system-TTS fallback, alternate speaker or cloud path was introduced.
- The runtime attestation contract does not itself hash model files; any future adapter must perform and document the real checks before setting its verified flag.
- Source is implemented; CI verification is pending. Real synthesis, real streaming, speaker similarity, measured performance and Android inference remain NOT TESTED/BLOCKED.
- Only CHITRA-TTS-MODEL was changed; MARK 37 JARVIS and MARK 38 VAANI remain untouched.

## 2026-12-26 — Optional dependency installability correction

The owner's Windows Python 3.12 setup reported that its configured package source exposed no SciPy candidate. Official PyPI metadata confirms a Windows x86-64 CPython 3.12 wheel exists for SciPy 1.11.2; Python 3.12 incompatibility is therefore not established. The minimal tools profile is separated from optional SciPy/librosa audio analysis and TensorBoard monitoring. No package-source credentials were requested or exposed.

## 2026-12-26 — Maya 2 Native research-only evaluation audit

### Added
- Public-source assessment of Maya 2 Native's Hindi support, reference-audio/exact-transcript conditioning, source revision, runtime requirements, memory, license components and training-data disclosure limits.
- Natural Voice capability mapping showing that several requested effects are absent or only best-effort in the documented interface.
- DEC-018 and registry/roadmap/requirement updates to preserve the research-only approval boundary.

### Not changed
- No active model selection, in-house VITS training path, Hindi-only product scope, ASSET-007 identity or fallback policy.
- No source code, package dependencies, checkpoint, weights, downloader, backend adapter, API client or private asset.
- No MARK 38 VAANI or MARK 37 JARVIS repository/file was accessed or modified.

### Verification boundary
- This was a public documentation/source review only. No model download, hardware probe, code tests, inference, offline network-denial test, ASSET-007 conditioning or listening review was performed.


## 2026-12-26 — Hindi-female training status reconciliation

- Assigned the first Hindi-female VITS-from-scratch training recipe the unique decision ID DEC-019. Historical DEC-014 records remain reserved for private voice intake and model-neutral inference work.
- Renumbered this feature's requirements to CHI-063–CHI-069 without rewriting the earlier requirement history.
- Corrected the status wording: training recipe is implemented; gated Rasa audio import is blocked pending the owner's own acceptance/authentication; no checkpoint or deployable TTS backend exists.
- Closed stale repair PR #20 because newer source repairs are already on main; did not merge the stale branch.


## 2026-12-26 — Local backend and integration audit

- Added local Coqui TTS 0.22.0 VITS backend source, with lazy runtime import and no hosted API/model hub path.
- Backend rejects non-hi-IN, non-Devanagari character-input configs, wrong voice IDs, invalid permissions and corrupted model artifacts before loading.
- Added a local model-pack helper and blank rights template; no private voice assets or checkpoint data were added.
- Merged the current main source changes into the feature branch before continuing, preserving the newer Hindi G2P and VoiceKit corrections.
- Backend tests use a fake waveform generator and are contract tests only. They are not evidence of actual neural speech synthesis or ASSET-007 voice similarity.
- Real synthesis remains blocked until the owner supplies a complete local ASSET-007 checkpoint, compatible runtime and independently evidenced permission.


## 2026-12-26 — Offline synthesis CLI

Added scripts/synthesize_hindi.py for owner-run local ASSET-007 WAV generation after model-pack preparation. Input remains local, text is not printed in the CLI report, output is WAV-only and exclusive-create, and no remote API/download path exists. Added four tests for text-file input and output safety. This is an invocation layer; real synthesis still needs a valid local checkpoint/runtime.
## 2026-12-26 — Rasa dataset integrity preflight

### Added
- Added dependency-free validation for the pinned Rasa Hindi female-neutral dataset before the Coqui/PyTorch training stack is imported.
- Cross-checks the JSONL provenance and source splits against all three metadata CSVs, validates transcript equality and strictly rejects Latin/English letters.
- Verifies each WAV path remains inside the private dataset folder, rejects symlink paths, checks SHA-256, and confirms 22,050 Hz mono PCM-16 WAV framing.
- Added training-time failure gates for partial imports, mismatched summaries, altered metadata, corrupted audio, duplicate sample/source paths and held-out test leakage.
- Tightened the Rasa importer to reject Roman/Latin letters rather than silently treating them as Hindi training characters.

### Not performed
- No HF_TOKEN was requested, read, saved or printed.
- No gated Rasa audio was downloaded. No local training, checkpoint generation, ASSET-007 adaptation, real inference or Android integration was run.
- No MARK 38 VAANI or MARK 37 JARVIS files were modified.


## 2026-12-26 — Deterministic test cleanup and training compatibility guard

### Before
- Inference test-double instances relied on implicit TemporaryDirectory finalizers; the owner's unittest run emitted ResourceWarning messages even though assertions passed.
- The VITS trainer depended on Coqui TTS 0.22.0 but did not stop early on Python 3.12. The owner uses a Python 3.12 contract/tools venv, distinct from the pinned trainer's supported interpreter range.
- Active docs mixed earlier model-selection and multilingual states with the current Hindi-only/VITS training recipe.

### Changed
- Registered deterministic cleanup for fake-backend temp artifacts and added explicit-close/garbage-collection regression tests.
- Added `chitra_tts.training_compat` and trainer startup check for Python 3.10/3.11, plus interpreter compatibility tests.
- Corrected Python/training setup instructions, current owner-PC status, milestone roadmap and master-plan status. Added DEC-020 to reconcile current scope and explain legacy duplicate decision labels without rewriting history.

### Not done / gates retained
- No change to main has been made by this branch. The branch is based on the latest main that includes Rasa dataset integrity validation; pull request CI is pending.
- No CUDA device/driver was added; no PyTorch was installed into the user's existing venv. CPU training is unbenchmarked.
- No Rasa import, ASSET-007 adaptation, training run, checkpoint, inference backend, Android build or speech synthesis was performed.
- MARK 38 VAANI S2S files/data/weights/configs were not touched.

## 2026-12-26 — Local VITS adapter audit

- Adapter accepts only a local ASSET-007 hi-IN Devanagari character-input VITS pack.
- Local configuration, permission declaration, and model artifact manifest are required before model load; artifact checksums are verified before the runtime factory is invoked.
- No model download, network inference, fallback voice or Rasa/ASSET-007 identity substitution is implemented.
- Tests use a fake synthesizer and generated test-only checkpoint bytes. The Coqui runtime, a trained model, audio naturalness and speaker similarity have not been verified.
- Pitch shift, non-neutral emotion and breathing audio are explicitly rejected by the adapter.

## 2026-12-26 — Hindi-only VITS transcript normalization audit

### Changed
- Introduced a dependency-free `normalize_hindi_training_text` preprocessing boundary for private Rasa training imports.
- Normalized numeric notation into Hindi spoken words before metadata creation and strict character validation.
- Removed Latin letters and ASCII digits from `HINDI_TRAINING_CHARACTERS`; added tests to prevent their reintroduction.
- Updated the importer and training documentation to describe the preprocessing contract.

### Not done / gates retained
- This change does not download gated Rasa audio, satisfy access acceptance, establish new speaker rights, authorize a training run, create a VITS checkpoint or demonstrate speech generation.
- No secrets, private audio/transcripts, model weights or generated speech were added to Git.
- MARK 38 VAANI remains untouched and separate.

## 2026-12-26 — EthioDeploy status-only service audit

### Added
- Root `main.py`, the `deployment/ethiodeploy` standard-library service and its deploy guide.
- Seven local tests covering allowed routes, status truth, no synthesis endpoint, rejected write methods, HEAD handling, non-echo behavior and port validation.
- DEC-021 and associated requirements, architecture, status, roadmap, registry, tree and history entries.

### Boundaries preserved
- No hosted TTS, cloud inference, speech text/audio upload, transcript processing, database, telemetry, model loading or ASSET-007 asset transfer.
- No third-party package dependency was added. The service is separate from the local CHITRA inference engine.
- MARK 38 VAANI S2S and all other MARK repositories were not accessed or modified.

### Verification boundary
- Local Python 3.13.5 compileall and seven service tests passed.
- EthioDeploy account authorization and live deployment were not performed; no deployment URL is claimed.
## 2026-12-26 — Backend integration and CI completion

- PR #25 merged the local Coqui TTS 0.22.0 VITS adapter, local model-pack manifest creator, ASSET-007 permission template and Hindi WAV CLI.
- PR #33 repaired duplicate VITS path/config/permission validation lines, removed duplicate imports, and extended compileall to include standalone scripts.
- PR #34 restored a valid single assertion context in the Rasa held-out dataset validation test.
- Final main GitHub Actions run #115 passed Python 3.10 and Python 3.12 compilation and 162/162 dependency-free tests.
- Backend tests use fake synthesis and temporary test packs. The real Coqui runtime and a trained ASSET-007 checkpoint were not present or loaded; no actual CHITRA speech sample or model-quality result is claimed.
- The active model/runtime remains NONE pending the complete ASSET-007 data, rights, checkpoint and local runtime gates.


## 2026-12-26 — Latest model-pack hardening verification

The current main commit `43355f65ac7599f9344353ea2009ab2893e6c93c` includes extra validation of local VITS pack creation and manifest model identity. GitHub Actions run #119 passed compile plus 168/168 contract tests on Python 3.10 and 3.12. This remains fake-provider/source verification only; no real ASSET-007 checkpoint was loaded or voice audio generated.
## 2026-12-26 — Hindi-only VITS transcript normalization audit

### Changed
- Introduced a dependency-free `normalize_hindi_training_text` preprocessing boundary for private Rasa training imports.
- Normalized numeric notation into Hindi spoken words before metadata creation and strict character validation.
- Removed Latin letters and ASCII digits from `HINDI_TRAINING_CHARACTERS`; added tests to prevent their reintroduction.
- Updated the importer and training documentation to describe the preprocessing contract.

### Not done / gates retained
- This change does not download gated Rasa audio, satisfy access acceptance, establish new speaker rights, authorize a training run, create a VITS checkpoint or demonstrate speech generation.
- No secrets, private audio/transcripts, model weights or generated speech were added to Git.
- MARK 38 VAANI remains untouched and separate.


## 2026-12-26 — Spoken-Hindi training text normalization

### Changed
- Added a shared training-text normalizer so importer metadata uses spoken Devanagari Hindi rather than raw digits or non-spoken punctuation.
- Rejected Latin/Hinglish and unsupported scripts/graphemes instead of dropping or transliterating them.
- Restricted the training character inventory to the configured Hindi Devanagari set and punctuation.
- Updated canonical CHITRA requirements to 78 unique IDs and reconciled README/status/roadmap/local-backend docs with main CI run #123.

### Verified
- Source commit: `4ba951647a40c58f7ea6243ebd4ecbe13fb435c7`.
- Main CI run #123 passed compile and 175 tests on Python 3.10 and 175 on Python 3.12.
- The tests cover text normalization and code contracts only; they do not prove acoustic pronunciation, training, real inference, target-speaker identity or naturalness.

### Not done
- No private/gated Rasa or ASSET-007 audio was imported/used by this change.
- No training/checkpoint, genuine WAV, Coqui runtime installation, Android app/APK or phone test.
- No MARK 38 VAANI files/data/runtime were changed.


## 2026-12-26 — Prepared Hindi inference contract consistency

### Before
- InferenceEngine ran a second Hindi frontend/G2P pass instead of reusing VoiceKit's canonical preparation result.
- Complete generation delegated an unprepared VoiceRequest through VoiceKit, while optional streaming protocols were typed as raw requests despite the backend requiring PreparedHindiRequest.

### Changed
- Added VoiceKit.prepare_request() and a shared prepared-request synthesis path with strict validation and existing audio-size/format checks.
- Updated complete, sync-stream and async-stream orchestration/protocols to use PreparedHindiRequest; added regression coverage for exactly one frontend call and prepared payloads across the provider modes.
- Added tests that keep the Coqui VITS adapter's streaming capability explicitly unavailable.
- Updated the runbook, requirements, status and changelog to reflect the current contract boundary.

### Verification boundary
- Current main at PR base reported CI run #119 PASS: Python 3.10 and 3.12 each compiled and passed 168 tests.
- This feature branch's new tests have not yet passed CI at the time of this audit entry.
- No actual Coqui model/checkpoint, ASSET-007 WAV generation, speaker similarity, hardware latency or Coqui streaming was tested.

### Safety and isolation
- Only MARK 39 CHITRA-TTS-MODEL was changed. No MARK 38 VAANI or other MARK repository was modified.
- No private recordings/transcripts, embeddings, model weights, credentials or generated personal audio were added to Git.
- No hosted inference, model downloader, silent fallback, alternate speaker or hidden network call was added.
## 2026-12-26 — Rasa spoken-Hindi preflight and duplicate-source audit

### Changed
- Dataset preflight re-runs the exact shared spoken-Hindi normalizer and rejects any manifest/metadata transcript that is not already in normalized form.
- Private importer tracks source split + filename and stable sample IDs to reject duplicate audio records, avoids overwriting existing WAV files and cleans up a new file after a failed import step.
- Removed unreachable duplicate validator raises and added regression tests for numeric normalization and repeated source audio.

### Not done / gates retained
- No Hugging Face authentication, gated Rasa data download, new speaker-rights decision, training run, checkpoint or generated speech was performed.
- Rasa remains a separate female-source baseline and is not ASSET-007. No private media, transcript, token, weights or other MARK project material was committed.
- MARK 38 VAANI remains untouched and separate.

## 2026-12-26 — Rasa byte-identical audio deduplication

### Changed
- The importer de-duplicates audio by the SHA-256 of the completed normalized mono PCM-16 WAV file, in addition to source filename/sample ID checks.
- The dataset validator independently rejects byte-identical audio across different rows, paths and splits, including the held-out test boundary.
- Updated synthetic audio fixtures so valid test rows are distinct; added an exact cross-split duplicate regression.

### Verification
- PR #52 merged as `65e51e2855266a2917224309737ca64b44a378de`.
- Post-merge GitHub Actions run #51973097624 passed compile and dependency-free tests on Python 3.10 and Python 3.12.

### Limits
- Exact byte-level duplicate checking only; near-duplicate/similarity analysis is not implemented.
- No Rasa gated audio, ASSET-007 media, credentials, model weights, VITS checkpoint or real speech was accessed or created.
- MARK 38 VAANI remains separate and untouched.


## 2026-12-26 — Current status and provenance audit

- Removed current-status contradictions that said no adapter source exists, while retaining the fact that no model checkpoint or active synthesis runtime exists.
- Recorded current ASSET-007 pilot evidence and limitations without treating estimated word timestamps as training transcripts.
- Recorded current main CI run #147 and its evidence boundary: package/install/source/tests only.
- No private audio, credentials, model weights or permission documents were accessed or changed.
## 2026-12-26 — Conversation history archive audit

### Changed
- Added a dated CHITRA TTS conversation/evidence archive and index under `docs/CHAT_HISTORY/`.
- Added navigation references to the README, docs index, master plan, requirements, decision index, model registry, project tree and roadmap.
- Recorded terminal output as historical user-provided evidence and kept the local 133-test run separate from CI run #123.

### Privacy, scope and limits
- No private voice media, exact private transcripts, credentials, embeddings, model weights or generated private samples were copied into the archive.
- The archive is limited to records available in this task and is not claimed to be a complete account-wide export. Unknown timestamps remain marked unavailable.
- No technical decision, model candidate, training authorization, runtime or product requirement was changed. MARK 38 VAANI and MARK 37 JARVIS repositories were not modified.


## 2026-12-26 — PR #55 syntax regression and restoration

### Finding
- Main CI after PR #55 failed during compile because four Hindi frontend/VoiceKit files contained malformed duplicate/incomplete source blocks.
- This was a source syntax regression, not a test assertion issue. No neural runtime was loaded.

### Correction and evidence
- Restored `kit.py`, `language/__init__.py`, `normalization.py` and `phonemizer.py` from the previously verified main snapshot `4de4c1b14ebe64ad2b03a286ef3d70fa3a369423`.
- Main run #153 then passed editable package install, compile and 191/191 tests on Python 3.10 and 191/191 on Python 3.12.

### Remaining boundary
- No gated Rasa import, VITS training, checkpoint, real Coqui weights, genuine Hindi WAV, ASSET-007 listening/identity review or Android build was performed.
- EthioDeploy is status-only and has no speech endpoint.
- No MARK 38 VAANI files, datasets or runtimes were changed.


## 2026-12-26 — Final main-branch evidence and project boundary

### Verified
- Main run #153 passed editable package install, compile and 191 tests on Python 3.10 and 191 on Python 3.12.
- Canonical requirements register contains unique CHI-001–CHI-081.
- Current docs distinguish the Rasa training baseline, ASSET-007 target voice, local adapter software and no active loaded neural model.
- EthioDeploy health/status service is status-only; no speech inference route exists.
- MARK 38 VAANI and MARK 39 CHITRA remain separate repositories.

### Not done / release gates
- No Rasa gated import or VITS training/checkpoint.
- No real ASSET-007 checkpoint/model pack, genuine CHITRA WAV, offline inference trace, listening or speaker identity test.
- No native Android source/APK or POCO M6 5G inference.
- EthioDeploy project has not been created by owner authorization; no live deployment URL.
- Private R5 word timings remain estimated/not-for-training; permission is user-attested only.


## 2026-12-26 — CHI-079 Coqui Hindi tokenizer preflight

### Before
- Coqui TTS 0.22.0 silently dropped OOV characters in `TTSTokenizer.encode()` and printed full source text to stdout.
- VITS `add_blank=True` could use the fallback `blank_id == len(vocab)` when no explicit blank symbol existed.
- Hindi punctuation was configured both inside the character inventory and separately as punctuation, risking duplicate symbols with `is_unique=True`.
- VITS model argument `num_chars` retained a generic default rather than the actual Hindi vocabulary size.

### Changed
- Added fail-closed validation of vocabulary membership/uniqueness, special tokens, blank ID, OOV reporting, token sequence length and all emitted token-ID bounds.
- Suppressed tokenizer stdout/stderr and redacted all input transcript content from failure diagnostics.
- Integrated tokenizer preflight over local train/validation/test metadata and fixed smoke sentences before VITS construction; added a validation-only CLI mode.
- Configured punctuation exactly once, an explicit `<BLNK>` symbol, and the exact validated model vocabulary size.

### Verification
- PR #62 merged at `e0e7e0ab38e959d589652772757da2266e5b88ce`.
- CI #157: Python 3.10 and 3.12 PASS, 210 tests each.
- Post-merge main CI #158: Python 3.10 and 3.12 PASS, 210 tests each.
- Tests use a fake Coqui-compatible tokenizer. Real pinned Coqui execution against the private gated corpus has not been performed.

### Safety and isolation
- No private audio/transcripts, HF token, model weights or generated personal audio entered Git.
- No dataset import, training run, checkpoint or hosted inference was started.
- Only MARK 39 CHITRA was modified; MARK 38 VAANI was not touched.



## 2026-12-26 — Hindi INR and identifier normalization (PR #63)

### Changed
- Updated the Hindi number normalizer to read standalone numeric identifiers digit-by-digit when leading zeroes are significant.
- Added rupee/paise wording for INR amounts with up to two fractional digits, preserving more precise decimals without rounding or dropping digits.
- Retained the negative amount marker and normalized padded hours/minutes and padded valid ISO dates as natural spoken values.
- Added focused unit tests and updated the Hindi frontend reference documentation.

### Verification
- PR #63 merged as `3faa75155e56763763ddb2fc9373e45d8de9fcdf`.
- GitHub Actions PR run #159 and main run #160 passed editable installation, compile and 214 tests on Python 3.10 and Python 3.12.
- These are text-normalization tests, not evidence of natural-sounding speech, native-speaker acceptance or a working neural TTS model.

### Isolation
- No voice recordings, transcripts, weights, credentials or generated speech entered Git.
- Only MARK 39 CHITRA was changed; MARK 38 VAANI was not modified.

## 2026-12-26 — PR #63 numeric, INR and date/time normalization

### Change
- Leading-zero identifiers now retain every digit instead of collapsing to a quantity.
- INR decimals up to two places are expanded as rupees and paise; greater precision remains explicitly spoken without rounding.
- Zero-padded date/time components are normalized to natural Hindi number words.

### Verification
- PR #63 merged as `3faa75155e56763763ddb2fc9373e45d8de9fcdf`.
- Main CI run #160: Python 3.10 and 3.12 both passed editable installation, compile and 214/214 dependency-free tests.

### Evidence boundary
- This is text normalization, not an acoustic model change. No training, real model load, genuine speech WAV or native-speaker acoustic evaluation was performed.
- No private audio, transcript, credentials, checkpoint or model weights were added.
## 2026-12-26 — PR #67 documentation reconciliation

### Changes

- `docs/REQUIREMENTS.md`: added the canonical CHI-079 row and recorded the verified CI evidence boundary.
- `docs/PROJECT_STATUS_2026-12-26.md`: synchronized the latest source snapshot and main CI run #160.
- `docs/INDEX.md`: linked the tokenizer preflight module and its regression test file.
- `docs/TREES/PROJECT_TREE.md`: regenerated the file list from the actual 130-blob main tree.

### Verification

- PR #67 was based on main `3faa75155e56763763ddb2fc9373e45d8de9fcdf`, contained one commit and four documentation paths, and merged as `2c767427d9b9cefbc2c60178574f8ebb0f7ae71f`.
- Read-back checks confirmed the CHI-079 requirement row, tokenizer links and 130-file tree.
- No source-code, private voice-data, dataset, checkpoint, model-weight or credential path was changed.
- The PR was documentation-only. The Python workflow is path-filtered to `prototype/python/**` and its workflow file, so no new CI run was triggered for PR #67.

## 2026-12-26 — CHI-080 negative INR precision correction

### Before
- `_currency_words()` passed a negative raw value to `_number_words()`, which already emitted `ऋण`; the INR formatter prefixed a second negative marker.

### Changed
- The currency formatter now passes the unsigned numeric portion into the generic decimal formatter and adds the negative marker once.
- Regression tests cover `₹-1.234` and `₹-0.005` and verify the complete phrase, digit preservation and single marker.
- Source/test fix merged via PR #72; PR #68 carries the corresponding plan, requirement, registry and audit documentation.

### Verification
- GitHub Actions run #161: Python 3.10 and Python 3.12 both passed editable package install, compile and 216/216 dependency-free tests.
- This validates text normalization only. No real Coqui runtime, model load, speech generation, speaker similarity or acoustic quality was tested.

### Safety and isolation
- No private audio, transcript, credentials, embeddings, model weights or generated speech entered Git.
- No new dependency, network inference path or hosted TTS service was added.
- Only MARK 39 CHITRA was changed; MARK 37 JARVIS and MARK 38 VAANI were not modified.

## 2026-12-26 — CHI-080 negative INR precision fix

### Before
- `_currency_words()` passed the negative raw amount to `_number_words()`, which added `ऋण`; the currency formatter then added another negative marker.
- The high-precision negative branch therefore emitted duplicate negative wording for values such as `₹-1.234`.

### Changed
- Pass the sign-stripped numeric text to the generic decimal formatter and apply the negative marker exactly once at the INR formatter boundary.
- Add regressions for `₹-1.234` and `₹-0.005`; keep every fractional digit unchanged.

### Verification
- PR #72 merged as `66f3126f98bfef346f8310c0d40fbbf12894285f`.
- CI #161 passed the PR on Python 3.10 and 3.12; post-merge main CI #163 passed 216 tests on both versions.
- Editable package installation and source compilation passed.

### Safety / project boundaries
- Text-normalization fix only. No training, model load, real speech, speaker match or acoustic-quality claim.
- No private recordings/transcripts, credentials, weights or generated audio were committed.
- Only MARK 39 CHITRA was changed; MARK 38 VAANI was untouched.

## 2026-12-26 — PR #72 / CHI-081 negative INR precision correction

### Before
- The generic number formatter already emitted `ऋण` for a negative number, then the currency formatter prefixed a second negative marker for INR values with more than two fractional digits.

### Changed
- The currency formatter passes the unsigned numeric portion to the generic formatter and applies the negative marker once at the INR boundary.
- Regression tests cover `₹-1.234` and `₹-0.005`, retaining every fractional digit and asserting exactly one `ऋण` marker.

### Verification
- PR #72 merged at main source commit `66f3126f98bfef346f8310c0d40fbbf12894285f` (PR head `ca053d68c04f5350e50682a48bc580c22329679c`).
- GitHub Actions run #163: 216/216 tests PASS on Python 3.10 and 216/216 PASS on Python 3.12; both jobs completed successfully and report `OK`.

### Evidence boundary and isolation
- Hindi text normalization only; no model load, training, checkpoint, genuine speech WAV or acoustic-quality result was produced.
- No private audio, transcript, credentials, embedding, model weights or generated speech entered Git. MARK 38 VAANI was not modified.
## 2026-12-26 — CHI-081 negative INR precision correction

### Finding
- For INR values with more than two fractional digits, `_currency_words()` passed a negative raw value to `_number_words()`, which already emitted `ऋण`; the currency layer prefixed a second marker.

### Fix
- Pass the unsigned numeric portion to the generic decimal formatter, then apply the negative marker once in the currency formatter.
- Regression tests cover `₹-1.234` and `₹-0.005`, checking spoken digits and exactly one negative marker.
- Source/test fix merged via PR #72. The project history uses CHI-081 because CHI-080 is already the canonical requirement for PR #63.

### Verification
- GitHub Actions run #161: Python 3.10 and Python 3.12 both passed editable package install, compile and 216/216 dependency-free tests.
- Text normalization only; no real Coqui inference, model load, audio quality or speaker identity was tested.

### Safety
- No private audio, transcript, credentials, embeddings, model weights or generated speech entered Git.
- No new dependency, network inference path or hosted TTS service was added.
- Only MARK 39 CHITRA was modified; MARK 37 JARVIS and MARK 38 VAANI were not modified.


## 2026-12-26 — CHI-081 audit documentation completion

- Source/test change: PR #72 merged at `66f3126f98bfef346f8310c0d40fbbf12894285f`.
- Documentation follow-up: PR #75 merged at `172fe13ea4c3af66037801ce1a0066ba18de3691`.
- Final behavior: negative INR values with more than two fractional digits emit exactly one negative marker; all decimal digits remain intact.
- Verification: CI #161 passed on Python 3.10/3.12; post-merge source CI #163 passed editable install, compile and 216 tests on each.
- PR #68 was closed unmerged as a duplicate source-fix proposal. No private assets or credentials were added; MARK 38 VAANI remained untouched.

## 2026-12-26 — PR #75 post-merge source CI reconciliation

- Current main documentation commit: `172fe13ea4c3af66037801ce1a0066ba18de3691`; tested source commit: `66f3126f98bfef346f8310c0d40fbbf12894285f`.
- PR #75 documents the CHI-081 negative high-precision INR correction; this follow-up records the post-merge main result rather than only PR validation.
- GitHub Actions run #163: Python 3.10 passed 216/216 tests; Python 3.12 passed 216/216 tests. Both jobs completed successfully.
- No source/runtime/asset change was made by this CI documentation sync; no private asset or VAANI file was touched.


## 2026-12-26 — ASSET-007 R5 archive inventory audit

- Added a standard-library private ZIP preflight with path traversal/symlink/duplicate/size checks, CRC, SHA256 coverage, dataset inventory verification, VAD WAV format and training-readiness checks.
- The report is aggregate/sanitized; no audio bytes, transcript words, permission evidence or private archive entered Git.
- Actual R5 result: ZIP CRC PASS and all 23 listed SHA checks PASS, but manifest inventory FAIL (28 declared, 22 archive data files, 15 declared-but-missing, 9 unlisted, one present README size/SHA mismatch). Four VAD clips pass technical format checks.
- Transcript/rights/data blockers remain: 101 estimated timestamps with zero verified boundaries, four disagreement rows, 13 Latin tokens, one source recording / 34.29 seconds, user-attested-only permission, and no session-disjoint split. Training remains BLOCKED.
- PR #77 CI run #166 passed editable package install, compile and all 224 tests on Python 3.10 and 3.12. These use synthetic archive fixtures; the real Coqui model and private R5 data are not part of CI.


## 2026-12-26 — PR #77 merged and post-merge CI verified

- PR #77 added the local-only ASSET-007 R5 archive preflight and synthetic fixture tests; merged to main at b49141f38affafb10651197fc5977f928a6d3b4a.
- Main Actions run #170 passed Python 3.10 and 3.12 editable package installation, source/test/script compilation and 224/224 tests on each interpreter.
- The actual Library R5 ZIP is checksum-valid but the internal inventory fails. Transcript, word alignment, rights and session-split gates remain blocked. No private file or transcript content was committed.
- The merge changes repository code/docs/tests only; it does not train the model, load Coqui or produce a speech sample.

## 2026-12-26 — CHI-084 R5 fixture and baseline log privacy corrections

### Before
- Two R5 archive tests wrote literal backslash-n text into `SHA256SUMS_R5.txt`, causing the validator to see a malformed checksum line rather than the intended modified test archive.
- The Coqui stdout-redaction regression was defined below `unittest.main()` at module scope, so test discovery did not execute it.
- The baseline Synthesizer call could print the sentence list supplied to `tts()`, exposing private evaluation text in logs.

### Changed
- Corrected the two synthetic checksum fixture writers to use actual newline separators.
- Moved the Coqui output-redaction regression into `RasaBaselineSynthesisTests` before the module main guard.
- Captured stdout/stderr from the Synthesizer call.
- Consolidated the README/current status/roadmap, unique CHI requirement table, ownership register and tracked project tree without deleting dated event history.

### Verification
- PR #87 introduced the stdout/stderr capture. Main run #178 showed the test-discovery/fixture problems.
- PR #89 fixed the test issues and merged at `d49f3f497c3f6efa5a9c7cd08c61205b4e39159d`.
- Main run #181: editable install PASS, compile PASS, Python 3.10 255/255 PASS, Python 3.12 255/255 PASS.
- Tests use synthetic ZIP/checkpoint files and fake synthesizers only. No real Coqui runtime, Rasa corpus import, training, checkpoint or genuine speech generation was tested.

### Safety and isolation
- Private evaluation text is suppressed from third-party Synthesizer stdout/stderr.
- No private recordings, exact transcripts, HF token, permission evidence, model weights/checkpoint or generated speech entered Git.
- Only MARK 39 CHITRA was changed; MARK 37 JARVIS and MARK 38 VAANI were not modified.


## 2026-12-27 — repository and training-state reconciliation

### Reviewed
- Current main branch head and public repository tree.
- Latest Actions main run #181 and its Python 3.10/3.12 jobs.
- Rasa importer, dataset validator, VITS-from-scratch trainer, resume guard, runbook and model registry.

### Findings
- Source CI evidence remains 255/255 dependency-free tests on each supported CI interpreter, plus editable install and compile.
- These tests do not install the Coqui training runtime, import the gated Rasa corpus, train VITS, save a real checkpoint or generate speech.
- No model binary/checkpoint/audio artifact exists in the public Git tree.
- Rasa dataset access/import and local training runtime/compute remain owner-side prerequisites. ASSET-007 remains independently blocked by insufficient session-separated, verified and rights-cleared data.

### Change
- Updated current-state documentation and broadened workflow path filters to run the contract matrix when project documentation changes.
- No private media, transcript, token, model weight, checkpoint or voice embedding was committed.
- No other MARK project was touched.

## 2026-12-27 — CHI-085 CPU-only VITS guard

### Before
- The trainer accepted `--allow-cpu` with its 1000-epoch/batch-size-12 defaults even though the runbook described CPU as a one-epoch, batch-size-one smoke-only path.
- A mistaken CPU invocation could therefore start a long, unbenchmarked run.

### Changed
- Added `require_cpu_smoke_settings` to the pinned training compatibility helpers.
- Wired the VITS trainer to reject CPU-only configurations other than exactly one epoch and batch size one.
- Added focused regression tests and updated the runbook/current requirements.

### Verification boundary
- Source and tests are committed to the CHI-085 branch; pull-request CI is pending.
- No Rasa data import, model training, checkpoint creation, real Coqui inference or WAV generation was performed.
- Only MARK 39 CHITRA is changed. MARK 37 JARVIS and MARK 38 VAANI remain untouched.

## 2026-12-27 — CHI-085 coordination charter

### Reviewed
- Latest main commit and recent contributor history.
- Open PR and issue searches, branch list, ownership register, project index/tree and current CI workflow.
- Latest documentation CI change on main.

### Findings
- Two GitHub accounts were visible in the latest 100 commit records; a third human contributor identity is not verifiable from repository evidence.
- No open PRs or issues were returned at audit start.
- The CI documentation path-filter update was already merged on main by `kgsvideo2025-star` in commit `6e4501d1ff8297e118eef31769a649f491de2515`; the assistant did not duplicate it.
- Existing ownership register had completed CHI-079–CHI-084 but no shared contributor status protocol.

### Change
- Added the three-workstream coordination charter, shared issue #94, CHI-085 reservation and navigation/tree/log records.
- No model/training/inference code, private audio/transcript, credentials, weights, checkpoint or generated speech was changed.
- No MARK 37 JARVIS or MARK 38 VAANI repository was accessed or modified.
- This task is documentation/governance only; no software CI result is claimed.

## 2026-12-27 — CHI-085 no-pull branch-push policy

### Owner direction
- Owner requested that all contributors avoid `git pull` and publish work using Git pushes.

### Policy recorded
- Ban `git pull` and `git pull --rebase` in CHITRA.
- Require pushes only to each contributor's own feature branch.
- Retain protections against direct main pushes, force-pushes and destructive history changes.
- Use GitHub read-only inspection for latest main, branches and PR changed-file lists; pause and coordinate if main moves.
- Keep main integration behind reviewed PRs and owner approval.

### Scope
- Documentation/governance only. No source code, model, training, inference, private dataset, credentials or audio was changed.
- This policy does not claim a local Git CLI push was performed by the assistant.

## 2026-12-27 — connected developer tool boundaries

- Recorded the assistant-visible integrations: GitHub connector, Context7, Replit and Coder.
- Defined their non-overlapping purposes and prohibited treating Replit/Coder app-builder work as a committed change to the CHITRA GitHub repo.
- Preserved one canonical CHITRA repository and owner approval before creating a separate workspace/source of truth.
- Shared issue #94 now contains the owner's no-pull / branch-only push rule and asks each contributor to acknowledge it.
- No external Replit App was modified; no source/model/training/inference code or private dataset was changed.

## 2026-12-27 — Contributor Git workflow governance

### Reviewed
- Existing `AGENTS.md` and `PROJECT_RULES.md`, current repository identity/boundaries and the available GitHub coordination surface.

### Change
- Added an explicit no-`git pull` rule for all CHITRA contributors/agents, required normal non-force `git push`, and a stop-and-coordinate procedure if a push is rejected.
- Required contributors to declare file/task ownership before editing and report commit SHA, tests and blockers after pushing.
- Recorded the rule in GitHub Issue #97 and requested each active contributor's acknowledgment.
- Added guidance to use connected developer integrations appropriately; GitHub remains the source of truth and private voice data/credentials/model assets must not be sent to external coding services.

### Safety and verification
- Documentation-only change. No application source, private recordings/transcripts, tokens, credentials, embeddings, model weights or checkpoints were changed or added.
- MARK 38 VAANI S2S and MARK 37 JARVIS were not modified.
- No local `git pull`, force-push, reset or branch rewrite was executed. These commits were made directly through the GitHub repository integration.
- Python tests, Coqui runtime, model training and speech inference were not run because application code was not changed.

## 2026-12-27 — CHI-087 bounded CPU-only VITS smoke samples

### Before
- CHI-085 rejected CPU training unless explicitly opted into one epoch and batch size one.
- That setting alone did not cap the number of utterances in the full training metadata split; a one-epoch CPU run could still execute many optimizer steps.

### Changed
- Added `CPU_SMOKE_MAX_TRAIN_SAMPLES = 8` and `CPU_SMOKE_MAX_EVAL_SAMPLES = 2`.
- Added deterministic `limit_cpu_smoke_samples` that slices only CPU lists and preserves the complete lists when CUDA is available.
- Applied the helper after the pinned Coqui loader returns train/validation lists and before creating the Trainer, with a fail-closed empty-list check.
- Added four regression tests and updated the runbook/plan/requirement/coordination records.

### Verification boundary
- PR #100 test-first RED was observed on both Python 3.10 and 3.12: package installation and compile succeeded; the full suite ran 265 tests and exactly the four new tests errored because the helper was not yet implemented.
- Production helper/trainer implementation is now on the isolated CHI-087 branch. The post-implementation Python 3.10/3.12 CI matrix is pending; no GREEN claim is made yet.
- No Rasa data was imported, no private ASSET-007 media was read, no checkpoint/training/inference/WAV was produced, and no credentials or weights were committed.
- Only MARK 39 CHITRA is in scope. MARK 37 JARVIS and MARK 38 VAANI remain untouched.

## 2026-12-27 — CHI-087 post-implementation CI verification

- PR #100 run #207 passed package installation and compileall on Python 3.10 and 3.12.
- The full dependency-free test suite passed 265/265 on each interpreter; all four sample-selection regression tests passed.
- The draft PR remains open for Codex and owner review. No branch was merged by the coordinator.
- This is a sample-selection/contract test result only; no real Coqui runtime, approved corpus, VITS training, checkpoint, ASSET-007 inference or audio quality evaluation was exercised.

## 2026-12-27 — CHI-088 strict private dataset manifest review

### Reviewed
- C2 PR #99 changes only `prototype/python/chitra_tts/private_dataset.py` and `prototype/python/tests/test_private_dataset.py`.
- Segment identifiers and transcript annotation IDs now require actual JSON integers. Boolean, float and string values are rejected rather than coerced.
- Segment start/end/duration values must be finite JSON numbers; manifest file paths must be non-empty strings.
- Regression fixtures are synthetic. No private audio, private transcripts or owner-held ASSET-007 material was opened.

### Verification and handoff
- GitHub Actions run #195 passed editable installation, compile and 264/264 tests on Python 3.10 and 3.12.
- Greptile's PR security summary reported no security concern. PR #99 remains open pending owner review/approval.
- No real Coqui runtime, corpus import, training, checkpoint, inference or speech-quality claim is made.
## 2026-12-27 — Post-merge CHI-087 / CHI-088 / CHI-090 reconciliation

### Verified merges
- CHI-087 / PR #100 merged at 2026-12-26 20:35:48 UTC; merge commit `fbb9920497e89afd1abb588995c3f62e9d6b3f1f`. The deterministic CPU sample cap and CUDA pass-through tests are now on main. Codex reviewed source commit `39891aa` with no major issues/unresolved findings.
- CHI-088 / PR #99 merged at 2026-12-26 20:36:02 UTC; merge commit `a465d0de77f73218dbc3d2c37a1f00397463724c`. It changed only the private dataset manifest validator/tests and used synthetic test fixtures.

### Main CI gap / C2 follow-up
- PR #102 merged CHI-090 regression tests before the production implementation. Main runs #218, #219 and #220 failed on eight expected invalid-value coercion subcases (`RasaDatasetValidationError not raised`).
- C2's follow-up PR #103 adds the matching `rasa_dataset.py` validator. Actions run #221 passed 269/269 tests on Python 3.10 and 3.12. PR #103 remains open awaiting owner review/merge; C3 did not edit either C2-owned file.

### Scope / verification boundary
- CHI-092 updates coordination, ownership, master-plan and append-only audit records only.
- No real Rasa corpus, private voice recording, transcript, token, checkpoint, model weight, VITS training, inference or generated WAV was accessed or created.
- MARK 37 JARVIS and MARK 38 VAANI were not accessed or changed.


## 2026-12-27 — CHI-091 Rasa importer rejection privacy task

- C2's PR #104 identifies a privacy issue where `str(exc)` may contain an unsupported transcript character and is currently used as an import rejection counter key/summary output.
- C2 owns `prototype/python/scripts/import_rasa_hindi_female.py`, `prototype/python/chitra_tts/rasa_import_safety.py` and `prototype/python/tests/test_rasa_import_safety.py`.
- Initial changes are test-first; PR #104 has not yet passed both Python matrix jobs. No claim of a completed privacy fix is made at this point.
- C3's CHI-092 work is docs-only and excludes these three paths.
## 2026-12-27 — CHI-091 rejection-message privacy implementation review

### Implemented on C2 PR #104
- `import_rasa_hindi_female.py` now calls `record_rejection(rejected, exc)` instead of using `str(exc)` as a dictionary key.
- The new dependency-free helper maps exceptions to stable, content-free categories only; no exception text, private transcript marker or path is included in the rejection summary.
- Synthetic sentinel tests cover ValueError, TypeError, OSError and RuntimeError categories.

### Verification and limitation
- PR #104 run #224 passed package install and compile on Python 3.10 and 3.12; both new privacy tests passed on both interpreters.
- Overall suite fails on eight CHI-090 summary-count cases that remain in main after test-only PR #102. This is a separate C2 task; production fix PR #103 passed 269/269 on both interpreters in run #221 but remains unmerged.
- C2 will reapply its PR #104 change on a fresh branch after PR #103 merge, then rerun the full suite. No full-suite GREEN claim is made for PR #104 at this point.
- Only synthetic error strings were used. No gated corpus, private transcript/audio, HF token, checkpoint or weight was accessed.
## 2026-12-27 — CHI-092 documentation reconciliation handoff

- Draft PR #105 contains only the six paths reserved by CHI-092; the changed-file list was checked against active C2 PR #103 and #104 and found no source/test overlap.
- PR #105 has no Python workflow checks scheduled for the docs-only diff at the time of this record.
- It remains draft and unmerged because current main's CHI-090 regression tests are red; C2's production follow-up PR #103 passed its own 269/269 Python 3.10/3.12 run but still needs owner merge. The docs PR must not be merged until the base is repaired and the full suite is green.
## 2026-12-27 — CHI-092 ten-file current-state reconciliation

- Extended the docs-only allowlist with `README.md`, `docs/PROJECT_STATUS_2026-12-26.md`, `docs/ROADMAP.md` and `docs/REQUIREMENTS.md` after issue #92 scope addendum.
- Each file now begins with a dated current execution snapshot and explicitly labels run #181 as historical pre-CHI-090 baseline.
- Snapshot distinguishes: main run #220 (eight CHI-090 failures); PR #103 run #221 (269/269 on Python 3.10/3.12, unmerged); PR #104 run #224 (install/compile + focused privacy tests pass, full suite inherits CHI-090 failures).
- Reiterates that the acoustic model/vocoder are not implemented and no gated corpus, training, checkpoint, runtime or genuine WAV exists.
- PR #105 changed scope is now ten documentation files only; it does not intersect C2 source/test workstreams.



## 2026-12-27 — CHI-094 change audit

### Added
- training_budget.py, a standard-library-only estimator for parameter, gradient, optimizer, optional activations, workspace and uncompressed PCM storage.
- report_training_budget.py and synthetic unit tests.
- Compute feasibility documentation and project navigation/status records.

### Boundaries
- Caller supplies numeric assumptions; the tool does not inspect private recordings, transcripts, manifests, local hardware or secrets.
- It does not select or implement the CHI-093 architecture, add third-party source/weights/dependencies, run training or generate audio.
- Existing CHITRA functionality and all other MARK repositories are untouched.


## 2026-12-27 — CHI-094 verification audit

- The final estimator accounts only for explicitly supplied memory components; omitted gradient and activation values remain unknown rather than being guessed.
- PCM duration is parsed as Decimal/integer/string and converted to exact whole sample-frame counts before byte multiplication.
- PR #107 tested source head ab52bd72e3ebede768e56fa40a0ae4840624f22b passed run #232 with 292/292 tests on Python 3.10 and 3.12.
- No architecture, private data, third-party model, runtime dependency, checkpoint, training or synthesis was added.


## 2026-12-27 — CHI-094 compatibility and verification audit

### Preserved and clarified
- Restored the owner-authored FP32 parameter/gradient + two FP32 Adam moments planning default (16 bytes/parameter), explicit workspace and safety-factor assumptions, caller-supplied available-memory comparison, PCM storage margin and exclusive-create JSON report behaviour.
- Kept activation memory explicit: without activation input, the estimate does not claim peak VRAM or a capacity fit. Capacity results are arithmetic comparisons only.
- Added/updated synthetic regression coverage for owner compatibility and failure cases. Intermediate Actions runs #235–#237 failed during test/contract reconciliation and are recorded as failures, not green verification.

### Final branch verification
- PR #107 current head: `40a2bc1831d08971beb256137a838dab219146f3`.
- Actions [run #240](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52052023915): Python 3.10 — editable install PASS, compile PASS, 298/298 tests PASS; Python 3.12 — editable install PASS, compile PASS, 298/298 tests PASS.
- No third-party model code/weights, runtime dependencies, private audio/transcripts, access token, dataset import, checkpoint, training, inference or generated speech was introduced.


## 2026-12-27 — CHI-094 documentation-only verification handoff

- Latest PR #107 head is `52fc1e7561b2415a8df12656d174f46fb1f1230c`; the latest source/test-bearing commit is `40a2bc1831d08971beb256137a838dab219146f3`.
- Actions [run #240](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52052023915) passed editable installation, compile and 298/298 tests on both Python 3.10 and Python 3.12 at the source/test-bearing commit.
- The documentation-only follow-up adds the final project tree, master-plan, changelog, audit, testing-history and sync-history records. No Python source or test file changed after the verified source commit.
- PR #107 remains open for owner review/merge; no direct-main write, merge, pull, force-push, reset or history rewrite was performed.


## 2026-12-27 — CHI-099 change audit

### Added
- `prototype/python/chitra_tts/neural/stochastic_duration.py`: conditional diagonal-Gaussian log-duration distribution, bounded log-scale, masked temporal residual blocks, Gaussian NLL and seeded integer-duration sampling.
- `prototype/python/tests/test_neural_stochastic_duration.py`: synthetic contract tests for masks, padding invariance, finite outputs, NLL, sampling bounds and gradient flow.
- `.github/workflows/neural-stochastic-duration-tests.yml`: isolated optional CPU PyTorch test workflow for Python 3.11/3.12.
- `docs/ARCHITECTURE/CHI-099-STOCHASTIC-DURATION.md` and `docs/LOGS/CHI-099-STOCHASTIC-DURATION.md`, plus reconciled board/roadmap/changelog/audit/testing history.

### Boundaries
- Only the CHI-099 exclusive paths were edited. C2's original CHI-097 claim paths remain excluded.
- No base runtime dependency, upstream TTS code, pretrained weights, dataset, private audio/transcript, token, checkpoint, generated WAV, cloud compute, production inference or Android integration was added.
- The model is a first conditional distribution baseline. It is not an affine flow or full VITS-style stochastic duration predictor.
- Dedicated Actions run #1 (`52058444950`) passed 15/15 tests on Python 3.11/3.12; parent neural run #12 (`52058444808`) passed 19/19 on Python 3.11/3.12; base run #255 (`52058444799`) passed 302 tests on Python 3.10/3.12 with four optional tests skipped. These are synthetic/source-contract checks only and do not establish model training or speech generation.


## 2026-12-27 — CHI-098 / CHI-099 merge and post-merge audit

### CHI-098 — waveform discriminator / adversarial objectives
- PR #111 changed exactly five task paths: discriminator module, adversarial objectives, synthetic tests, dedicated CPU-PyTorch workflow and architecture note.
- PR CI run #1 [52058362620](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058362620) passed 10/10 tests on Python 3.11 and 3.12.
- Owner-side merge: `amanpandit67`, 2026-12-27T04:49:52Z, merge commit `713e294a20db5d5aa58ffc09272fc7d96be0d2ec`.

### CHI-099 — stochastic duration distribution
- PR #113 changed exactly ten paths recorded in the PR; no CHI-098 discriminator paths or C2 CHI-097 reserved paths were touched.
- Corrected PR head `5981880727428dfdd20f8201600f8fcb4703bc8a` passed base run #257 (302 tests each Python 3.10/3.12, 4 optional skips), stochastic run #3 (15/15 Python 3.11/3.12) and parent neural run #14 (19/19 Python 3.11/3.12).
- Merge-commit runs #258 (base: 302 tests each, 4 optional skips), #4 (stochastic: 15/15 each), and #15 (neural: 19/19 each) passed.
- Owner-side merge: `amanpandit67`, 2026-12-27T04:49:40Z, merge commit `75b34eaea45c290ccd2da405bb2186b0a35caaf9`.
- Superseded PR #112 was closed unmerged after the task-ID correction; its branch was not deleted or rewritten.

### Latest main after both merges
- Main SHA `713e294a20db5d5aa58ffc09272fc7d96be0d2ec` includes both PRs; PR #111 was merged after PR #113.
- Main base run #259 passed 303 tests on Python 3.10 and 3.12 (five optional modules skipped).
- Main neural run #16 passed 19/19 on Python 3.11 and 3.12.
- No real dataset, private audio, training, optimizer run, checkpoint, generated WAV, speaker identity evaluation, cloud compute, production inference or Android integration was performed.


## 2026-12-27 — CHI-103 provider-selection audit

- **Base:** `main` at `aba0fc2776f743c18fc426bde6275c77c4a3af49`; isolated branch `docs/chi103-gpu-provider-decision-main-20261227`.
- **Scope:** one new provider-decision research note and additive updates to index, workstream board, task ownership registry, roadmap, master plan, project tree and append-only logs.
- **Non-overlap:** no CHI-101 follow-up source/test paths and no C2 CHI-102 runtime task paths were edited. No source, test, workflow, package or runtime code changed.
- **Evidence:** Kaggle official notebook/efficient-GPU documentation and Google's official Colab FAQ were compared. Published quota/hardware specifications are described as variable/not guaranteed, not as account-level availability.
- **Safety/privacy:** no HF_TOKEN, gated/private dataset, speaker recording, ASSET-007 media, checkpoint, weight, embedding or generated sample was accessed or committed. No hosted session or paid compute was used.
- **Preservation:** all prior work is retained, including CHI-095–CHI-099 custom neural components and merged CHI-101 trainer. This note changes the proposed compute route only.


### CHI-102 — Coqui VITS runtime installation (verified)
- PR #117 was merged by the repository owner at 2026-12-27T04:59:02Z, merge commit `aba0fc2776f743c18fc426bde6275c77c4a3af49`.
- Dedicated run #1 [52059724622](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52059724622) completed successfully on Python 3.10 and 3.11. Both installed `TTS==0.22.0`, used matching CPU-only PyTorch/TorchAudio, passed `pip check`, imported `Synthesizer`, verified the required adapter constructor parameters and passed 8/8 focused tests.
- Base run #264 [52059724619](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52059724619) passed 320 tests on Python 3.10 and 3.12 with six optional skips each.
- This was an isolated CPU runtime install/API check. It did not test CUDA, hosted notebook compatibility, model loading, training or inference.


## 2026-12-27 — CHI-108 post-merge token-ID CI correction

### Before
- CHI-107 PR #122 merged by owner as `410cc27cf700ee58a9670e1062263f5a4f6821b4`.
- Dedicated token-ID workflow run #1 / `52061842397` failed in the Python setup step on both matrix jobs; no package installation, compilation or token-ID tests ran.
- The root cause was a literal backslash before the GitHub Actions `${{ matrix.python-version }}` expression.

### Change
- Corrected only `.github/workflows/hindi-token-id-tests.yml` to use the native matrix expression.
- Updated CHI-107 task log, changelog, change audit and testing history additively.
- All CHI-107 source/tests and CHI-104/105/106 workstreams remain unchanged. No changes were made directly to main; the correction is isolated on `fix/chi108-token-id-workflow-matrix-20261227` for PR review.

### Safety
- No dataset, private transcript, audio, credential, model weight, checkpoint or hosted GPU session was accessed.
- No real-data training, inference, speech generation or release operation occurred.

## 2026-12-27 — CHI-112 post-merge status reconciliation

### Before
- Latest main before reconciliation: bab565aaa4da9bae667166eb33f0fc021fa41f19, the merge commit for PR #126 / CHI-111.
- Workstream board and roadmap still identified main as 713e294a20db5d5aa58ffc09272fc7d96be0d2ec and did not include PRs #120–#126 or their current CI results.
- CHI-111 architecture/task docs still had escaped Markdown code delimiters and the task log still said CI was pending, despite successful PR and post-merge checks.
- The CHI-111 dedicated workflow path filters did not include its architecture and task-log files.

### Added/updated
- Reconciled the board and roadmap with PRs #120–#126, main SHA bab565aaa4da9bae667166eb33f0fc021fa41f19 and current CI evidence.
- Appended the CHI-106 through CHI-111 milestones to changelog and testing history, and an auditable file/scope and blocker record to change audit.
- Corrected CHI-111 Markdown escaping and recorded PR #126 merge plus run #2/#3 and parent neural run #24 results.
- Added CHI-111 architecture/task-log paths to the dedicated acoustic-pipeline workflow filters so documentation edits trigger its synthetic CI.

### Known unresolved owner-owned blocker
- Main Python run #286 / 52065660131 still fails on both Python 3.10 and 3.12 at compileall: prototype/python/tests/test_kaggle_synthetic_cuda_preflight.py contains an unclosed NOTEBOOK assignment (`SyntaxError: '(' was never closed`). The associated Kaggle notebook is invalid JSON, and the Kaggle workflow has duplicate top-level keys/empty step. These are CHI-105/C1 paths and were not edited by CHI-112.

### Safety / preservation
- No model source, model tests, tokenizer IDs, neural configuration, training recipe, base dependencies, private data or audio changed.
- No data-based statistics, training, checkpoint, generated WAV, GPU/cloud activity, inference, Android or release occurred.
- C2 CHI-097 flow/objective and variable-length batching reservations remain untouched; no MARK 37 JARVIS or MARK 38 VAANI changes.

## 2026-12-27 — CHI-114 / DEC-023 अनिवार्य हिंदी आधिकारिक संवाद नियम

### पहले
- रिपॉजिटरी में हिंदी-only उत्पाद अनुबंध (Devanagari `hi-IN`) पहले से था, पर योगदानकर्ताओं और एजेंट्स के संवाद के लिए अलग आधिकारिक भाषा नियम रूलबुक में दर्ज नहीं था।

### जोड़ा गया
- `AGENTS.md` में अनिवार्य हिंदी संवाद अनुभाग जोड़ा गया।
- `PROJECT_RULES.md` में नियम 31 जोड़ा गया।
- `docs/DECISIONS/DEC-023-MANDATORY-HINDI-COMMUNICATION.md` बनाया गया और `DECISION_LOG.md` व `DECISION_INDEX.md` में दर्ज किया गया।
- `docs/LOGS/CHANGELOG.md` और इस ऑडिट लॉग में प्रविष्टि जोड़ी गई।

### सुरक्षा एवं सीमा
- केवल दस्तावेज़/शासन नियम अपडेट किए गए। कोई स्रोत कोड, टेस्ट, वर्कफ़्लो, निजी ऑडियो, ट्रांसक्रिप्ट, टोकन, मॉडल वज़न, या PR #128 / CHI-105 फ़ाइल नहीं छुई गई।
- `docs/COORDINATION/**` को C3 की स्वामित्व नीति के कारण नहीं बदला गया; समन्वय सूचना issue #92 में दर्ज है।

## 2026-12-27 — CHI-117 DEC-023 language-scope clarification

### Before
- PR #129 (`CHI-114`), the `CHI-115` note in `CHI-105` log, and PR #131 (`CHI-116`) mistakenly used Hindi inside repository rulebooks, docs, logs, PR descriptions, and coordination comments.

### Changed
- Rewrote `AGENTS.md` DEC-023 section, `PROJECT_RULES.md` rule 31, `docs/DECISIONS/DEC-023-MANDATORY-HINDI-COMMUNICATION.md`, `docs/DECISIONS/DECISION_INDEX.md` row, `CHI-105` log repair note, and the top status blocks of `README.md`, `MODEL_REGISTRY.md`, `REQUIREMENTS.md`, `ARCHITECTURE.md`, and `PROJECT_STATUS_2026-12-26.md` in English.
- Appended English clarification under `DEC-023` in `DECISION_LOG.md`, keeping append-only history intact.
- Documented clearly: **Hindi (Devanagari) is for direct conversation/chat with the owner only; all repository artifacts stay in English.**

### Safety / preservation
- Documentation/governance only. No Python source, tests, workflows, private audio, transcripts, credentials, model weights, or C2 reserved paths were touched.
## 2026-12-27 — CHI-123 Colab training audit and status reconciliation

### Evidence recorded
- Owner-provided read-only Colab audit confirms acoustic_stats.json exists with 5,466,850 frames, 22,050 Hz, 80 mel channels, train_only split, and 80 mean/scale channels.
- Only step-0000500.pt is present in the private run directory (50.16 MiB). SHA-256 and sidecar size match; safe load passes; all seven neural modules plus generator and discriminator optimizer states are present.
- metrics.jsonl contains training records through step 675. The step-500 checkpoint does not contain the subsequent 175 optimizer/model updates.
- At audit time, no trainer process was listed and the Tesla T4 showed 3 MiB used / 15,360 MiB total at 0% utilization.
- Current trainer source saves model/optimizer state and step/epoch/config values but omits batch cursor, batch size and RNG states. Resume starts batch iteration from the saved epoch boundary, so exact step-675 continuation is unavailable.

### Repository and CI reconciliation
- Main baseline: 147544fd86b4da52f9210577a1c13657f4b85a16 after PR #137 / CHI-122.
- PRs #134–#137 / CHI-119–CHI-122 are merged.
- Main Python contract run #305 and neural component run #34 passed; full custom model/trainer run #8 failed on Python 3.11 and 3.12 at the synthetic CLI smoke test with JSONDecodeError: Extra data because progress JSON lines precede the final JSON document.

### Scope and preservation
- CHI-123 changes documentation only. No Python source, tests, workflows or C1/C2 implementation paths were changed.
- No private audio, transcripts, manifests, acoustic stats, metrics, checkpoint, weights, optimizer state, credentials or tokens were committed.
- The experimental Rasa female-neutral baseline checkpoint is not ASSET-007, not a release pack and not proof of synthesis quality.
- No generated WAV, inference, speaker evaluation or Android inference was performed.


## 2026-12-27 — CHI-124: Exact checkpoint resume & synthetic CLI JSON fix

### Before
- `ChitraTrainer.save_checkpoint()` and `resume_from()` did not store or restore `batch_cursor`, `batch_size`, or RNG states, so `fit()` restarted batch iteration from the beginning of the saved epoch.
- `test_synthetic_smoke_cli_runs_end_to_end` called `json.loads(proc.stdout)` on stdout containing both `train_step` JSON lines and the final summary JSON object, causing `JSONDecodeError` in CI.

### Changed
- `prototype/python/chitra_tts/neural/trainer.py`: Added `batch_cursor`, `batch_size` validation, and hex-encoded CPU/CUDA/sample-generator RNG state persistence/restoration with backward-compatible defaults for older checkpoints.
- `prototype/python/tests/test_chitra_full_model_and_trainer.py`: Added exact-resume equivalence and `batch_size`-mismatch tests; updated CLI smoke test to decode all JSON objects emitted on stdout and verify both `train_step` events and the final payload.
- Updated `README.md`, `docs/MASTER_PLAN.md`, `docs/ROADMAP.md`, `docs/COORDINATION/WORKSTREAM_BOARD.md`, `docs/REGISTRIES/DEVELOPMENT_TASK_OWNERSHIP.md`, and `docs/LOGS/*`.

### Explicitly not changed
- No private dataset, audio, transcript, checkpoint, or credential was accessed or committed.
- No other MARK repository was accessed or modified.


## 2026-12-27 — CHI-128: DEC-022 ASSET-007 model-pack CLI & Rasa baseline 12-case evaluator

### Before
- No CLI existed to package a trained `DEC-022` `ASSET-007` checkpoint into a SHA-256 model pack (`model-metadata.json`, `voice-permission.json`, `model-manifest.json`), and no standalone 12-case baseline evaluator CLI existed for `ChitraFullModel` Rasa checkpoints.

### Changed
- `prototype/python/scripts/create_custom_vits_model_pack.py`: Added fail-closed model-pack builder CLI.
- `prototype/python/scripts/evaluate_chitra_custom_baseline.py`: Added isolated 12-case Rasa baseline evaluator CLI.
- `prototype/python/tests/test_custom_pack_and_baseline_eval.py`: Added dependency-free fail-closed tests and PyTorch end-to-end CLI tests.
- Updated `docs/LOGS/CHANGELOG.md`, `docs/LOGS/CHANGE_AUDIT.md`, `docs/LOGS/TESTING_HISTORY.md`, and `docs/LOGS/GIT_SYNC_HISTORY.md`.

### Explicitly not changed
- No `CHI-126`, `CHI-127`, or `PR #140` files were modified.
## 2026-12-27 — CHI-126: Full-model test helper fix, synthesize CLI test, and pending gates

### Before
- On `main` (`86753d0`), `CHITRA full custom model and trainer tests` failed in `test_exact_resume_matches_uninterrupted_run` and `test_resume_rejects_mismatched_batch_size` with `AttributeError: 'ChitraFullModelAndTrainerTests' object has no attribute '_tiny_config'`.
- `synthesize_chitra_custom.py` lacked an end-to-end subprocess CLI test.
- Remaining owner/hardware/data-gated milestones were scattered across multiple docs.

### Changed
- `prototype/python/tests/test_chitra_full_model_and_trainer.py`: Added `_tiny_config`, `_make_samples`, missing local imports, and `test_synthesize_chitra_custom_cli_runs_end_to_end`.
- `docs/PENDING_GATES.md` and `docs/superpowers/plans/2026-12-27-complete-chitra-custom-tts-and-pending-gates.md`: Created explicit plan and pending-gates tracker.
- Synchronized `README.md`, `docs/MASTER_PLAN.md`, `docs/ROADMAP.md`, `docs/COORDINATION/WORKSTREAM_BOARD.md`, and `docs/LOGS/*`.

### Explicitly not changed
- No private dataset, audio, transcript, checkpoint, or credential was accessed or committed.
- No other MARK repository was accessed or modified.
## 2026-12-27 — CHI-125: Mandatory execution logging and cross-account handoff (`DEC-024`)
- **Scope:** Added `DEC-024` (`docs/DECISIONS/DEC-024-MANDATORY-EXECUTION-LOGGING-AND-HANDOFF.md`), `docs/LOGS/HANDOFF_LEDGER.md`, and rule/registry updates across `AGENTS.md`, `PROJECT_RULES.md`, `docs/DECISIONS/DECISION_LOG.md`, `docs/DECISIONS/DECISION_INDEX.md`, and `docs/LOGS/CHANGELOG.md`.
- **Rationale:** Ensure seamless continuity across the owner's 3 contributor accounts and external Colab/Kaggle GPU accounts without lost context, duplicate work, or secret/weight leaks.
- **Explicitly not changed:** No Python source, tests, workflows, `docs/COORDINATION/**`, private audio/transcripts, `.pt` checkpoints, or credentials were modified or committed.
## 2026-12-27 — CHI-126: Skip overlong token sequences in collator and trainer
- **Scope:** Updated `prototype/python/chitra_tts/neural/batch_collator.py`, `prototype/python/chitra_tts/neural/trainer.py`, `prototype/python/tests/test_chitra_full_model_and_trainer.py`, and `docs/LOGS/*`.
- **Rationale:** Colab resume at `step-0003000` hit a Rasa utterance exceeding `TextEncoderConfig.max_sequence_length` (`512`). Skipping overlong utterances in `collate_hindi_batch` preserves `batch_cursor` compatibility with existing checkpoints without changing model architecture.
- **Explicitly not changed:** Model architecture/positional embedding dimensions (`512`), private data, checkpoints, and credentials.

## 2026-12-27 — CHI-127: ChitraCustomVitsBackend VoiceKit adapter & 12-case evaluation

### Before
- `chitra_tts/backends/` only contained `CoquiVitsBackend` (`TTS==0.22.0`); the `DEC-022` custom `ChitraFullModel` had no `VoiceBackend` adapter connecting it to `VoiceKit`, `InferenceEngine`, or `run_hindi_evaluation`.

### Changed
- `prototype/python/chitra_tts/backends/chitra_custom.py`: Added `ChitraCustomVitsBackend` with fail-closed `ASSET-007`, permission-declaration, SHA-256 manifest, and lazy PyTorch/neural loading.
- `prototype/python/chitra_tts/backends/__init__.py`: Exported `ChitraCustomVitsBackend`.
- `prototype/python/tests/test_chitra_custom_backend.py`: Added dependency-free fail-closed tests and PyTorch end-to-end `VoiceKit` + 12-case evaluation tests.
- Updated `docs/LOGS/CHANGELOG.md`, `docs/LOGS/CHANGE_AUDIT.md`, `docs/LOGS/TESTING_HISTORY.md`, and `docs/LOGS/GIT_SYNC_HISTORY.md`.

### Explicitly not changed
- No `CHI-126` or `PR #140` files were modified.
- No private dataset, audio, transcript, checkpoint, or credential was accessed or committed.

## 2026-12-27 — CHI-128: Sync handoff ledger and pending gates with main
- **Scope:** Updated `docs/LOGS/HANDOFF_LEDGER.md`, `docs/PENDING_GATES.md`, `docs/LOGS/CHANGELOG.md`, and `docs/LOGS/CHANGE_AUDIT.md`.
- **Rationale:** Align handoff and pending-gate docs with `main` (`0ee843b`, PRs `#140`–`#143` merged) and the `step-0003000` Colab resume state.
- **Explicitly not changed:** No Python source, tests, workflows, `docs/COORDINATION/**`, private audio/transcripts, `.pt` checkpoints, or credentials.

## 2026-12-30 — CHI-129: Incoming Hindi TTS research and contributor reading gate

- **Scope:** Added the owner-supplied local Hindi TTS/voice-cloning research intake digest; updated `AGENTS.md`, `PROJECT_RULES.md`, `docs/INDEX.md`, `docs/MASTER_PLAN.md`, the contributor roster, workstream board and append-only project logs.
- **Rationale:** Preserve new research for future review and require every contributor/agent to read the current research, plans, decisions, registries and coordination records before each task.
- **Decision boundary:** The report has not been independently revalidated and is not an approved model/architecture decision. DEC-022 and all current project, privacy and rights rules remain unchanged.
- **Explicitly not changed:** No Python source, tests, workflows, dependencies, model registry, model weights, private data, voice assets, dataset import, training, Android files, deployment or MARK 37/38 repositories.

## 2026-12-30 — CHI-131: Log Colab GPU training progress through step-0009750 (DEC-024)
- **Scope:** Updated `docs/LOGS/HANDOFF_LEDGER.md`, `docs/LOGS/CHANGELOG.md`, and `docs/LOGS/CHANGE_AUDIT.md`.
- **Rationale:** Record the completed Colab T4 GPU session (`step-0009750.pt` saved on Shared Google Drive; `metrics.jsonl` at `step 9800`, `epoch 3`) per `DEC-024` for seamless resumption from another account.
- **Explicitly not changed:** No Python source, tests, workflows, private audio, `.pt` checkpoints, or credentials.
## 2026-12-30 — CHI-130: Fix CUDA generator device index mismatch in synthesis
- **Scope:** Updated `prototype/python/chitra_tts/neural/stochastic_duration.py`, `prototype/python/scripts/synthesize_chitra_custom.py`, `docs/LOGS/CHANGELOG.md`, and `docs/LOGS/CHANGE_AUDIT.md`.
- **Rationale:** `torch.Generator(device="cuda")` has `index=None` while model tensors on CUDA have `index=0`, causing `ValueError: generator and distribution must share a device.` in `synthesize_chitra_custom.py`.
- **Explicitly not changed:** Model architecture, checkpoints, private data, and credentials.


## 2026-12-31 — CHI-132: Hindi female transcript prompt handoff

- **Scope:** Added `docs/VOICE/HINDI_FEMALE_TRANSCRIPT_PROMPTS_HANDOFF.md`; updated the documentation index, master plan, roadmap, coordinator board, ownership register, project tree and required append-only logs/handoff records.
- **Content:** 110 generic prompt strings across 11 batches; four first-person masculine forms explicitly flagged; future Batch 12 onward capped at 2–4 words per prompt.
- **Privacy:** No ASSET-007/private source audio, private transcript, embedding, permission evidence, credentials, model weights or checkpoint was accessed or added. The text examples are generic public prompts and are not copied from the Rasa dataset.
- **Decision boundary:** No model, dataset, training recipe, architecture, rights or inference decision changed. No audio was recorded or verified as part of this task.
- **Explicitly not changed:** Python/source, tests, workflows, model code, dataset imports, training runs, Android files, deployment and other MARK repositories.

## 2026-12-31 — CHI-133: Log Colab GPU training progress through step-0016250 (DEC-024)
- **Scope:** Updated `docs/LOGS/HANDOFF_LEDGER.md`, `docs/LOGS/CHANGELOG.md`, and `docs/LOGS/CHANGE_AUDIT.md`.
- **Rationale:** Record the completed `amanpandit` Colab GPU session (`step-0016250.pt` / `step 16350`) and private `asset007_dataset` prep summary per `DEC-024` for immediate resume from the owner's main account.
- **Explicitly not changed:** No Python source, tests, workflows, private audio, `.pt` checkpoints, or credentials.
