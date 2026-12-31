# Changelog

## 2026-12-26 — Initial MARK 38 CHITRA bootstrap
- Created the independent CHITRA TTS MODEL repository baseline.
- Carried forward the complete eight-file MARK 37 JARVIS Hindi/offline TTS research pack as a source snapshot.
- Added project plan, architecture, requirement register, roadmap, decisions, model/asset/dependency registries, project tree and append-only logs.
- Ported the TTS-specific IndicF5 Python adapter, provider contract, fail-closed facade, private-demo helpers, Windows setup/download/reference preparation scripts and dependency-free tests into the CHITRA namespace.
- Added Python CI workflow.
- No private media, reference transcript, key, model weights, generated audio or Android app code was added.
- No new CHITRA model training/fine-tuning or real synthesis was performed as part of this bootstrap.

- Added the original JARVIS language-neutral provider contract as an additional source snapshot.
- Recorded successful CI evidence for the 24-test Python suite on both Python 3.10 and 3.12.


## 2026-12-26 — Basic ASSET-007 Windows test GUI
- Added a minimal Tkinter GUI that accepts new Devanagari Hindi text, uses the selected ASSET-007 reference, requires the exact reference transcript and explicit speaker/model-term acknowledgements, and writes a local WAV.
- Reused the existing fail-closed IndicF5 backend and VoiceKit; there is no alternate speaker or system-TTS fallback.
- Added local reference preparation limited to trimming, mono 24 kHz PCM conversion and short trailing silence; no EQ, pitch shift or denoise is applied.
- Added a Windows PowerShell launcher and six reference-helper tests.
- The user's original OGG and derived private WAV are included only in a separate personal test ZIP; no private media or transcript is committed to GitHub.
- Actual model setup/download, first inference and owner listening/voice-match approval remain pending.


## 2026-12-26 — Windows tester startup reliability
- Added root-level SETUP-CHITRA-TEST.ps1 and START-CHITRA-TEST.ps1 entrypoints so the setup and model-download sequence is discoverable from the extracted project root.
- Added a visual Windows quick-start guide.
- Changed the inner tester launcher to require only its Python environment and GUI source; missing model weights are shown as a warning and missing reference audio can be prepared from the GUI.
- Added contract tests for entrypoint paths, Windows PowerShell 5.1 compatibility and no security-policy bypass.
- No private media, transcript, generated WAV, model weights or credentials were added.
- Actual Windows execution, model download and real inference remain unverified.


## 2026-12-26 — Model candidate reassessment and offline WAV diagnostics
- Rechecked the current official IndicF5 and Indic-Speak model cards and Hugging Face Hub metadata.
- Kept IndicF5 as the first ASSET-007 reference-conditioning candidate; recorded current gating, weight size, model revision and speaker-permission requirements.
- Rejected Indic-Speak as the ASSET-007 path because its current model card explicitly says it does not support voice cloning and uses library voices.
- Added a frozen 12-case Hindi text-only evaluation corpus for later local listening/regression work.
- Added standard-library WAV diagnostics and a GUI action for sample-rate/channel/PCM validation, duration, peak/RMS, clipping, near-silence and DC offset.
- Added six WAV-diagnostics tests and five Hindi evaluation-runner tests (11 new dependency-free tests total). They use synthetic WAV data/fake backends and do not prove real model synthesis or speaker similarity.
- Added a GUI action to run all 12 Hindi evaluation cases locally; generated WAVs/reports remain in the ignored output folder.
- Added the full Windows owner testing runbook and blank human listening scorecard. CI run 51915406620 passed compile and all 44 tests on both Python 3.10 and 3.12.
- No model weights, private audio, transcript, embeddings, generated WAV or credentials were added.


- PR #4 merged to main at f677965506e1434fd7b5c45ab52b17c6e18278b9; post-merge main CI run 51915616345 passed compile and 44 tests on both Python 3.10 and 3.12.


## 2026-12-26 — Reference integrity and pinned model verification
- Bound the prepared ASSET-007 reference transcript to a fingerprint of the selected source path, source size, modification time, SHA-256, start offset and clip duration.
- The GUI clears the old transcript and prepared state when the recording/crop selection changes and refuses generation/evaluation until the exact new clip is prepared and transcribed.
- Added a pinned local model integrity manifest covering IndicF5 config, custom model code and weights.
- The downloader checks the exact 1,402,789,408-byte weight file, then records local SHA-256 values. Backend verifies all required file hashes before the first model load and fails closed on mismatch.
- Added Windows setup preflight for Python 3.10 x64, Git, FFmpeg/FFprobe and at least 8 GiB free space; setup also records the resolved package freeze inside the ignored virtual environment.
- Added focused reference-selection, model-integrity, backend and Windows-setup tests. CI pending.
- No private voice audio, transcript, generated WAV, model weights or credentials were added to Git.

## 2026-12-26 — Android architecture and AI Studio handoff plan
- Expanded the complete CHITRA TTS and native Android architecture, including model/voice/reference boundaries, local storage, inference adapter, audio output, privacy and offline gates.
- Recorded the owner's strict Liquid Glass-only UI requirement and prohibited futuristic/cyberpunk/HUD/neon styling.
- Added docs/GOOGLE_AI_STUDIO_MASTER_PROMPT.md as the single copy-paste Google AI Studio prompt for native Kotlin + Jetpack Compose and local IndicF5 integration.
- Added Android requirements CHI-029 through CHI-037, M7 delivery sub-gates, dependency/model registry notes and navigation.
- This is documentation and handoff planning only. It does not add Kotlin/Gradle source, convert the model, run Android inference or build an APK.
- Preserved the offline-only rule, ASSET-007-only voice path and private voice-data boundary.


## 2026-12-26 — Correct canonical project identity to MARK 39
- **Owner instruction:** Confirm CHITRA TTS MODEL as MARK 39; MARK 38 remains assigned to VAANI S2S MODEL.
- **Correction:** Current identity documents changed from MARK 38 to MARK 39: README, AGENTS, PROJECT_RULES, MARK_PROJECT_REGISTRY, MASTER_PLAN and CHI-001 in REQUIREMENTS.
- **Decision record:** Added DEC-009 to supersede the number in DEC-001 without deleting or rewriting historical decisions.
- **Historical preservation:** The initial bootstrap changelog/audit entries remain intact. This appended correction identifies their MARK 38 label as the original numbering mistake.
- **Scope:** Documentation/identity only. No TTS source, model, reference media, dataset, private voice data, dependencies, runtime, CI workflow or release artifact changed.
- **Verification:** Updated files are read back from the PR branch. Application tests/build and real TTS inference are NOT RUN; this documentation correction does not claim any runtime verification.
- **Deployment:** None. No model or APK published.


## 2026-12-26 — Owner-requested IndicF5 retirement from active CHITRA source
- Retired the IndicF5 proof-of-concept from active CHITRA implementation; no replacement model was selected.
- Removed the candidate-specific Python backend, pinned model-integrity helper, upstream setup/download scripts, synthesis example, Windows tester GUI, root-level setup/start entrypoints and tests tied to those paths.
- Preserved generic provider contracts, fail-closed VoiceKit, local I/O helpers, reference-audio preparation/fingerprinting, WAV diagnostics, the text-only Hindi corpus and fake-backend evaluation tests.
- Reworked current plans, architecture, registries, requirements, roadmap, Android handoff and owner testing documentation to show that no active model/backend exists and Generate must remain unavailable.
- Preserved prior IndicF5 research, upstream provenance and earlier changelog/audit entries as historical records; added a clear archival notice to the reassessment.
- No model weights, private voice material, generated speech or credentials were present in the tracked repository tree. No replacement backend, cloud service or alternate voice was added.
- CI for this removal batch: pending at the time of this log entry; no real inference was run.

## 2026-12-26 — IndicF5 retirement merged to main
- PR #7 merged by squash as main commit `8e2229a765b4f232e3abd0c7859aaf9b613cdd40`.
- Post-merge GitHub Actions run 51958744562 passed compile and dependency-free tests on Python 3.10 and 3.12.
- The active model registry now contains no selected model. Historical research remains archived; no replacement candidate was added.

## 2026-12-26 — Local-only private voice dataset preparation
- Added a model-independent dataset helper and CLI to convert VAD segments to mono 24 kHz PCM-16 WAV and write a local JSONL manifest, audio hashes and a transcript template.
- Added validation for segment IDs, duration ranges, manifest-relative file paths and explicitly human-verified transcript entries; added five focused unit tests.
- Prepared a first private pilot locally: four VAD windows totaling 34.29 seconds plus a cleaned master. Exact transcripts remain pending; no split or training readiness is claimed.
- Added privacy, annotation, data-sufficiency and permission gates to documentation and registries. Private media, exact transcript text and per-file hashes were not committed.
- No ASR model, hosted API, TTS model, training/fine-tuning, speaker embedding or synthesis backend was added.
## 2026-12-26 — Dependency-free language frontend v1 foundation
- Added a model-agnostic language package for Unicode normalization, script-based locale routing, Hindi/English number wording, ISO date/time/currency/percent/symbol expansion and punctuation-preserving sentence segments.
- Added Hindi Devanagari IPA starter rules and common-word overrides plus a limited English IPA lexicon with explicit unsupported-word reporting and local custom-lexicon registration.
- Added unit tests and a language frontend guide.
- No third-party runtime dependency, network service, model, backend, private audio or transcript was added.
- Implementation is partial; CI and native-language quality review are required before stronger support claims.

## 2026-12-26 — Provisional transcript retention and training-gate correction
- Added the owner-supplied Hindi/Hinglish wording as a private provisional draft attached to the four VAD windows; it is not claimed to be acoustically verified.
- Updated the local dataset helper to preserve unverified draft text separately from the verified `text` field; verified training labels remain blank until explicitly checked.
- Added a focused unit test proving draft text is retained without being promoted to verified text.
- Confirmed training readiness remains BLOCKED for the 34.29-second one-session pilot; no TTS training or fine-tuning was initiated and no model candidate was selected.
## 2026-12-26 — Strict Hindi-only frontend and model input boundary
- Narrowed the active CHITRA input contract to Devanagari Hindi (hi-IN); English, Hinglish, Romanized Hindi and other locales/scripts are rejected.
- Added Hindi-only number/date/time/INR/unit/symbol normalization and strengthened Devanagari phoneme handling for nukta, aspiration, conjunct aksharas and nasalization; medial schwa and broad lexicon coverage remain partial.
- Connected the Hindi-only frontend to VoiceKit. The model boundary now receives PreparedHindiRequest containing normalized Hindi text and word-level Hindi phoneme strings.
- Added an in-house Hindi-only acoustic-model/vocoder blueprint for the owner-approved direction. No third-party model/checkpoint or runtime dependency was added; no model training or real inference was performed.
- Preserved strict MARK 38/39 separation and all existing offline, privacy, ASSET-007 and IndicF5-retirement rules.


## 2026-12-26 — Language frontend v2 and training-host preflight integration

- GitHub Actions PR run #44 / 51961992163: SUCCESS.
- Python 3.10: compile PASS; 62/62 unit tests PASS.
- Python 3.12: compile PASS; 62/62 unit tests PASS.
- Tests cover memory/GPU output parsing and host inventory report assembly with mocked hardware, including missing-workspace rejection.
- This does not verify the owner's GPU/driver, CUDA installation, real model, dataset or training run.

- Added partial Hindi G2P regression coverage, cautious Romanized-Hindi conversion, English starter routing/lookup, and Marathi/Bengali/Tamil starter IPA packs.
- Added a text-only language pronunciation development corpus; it contains no private audio and is not a native-speaker gold standard.
- Added read-only training host preflight for Python, CPU, RAM, storage, NVIDIA and PyTorch/CUDA visibility.
- Added a separate optional candidate-neutral audio/data requirements profile; the base contract package remains dependency-free.
- Renumbered requirement and decision records to ensure every current ID is unique after the private-dataset and frontend batches.
- No TTS model/backend, weights, provider, model download, real synthesis, speaker embedding or training loop was added.
- Language packs remain partial; native-speaker reviews and held-out acceptance data are pending.

## 2026-12-26 — Natural voice / prosody foundation

- Added dependency-free ProsodySettings, pause/intonation planning, emotion metadata and optional breath-placement markers; preserved existing rate/pitch fields in VoiceRequest.
- Added VoiceKit.plan_prosody() for metadata planning without requiring or activating a synthesis backend.
- Added 12 focused tests and owner-facing natural-voice documentation.
- No model, backend, runtime dependency, hosted API, voice sample, breathing audio or private voice data was added.
- Actual acoustic naturalness, audible control effects and real breath generation remain BLOCKED pending a separately approved local backend and human listening review.

## 2026-12-26 — Hindi-female VITS training path

- Recorded owner scope: first model Hindi-only, female, neutral; English and other languages deferred.
- Added Devanagari grapheme inventory and unit tests for vowels, consonants, matras, nukta, digits, conjuncts and barakhadi.
- Added read-aloud prompts for additional same-speaker ASSET-007 recording coverage.
- Added an authenticated importer for the pinned AI4Bharat Rasa Hindi corpus, female-neutral filter, local WAV conversion, SHA-256 manifest, deterministic validation and held-out test preservation.
- Added a Coqui TTS 0.22.0 VITS trainer that initializes from random weights and refuses incomplete/mismatched dataset imports.
- Added training instructions and DEC-014. Raw corpus import and model training have NOT run: Rasa files are gated and require the owner's Hugging Face terms acceptance and local token.
- Rasa voice is a separate studio speaker, not ASSET-007. No checkpoint, real inference or voice-identity match is claimed.
## 2026-12-26 — Owner-requested Hindi-only language scope

- Restricted the active CHITRA language registry and normalizer to Hindi (hi-IN), Devanagari input.
- Removed the active Romanized-Hindi module and removed English, Hinglish, Marathi, Bengali and Tamil from runtime support.
- Latin-script tokens embedded in Hindi text are reported as unsupported rather than guessed.
- Replaced multilingual regression seeds with Hindi-only tests and a Hindi-only text pronunciation corpus.
- Fresh CI is required; prior multilingual v2 CI remains historical evidence only.
- No hosted API, TTS backend, model weights, private voice data or audio synthesis was added.
## 2026-12-26 — Model-neutral inference engine foundation

- Added `prototype/python/chitra_tts/inference.py` above the existing VoiceKit provider boundary.
- Added complete PCM-16 WAV structural validation and synthesis/audio-duration/real-time-factor reporting.
- Added optional pull-based PCM-16LE streaming contracts, sequence/frame/format/chunk-size checks, first-audio elapsed-time measurement and stop-on-error behavior.
- Added explicit local runtime attestation and load/unload hooks; no download, provider selection, model dependency or fallback voice.
- Added deterministic inference-engine tests with test doubles only; CI result pending at this log entry.
- M2 model approval and M3 real local inference remain BLOCKED. No model weights, private audio/transcript, generated audio or credentials were added.

## 2026-12-26 — Split optional training dependencies after Windows install report

- Simplified requirements-training-tools.txt to NumPy, SoundFile, PyYAML, tqdm and psutil so basic preparation is not blocked by SciPy/librosa wheels.
- Moved SciPy and librosa into requirements-training-audio.txt, and TensorBoard into requirements-training-monitoring.txt.
- Added a PyPI index diagnostic and cautions against disabling TLS verification or sharing package-index credentials.
- This is a dependency-profile/documentation correction; no PyTorch, CUDA, model, dataset or training loop was added.

## 2026-12-26 — Maya 2 Native research-only candidate screen

- Recorded DEC-018: owner approval is limited to a public-source/documentation evaluation of Maya 2 Native.
- Added a Hindi/reference-conditioning, runtime/hardware, license/data-provenance and Natural Voice feature-gap assessment.
- Kept the in-house Hindi-only VITS direction and Hindi-only product contract unchanged; the active synthesis runtime remains None.
- No model weights/source/dependencies, private voice data, generated audio, provider adapter or hosted API were added.
- Hardware, ASSET-007 permission/reference, immutable checkpoint hash, full license review and actual offline inference remain blocked pending separate adoption approval.


## 2026-12-26 — Hindi-female training decision and CI status reconciliation

- Corrected the VITS baseline training decision reference to unique DEC-019; DEC-014 remains the model-neutral inference orchestration decision and DEC-017 remains the Hindi-only product-language scope decision.
- Renumbered the new Hindi-female training requirements to CHI-063 through CHI-069 so they do not reuse earlier IDs.
- Reconciled the roadmap and model registry: VITS training recipe is selected, but gated corpus import, training and checkpoint creation have not run; synthesis runtime remains unavailable.
- The older repair PR #20 was closed as superseded by newer Hindi-pipeline repairs already on main.


## 2026-12-26 — Local VITS backend adapter

Added a local Coqui TTS 0.22.0 VITS adapter for an explicitly supplied Hindi hi-IN ASSET-007 model pack. Added permission and model-file checksum verification, local WAV assembly, VITS duration-scale rate control, punctuation pause insertion, a local model-pack metadata/manifest creator and backend contract tests with an injected fake synthesizer. Also restored the Hindi frontend/package modules from the last known-good source snapshot while incorporating the latest main-branch frontend repairs. No trained ASSET-007 checkpoint or generated voice sample is included or claimed.


## 2026-12-26 — Local synthesis CLI

Added a small command-line entry point for local Hindi synthesis once a permitted ASSET-007 model pack exists. It accepts Devanagari text or a UTF-8 text file, uses the local InferenceEngine/Coqui VITS adapter, records synthesis timing metadata and refuses to overwrite an existing WAV. Added four CLI contract tests. No model or voice sample is bundled.
## 2026-12-26 — Hindi-only Rasa training data integrity guard

- Added a standard-library validator for the pinned Rasa Hindi female-neutral import, including provenance, manifest, split isolation, CSV transcript matching, per-file SHA-256, safe paths and PCM-16 WAV properties.
- Connected the validator to the VITS trainer before importing PyTorch/Coqui or initializing a model.
- Rejected Latin/English letters in the Rasa importer to keep the training corpus aligned with the Hindi-only product scope.
- Added generated-fixture tests for valid packages, altered WAVs, transcript mismatches, Latin text, path traversal and held-out test protection.
- No gated corpus download or training was performed; CI is pending.


## 2026-12-26 — Test cleanup and VITS environment guard

- Fixed the inference test double's temporary-directory lifecycle by registering deterministic cleanup on backend close and garbage collection; added tests for both paths to remove the ResourceWarning source seen in the owner-PC run.
- Added a dependency-free compatibility guard so the VITS 0.22.0 trainer stops before loading dependencies when run outside Python 3.10/3.11. Added tests for supported and rejected interpreter versions.
- Rewrote the Python and training guides to make the Hindi-only product boundary, approved Rasa/VITS recipe, data-integrity validation, Python environment split, and CPU-vs-CUDA status explicit.
- Reconciled the training infrastructure, roadmap and master plan against latest main's Rasa manifest validator and the owner's actual preflight (no NVIDIA GPU/PyTorch in the contract venv).
- No package was installed, dataset imported, private voice data accessed, model trained, checkpoint created or audio synthesized as part of these changes. Branch CI is pending.

## 2026-12-26 — Local ASSET-007 VITS backend adapter

- Added an optional local Coqui TTS 0.22.0 adapter, model-pack manifest creator and permission template.
- Added fail-closed checks for ASSET-007 identity, Hindi character-input config, local permission declaration, model file hashes and offline-only inference.
- Added fake-synthesizer tests for local WAV packaging, checksum/permission rejection and supported control boundaries.
- No ASSET-007 checkpoint, private recordings, permission evidence or generated speech is included. Real model inference remains blocked.


## 2026-12-26 — EthioDeploy status-only service

- Added a root Python entrypoint and a standard-library HTTP service exposing only `/healthz` and `/v1/status`.
- The service reports synthesis unavailable, rejects write methods, does not accept or log user text/audio, and adds no model/runtime dependency or database.
- Added seven local HTTP/security tests and an owner-run deployment guide.
- Recorded DEC-021: EthioDeploy is status-only; all speech generation remains local/offline.
- No private voice assets, transcripts, model weights, credentials or generated audio were added. No EthioDeploy account was connected and no hosted deployment is claimed.
## 2026-12-26 — Backend merged and CI stabilized

Merged the local ASSET-007 Coqui VITS adapter, private model-pack metadata/manifest helper, permission template and offline Hindi text-to-WAV CLI. Fixed post-merge duplicate validation blocks and the malformed Rasa held-out dataset test assertion; compileall now covers standalone scripts as well as package/tests. Final main CI run #115 passed on Python 3.10 and 3.12 with 162/162 tests. This verifies software contracts only; no real ASSET-007 checkpoint or genuine WAV exists yet.
## 2026-12-26 — Hindi-only VITS training transcript normalization

- Added a dependency-free training-text normalizer so the Rasa importer writes spoken-form Hindi, not raw numeric notation, into VITS metadata.
- Expanded Devanagari/ASCII numerals, supported dates, times, currency and percentages into Hindi words before character validation.
- Removed Latin letters and ASCII digits from the VITS character inventory; the training alphabet is now Devanagari Hindi plus approved punctuation.
- Added regression coverage for Hindi-only rejection, numeric expansion, currency/date normalization and alphabet boundaries.
- No dataset was downloaded, no model was trained, no checkpoint/audio was created, and no MARK 38 VAANI project content was touched.

## 2026-12-26 — EthioDeploy status-only service

- Added a root Python entrypoint and a standard-library HTTP service exposing only `/healthz` and `/v1/status`.
- The service reports synthesis unavailable, rejects write methods, does not accept or log user text/audio, and adds no model/runtime dependency or database.
- Added seven local HTTP/security tests and an owner-run deployment guide.
- Recorded DEC-021: EthioDeploy is status-only; all speech generation remains local/offline.
- No private voice assets, transcripts, model weights, credentials or generated audio were added. No EthioDeploy account was connected and no hosted deployment is claimed.

## 2026-12-26 — Spoken-Hindi Rasa training text and Devanagari-only inventory

- Added deterministic normalization of private Rasa transcripts into spoken Hindi before writing VITS metadata.
- Expanded supported numerals, dates, time, currency and punctuation to Hindi words.
- Rejected Latin/Hinglish/other scripts and unsupported graphemes; did not silently transliterate or drop text.
- Restricted the VITS training alphabet to Devanagari characters and approved punctuation.
- GitHub Actions run #123 passed compile and 175/175 tests on Python 3.10 and 175/175 on Python 3.12.
- No Rasa audio import, VITS training, checkpoint, real Coqui inference or generated audio was performed.


## 2026-12-26 — Prepared Hindi inference contract consistency
- Centralized provider request preparation in `VoiceKit.prepare_request()`; it performs the strict Hindi-only normalization/G2P pass once and returns normalized text plus `PreparedHindiRequest`.
- Updated complete inference and optional synchronous/asynchronous PCM streaming to pass the same `PreparedHindiRequest` contract to backends.
- Removed the inference engine's duplicate legacy frontend path and added a regression test proving the canonical Hindi frontend runs once.
- Added a Coqui VITS regression test confirming the adapter does not advertise or fake streaming; stream requests fail closed.
- No model weights, private voice material, credentials, downloads, network inference or alternative voice were added. MARK 38 VAANI was not modified.
- Feature-branch CI is pending at the time of this changelog entry.
## 2026-12-26 — Rasa spoken-Hindi preflight and duplicate-source protection

- Strengthened dataset validation to require transcript idempotence under the same spoken-Hindi normalizer used by the importer. Raw Devanagari/ASCII numerals cannot bypass preprocessing and reach VITS metadata.
- Removed unreachable duplicate error raises from the Rasa validator.
- Hardened the private importer to skip repeated source-audio records and deterministic sample IDs, avoid overwriting existing WAVs, and remove a newly written WAV if a later import step fails.
- Added regression tests for unnormalized numerals and duplicate source audio.
- No gated corpus import, VITS training, checkpoint, generated audio, credentials, private speaker material or MARK 38 VAANI changes were involved.

## 2026-12-26 — Rasa byte-identical audio deduplication

- Added exact WAV SHA-256 duplicate detection to the private importer and fail-closed dataset validator, including across train/validation versus held-out test splits and across different filenames/paths.
- Importer now records byte-identical source copies as rejected instead of creating a second training row; validator independently verifies the duplicate-content gate.
- Updated synthetic WAV fixtures to be distinct and added a regression for identical audio bytes on separate paths across splits.
- PR #52 merged as `65e51e2855266a2917224309737ca64b44a378de`. Post-merge CI run #51973097624 passed Python 3.10 and 3.12.
- This does not detect near-duplicates or prove speaker identity. No gated dataset import, VITS training, checkpoint or generated audio occurred.


## 2026-12-26 — Current status reconciliation and CI #147

- Reconciled the master plan, roadmap, ASSET-007 permission/runtime status and training guide with the merged local Coqui adapter and current Hindi inference contracts.
- Explicitly distinguished adapter software from an active trained model/runtime.
- Recorded main CI run #147: package metadata install, compile and 184 dependency-free tests passed on Python 3.10 and Python 3.12.
- Confirmed no gated Rasa import, VITS training, ASSET-007 checkpoint, real generated speech or Android test has occurred.
## 2026-12-26 — Consolidated CHITRA TTS conversation archive

- Added `docs/CHAT_HISTORY/` with a dated archive of the available CHITRA TTS conversation summaries, IST date/time provenance, Windows terminal setup and test evidence, owner requirements, current decision references, research pointers, source-code map and next-step plan.
- Linked the archive from README, documentation index, master plan, requirements, decision index, model registry, project tree and roadmap.
- The archive is explicitly scoped to records available for this repository task; unavailable times are not guessed and it is not represented as a full account-wide export.
- Documentation-only change. No code, model weights, checkpoints, private recordings/transcripts, credentials, runtime, or MARK 38 VAANI material was added.


## 2026-12-26 — Frontend merge regression restoration and status reconciliation

- Restored the four Hindi frontend/VoiceKit files that caused a syntax failure after PR #55.
- Main run #153 passed editable package installation, compile and 191 tests on Python 3.10 and 191 tests on Python 3.12.
- Reconciled README, current status, roadmap, backend/training guides and canonical requirements register.
- Collapsed the active requirements state into one unique register CHI-001 through CHI-081; historical duplicates remain in older append-only entries only.
- Updated the project tree, documentation index, dependency registry and append-only logs to state the current source/CI boundaries.
- No private audio, transcript, HF token, permission evidence, model weights, checkpoint or generated speech was committed.
- EthioDeploy remains health/status only and does not host TTS.


## 2026-12-26 — Main verification and documentation closure

- Restored malformed frontend package files after the PR #55 merge compile failure.
- Main run #153 passed editable package install, compile and 191 tests on Python 3.10 and 191 on Python 3.12.
- Consolidated current requirements into unique CHI-001–CHI-081.
- Reconciled status, README, roadmap, architecture, master plan, local backend, training environment, decision index, dependency registry, documentation index and tracked tree.
- Documented EthioDeploy as status-only and local Coqui VITS as adapter software that still requires a genuine ASSET-007 checkpoint.
- No private audio, transcript, token, consent evidence, weights, checkpoint or generated audio was committed.


## 2026-12-26 — CHI-079 Coqui Hindi tokenizer preflight
- Added a fail-closed wrapper for the pinned Coqui TTS 0.22.0 tokenizer. It checks OOV tracking, exact approved Hindi vocabulary, unique symbols, explicit blank token configuration, token-ID bounds and expected grapheme/blank sequence length.
- Captures Coqui stdout/stderr so its OOV diagnostics cannot print private transcript text; failures identify split/line and Unicode code points only.
- Added `--validate-tokenizer-only` to check local train/validation/test metadata and fixed Hindi prompts before VITS construction, without starting training.
- Corrected VITS character configuration: punctuation is included only once, `blank="<BLNK>"` is explicit with `add_blank=True`, and `model_args.num_chars` follows the verified vocabulary size.
- PR #62 merged as `e0e7e0ab38e959d589652772757da2266e5b88ce`; CI #157 and post-merge main CI #158 passed 210 tests on Python 3.10 and Python 3.12.
- CI used a Coqui-compatible fake tokenizer. No real Coqui/corpus preflight, Rasa import, model training, checkpoint or speech generation was performed.



## 2026-12-26 — Hindi INR and identifier pronunciation (PR #63)
- Added direct-digit reading for standalone numeric identifiers with leading zeroes (for example, `007` -> `शून्य शून्य सात`), while ordinary quantities and years retain grouped Hindi number wording.
- Added INR decimals of up to two fractional digits as rupees/paise; fractions with greater precision retain every decimal digit and are not rounded/discarded.
- Preserved negative INR values and normalized zero-padded clock times and valid ISO dates to natural spoken Hindi.
- Added focused regression cases and updated the Hindi frontend guide.
- PR #63 merged as `3faa75155e56763763ddb2fc9373e45d8de9fcdf`; PR run #159 and post-merge main run #160 passed 214 tests each on Python 3.10 and 3.12.
- This is text normalization only. Native-speaker review and real acoustic TTS evaluation remain pending; no model weights, private data or generated speech were added.

## 2026-12-26 — PR #63 Hindi INR and identifier normalization

- Merged PR #63 `Improve Hindi INR and identifier pronunciation` at `3faa75155e56763763ddb2fc9373e45d8de9fcdf`.
- Preserved leading zeroes for standalone numeric identifiers; expanded INR amounts with up to two fractional digits into rupees/paise; retained greater-than-two-digit precision; kept zero-padded date/time values natural.
- Added regression tests and updated Hindi frontend documentation.
- Main CI run #160 passed editable package install, compile and 214 tests on each of Python 3.10 and 3.12.
- Text normalization only: no neural training, checkpoint, genuine generated audio or acoustic-quality claim.
## 2026-12-26 — PR #67 documentation reconciliation

- Added the completed CHI-079 Coqui tokenizer preflight to the canonical requirements table.
- Refreshed the project status snapshot, linked the tokenizer implementation/tests from the documentation index, and regenerated the tracked project tree from main (130 tracked files).
- PR #67 merged as `2c767427d9b9cefbc2c60178574f8ebb0f7ae71f`.
- This was documentation-only; no implementation, dataset, voice asset, model artifact or runtime was changed.

## 2026-12-26 — CHI-080 negative INR precision correction

- Review identified duplicate negative-marker output for negative INR values with more than two fractional digits.
- The source fix and regression tests merged through PR #72 at `66f3126f98bfef346f8310c0d40fbbf12894285f`.
- GitHub Actions run #161 (`51979544922`) passed editable package install, compile and 216/216 dependency-free tests on Python 3.10 and 216/216 on Python 3.12.
- Tests cover `₹-1.234` and `₹-0.005`, preserve every fractional digit and require one negative marker.
- PR #68 records the project-history/registry updates only; source implementation is already in main.
- No model, checkpoint, private voice asset, generated speech or runtime dependency was added.

## 2026-12-26 — CHI-080 negative INR precision fix (PR #72)
- Corrected the high-precision INR path so negative amounts apply the negative marker exactly once; the generic decimal formatter receives the unsigned numeric portion and the currency layer applies the sign.
- Added regression coverage for `₹-1.234` and `₹-0.005`, preserving all fractional digits without rounding.
- PR #72 merged to main as `66f3126f98bfef346f8310c0d40fbbf12894285f`.
- PR CI #161 and post-merge main CI #163 passed 216 dependency-free tests on Python 3.10 and 3.12, with editable package install and compile passing.
- No acoustic model, runtime dependency, private voice data, checkpoint or generated speech was changed or added.

## 2026-12-26 — PR #72 / CHI-081 negative high-precision INR sign fix

- Merged source correction: PR #72, source head `ca053d68c04f5350e50682a48bc580c22329679c`, main merge commit `66f3126f98bfef346f8310c0d40fbbf12894285f`.
- Fixed extended-precision negative INR expansion so the negative marker is emitted exactly once while every fractional digit remains spoken.
- Added regression coverage for `₹-1.234` and `₹-0.005`.
- Main CI run #163 passed 216 tests on Python 3.10 and 216 tests on Python 3.12.
- No model, checkpoint, private voice asset, generated audio or runtime dependency changed.
## 2026-12-26 — CHI-081 negative INR precision correction

- Review found duplicate negative-marker output for INR values with more than two fractional digits.
- The source fix and two regression tests merged via PR #72 at `66f3126f98bfef346f8310c0d40fbbf12894285f`.
- GitHub Actions run #161 passed editable package install, compile and 216/216 dependency-free tests on Python 3.10 and 216/216 on Python 3.12.
- Regression coverage includes `₹-1.234` and `₹-0.005`, preserves every fractional digit and verifies the negative marker occurs once.
- Documentation, requirement and audit follow-up is PR #75 (CHI-081). PR #68 was closed after the source fix independently landed in PR #72; CHI-080 remains the existing PR #63 numeric-normalization requirement.
- No model, checkpoint, private voice asset, generated speech or runtime dependency was added.


## 2026-12-26 — CHI-081 negative INR audit trail merged
- Source correction merged via PR #72 as `66f3126f98bfef346f8310c0d40fbbf12894285f`; the currency formatter now emits a single negative marker for extended-precision negative INR while preserving all fractional digits.
- Regression cases cover `₹-1.234` and `₹-0.005`.
- Documentation/audit PR #75 merged as `172fe13ea4c3af66037801ce1a0066ba18de3691`.
- Source CI #161 and post-merge CI #163 passed 216 dependency-free tests on Python 3.10 and 3.12; editable install and compile passed.
- This is text normalization only; no neural model, weights, private voice data or generated speech were added.

## 2026-12-26 — PR #72 / CHI-081 post-merge verification

- Source correction merged at `66f3126f98bfef346f8310c0d40fbbf12894285f`; current documentation main after PR #75 is `172fe13ea4c3af66037801ce1a0066ba18de3691`.
- Main CI run #163 passed 216 tests on Python 3.10 and 216 tests on Python 3.12.
- The fix ensures one negative marker for negative INR values with more than two fractional digits while retaining all decimal digits.
- No model, checkpoint, private voice asset, generated audio or runtime dependency changed.


## 2026-12-26 — ASSET-007 R5 private archive preflight

Added a local-only preflight that distinguishes archive CRC/SHA checks from manifest inventory completeness, segment WAV format, word-time integrity, Hindi-only transcript and permission/session-split readiness. The actual private R5 ZIP has valid CRC and 23/23 checksum entries but an inconsistent inventory: 28 declared paths, 22 archive data files, 15 missing paths, 9 unlisted files and one README size/SHA mismatch. The dataset remains blocked: only one source recording/34.29 seconds, estimated word times, transcript disagreements, Latin tokens and user-attested-only permission. PR #77 CI run #166 passed 224 tests on Python 3.10 and 3.12 using synthetic fixtures. No private media/transcripts were added and no training/speech generation was attempted.


## 2026-12-26 — R5 preflight merged and main CI passed

Merged PR #77 with the local ASSET-007 R5 archive integrity/readiness validator and synthetic ZIP fixtures. Post-merge Actions run #170 passed editable installation, compile and 224 tests on Python 3.10 and Python 3.12. The real private archive still fails the package-inventory and training-readiness gates; no training or speech generation was performed.

## 2026-12-26 — CHI-084 R5 test fixtures, Coqui output privacy and documentation consolidation

- PR #87 added stdout/stderr suppression around the pinned Coqui Synthesizer call in the Rasa baseline evaluator.
- Post-merge main CI run #178 failed because two R5 synthetic archive tests wrote literal backslash-n characters instead of newline-delimited checksum entries; the Coqui output-redaction test was also located after `unittest.main()` and therefore not discovered.
- PR #89 fixed both fixture checksum writers to emit actual newline characters and moved the redaction regression into the test class before the main guard.
- PR #89 merged at `d49f3f497c3f6efa5a9c7cd08c61205b4e39159d`. Post-merge main CI run #181 passed 255/255 tests on Python 3.10 and 255/255 on Python 3.12; package installation and compile passed.
- A documentation-only cleanup branch consolidates README/current status/roadmap, one canonical row per CHI-001–CHI-084, the ownership register and the tracked-file tree. Dated history stays append-only.
- No Rasa data import, model training, checkpoint creation, real Coqui inference or genuine speech WAV was performed.


## 2026-12-27 — direct main audit and CI trigger coverage

- Audited the current CHITRA main tree, latest recorded Actions run, Rasa importer, VITS trainer, resume guards, runbook and model registry.
- Recorded the distinction between passing software tests and unperformed acoustic model training.
- Expanded Python CI path filters so README, governance and documentation changes on main also run the Python 3.10/3.12 contract matrix.
- No model, dataset, private voice asset, credential, checkpoint or generated audio was added. No MARK 38 VAANI files were accessed or changed.

## 2026-12-27 — CHI-085 CPU-only training safety

- Added a reusable training-device policy guard.
- The VITS trainer now rejects CPU-only training unless the owner explicitly opts in with `--allow-cpu` and selects exactly one epoch with batch size one.
- Added regression tests for CUDA full-training allowance, CPU opt-in, rejection of default/oversized CPU runs and acceptance of the single smoke configuration.
- Updated the training runbook, README, current status/roadmap and canonical requirements.
- This is a safety and orchestration change only. It does not import Rasa, train a model, create a checkpoint or generate audio. PR CI is pending.

## 2026-12-27 — CHI-085 contributor coordination charter

- Added `docs/TEAM_COORDINATION.md` as the shared three-workstream charter for the owner, repository contributor and on-demand ChatGPT assistant workstream.
- Created shared GitHub communication issue #94 for task claims, current status, blockers, handoffs and evidence.
- Extended the development task ownership register with CHI-085 and explicit no-overlap/path-allowlist rules.
- The repository's recent 100 commit records show two GitHub accounts; the third human contributor handle remains unconfirmed and is not guessed.
- During the audit, the documentation path-filter change was found already merged to main by `kgsvideo2025-star` in commit `6e4501d1ff8297e118eef31769a649f491de2515`; no duplicate workflow edit was made.
- No model, training, inference, dataset, private voice asset or other MARK repository was changed.

## 2026-12-27 — CHI-085 strict no-pull / branch-push policy

- Added the owner's requested team rule: no `git pull` or `git pull --rebase` for CHITRA.
- Contributors must push only their own isolated branches; direct push to `main`, force-push and destructive history rewrites remain prohibited.
- Latest-main/PR/path checks are read-only GitHub coordination checks, not pulls. If main moves, contributors pause and coordinate instead of overwriting.
- Shared issue #94 is the acknowledgement and handoff thread.
- This policy is compatible with branch-only pushes and reviewed PR merges; it does not authorize bypassing review or owner approval.

## 2026-12-27 — connected developer tool guidance

- Documented the assistant workstream's correct use boundaries for GitHub, Context7, Replit and Coder.
- Clarified that GitHub remains CHITRA's canonical source of truth; Replit is used only for a specifically resolved and owner-approved Replit App, Context7 for current technical documentation, and Coder's app-builder handoff is not a GitHub commit.
- Recorded the no-pull / own-branch push policy in the shared issue #94 for contributor acknowledgement.
- Tool availability is session/account-specific; no claim is made that all contributors have identical connections.

## 2026-12-27 — Mandatory no-pull contributor workflow

- Added the owner-mandated Git workflow to `AGENTS.md` and `PROJECT_RULES.md`: no contributor/agent may run `git pull`, including IDE/GUI or automated pull/merge actions; contributors must use ordinary non-force `git push` after validation.
- Defined the rejected-push procedure: stop, coordinate in the shared issue, preserve remote commits and resume only with a safe fast-forward push.
- Opened [Issue #97](https://github.com/thevloger2024/CHITRA-TTS-MODEL/issues/97) for all active contributors to announce owned files/tasks and acknowledge the rule.
- Added connected developer-integration guidance while preserving repository privacy and MARK 38/39 separation.
- Documentation/governance only; no source code, model, private data, weights or generated speech changed. No model-training or inference claim is made.

## 2026-12-27 — CHI-087 bounded CPU-only VITS smoke samples

- Added `limit_cpu_smoke_samples` to cap the CPU smoke path to at most 8 training and 2 validation samples.
- Wired the selected lists immediately after Coqui dataset loading and before `Trainer` construction; CUDA runs retain all loaded samples.
- Kept CHI-085's explicit `--allow-cpu --epochs 1 --batch-size 1` guard; CHI-087 closes the gap that a single epoch could still traverse the full dataset.
- Added regression tests for deterministic CPU selection, the 8/2 caps, empty inputs and unchanged CUDA sample lists.
- Updated the training runbook, README, status, roadmap, master plan, requirements, ownership board and audit records.
- No dataset import, real training, checkpoint, inference, audio generation or private material was used. The initial pending status was superseded by the passing PR #100 run #207, recorded in the CI verification addendum.

## 2026-12-27 — CHI-087 CI verification addendum

- PR #100 GitHub Actions run #207 passed on Python 3.10 and Python 3.12: editable install, compileall and 265/265 dependency-free tests on each interpreter.
- The passing tests include the new CPU smoke sample cap and CUDA pass-through regressions.
- The PR remains open/draft for review; no merge, training, checkpoint or real speech output is claimed.

## 2026-12-27 — CHI-088 strict private-dataset manifest validation handoff

- C2's isolated [PR #99](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/99) adds strict JSON-integer validation for segment IDs and transcript annotation IDs, finite-number validation for segment times/durations, and non-empty string validation for file paths.
- Synthetic regression tests cover boolean, fractional/string IDs, boolean/non-numeric/non-finite timing fields and invalid annotation IDs.
- GitHub Actions run [#195](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52004112150) passed editable install, compile and 264/264 dependency-free tests on Python 3.10 and 3.12.
- C3 recorded the documentation handoff without editing C2's two code/test files. PR #99 remains open for owner review/approval; no private dataset, voice media or credentials were accessed or committed.
## 2026-12-27 — CHI-087 / CHI-088 merged-state reconciliation

- CHI-087 / PR #100 merged by the owner on 2026-12-26 at 20:35:48 UTC as `fbb9920497e89afd1abb588995c3f62e9d6b3f1f`.
- CPU smoke uses a deterministic cap of 8 training and 2 validation samples; CUDA retains all loaded samples. Codex review of source commit `39891aa` found no major issues or unresolved findings.
- PR #100 head CI #208 passed 265/265 tests on Python 3.10 and 3.12; merge CI #216 passed both matrix jobs.
- CHI-088 / PR #99 merged by the owner on 2026-12-26 at 20:36:02 UTC as `a465d0de77f73218dbc3d2c37a1f00397463724c`; its CI #195 passed 264/264 on both Python versions and merge CI #217 passed.

## 2026-12-27 — CHI-090 test-first merge and follow-up

- PR #102 merged the regression tests first at main commit `760e4882d0cdf3deb2b7c3851af14b2a5b41deda`. Main CI #218–#220 failed on eight new invalid-value subcases because the production validator was not yet included.
- C2 opened follow-up PR #103 with the production `rasa_dataset.py` validator; Actions run #221 passed 269/269 tests on Python 3.10 and 3.12. PR #103 remains open for owner review/merge.
- No CHI-090 code/test paths were edited by C3.

## 2026-12-27 — CHI-092 coordination reconciliation

- Reconciled current main head, completed PRs #100 and #99, and C2's active PR #103 in the coordination board, ownership registry, master plan and append-only logs.
- CHI-092 is documentation-only and reserves six coordination/plan/log paths. It does not change TTS source, model, dataset, weights or runtime.


## 2026-12-27 — CHI-091 Rasa importer rejection privacy task registered

- C2 opened [PR #104](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/104) to ensure private transcript fragments from normalization exceptions are not used as rejection-summary keys or printed.
- Exact claimed paths: `import_rasa_hindi_female.py`, new dependency-free `rasa_import_safety.py`, and `test_rasa_import_safety.py`.
- Initial PR is test-first; its checks are not yet fully GREEN. Do not claim the privacy fix complete until integration and both Python CI jobs pass.
- CHI-092 is the separate C3 documentation reconciliation; it does not modify C2's paths.
## 2026-12-27 — CHI-091 Rasa importer rejection redaction implementation

- C2's PR #104 replaces `rejected[str(exc)]` with `record_rejection`, which increments only fixed categories (`audio_io_error`, `invalid_sample_type`, `invalid_sample`, `sample_processing_error`). Exception text, transcript fragments and local paths are not serialized as rejection keys.
- PR #104 run #224: editable install and compile passed on Python 3.10 and 3.12; both new privacy sentinel tests passed on both versions.
- The full suite result is FAIL only because eight CHI-090 summary-count regression cases still fail on main. The matching production fix is green on C2 PR #103 (run #221, 269/269 on both versions) but has not yet merged.
- C2 will replay the privacy change on a fresh main branch and rerun the full suite after PR #103 integration. Do not call PR #104 fully CI-green before that run.
## 2026-12-27 — CHI-092 draft documentation PR opened

- Opened [draft PR #105](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/105) from `docs/chi092-postmerge-coordination-reconcile-20261227`.
- Exact scope is six coordination/registry/master-plan/audit-log files; no Python source or test paths changed.
- PR #105 is intentionally draft because main still has the eight CHI-090 test-first failures until C2's green PR #103 is merged. No test workflow was scheduled for this docs-only PR head; no test-pass claim is made.
- The PR body records the merge state of PR #100/#99 and the separate C2 CHI-090/#103 and CHI-091/#104 workstreams.
## 2026-12-27 — CHI-092 authoritative current-state addendum

- Added the same dated execution snapshot to README, project status, roadmap and requirements, so the old run #181 reference is clearly labelled as the last successful pre-CHI-090 baseline, not latest main.
- Current main is `760e4882d0cdf3deb2b7c3851af14b2a5b41deda`; main run #220 fails eight CHI-090 strict-count regression cases.
- C2 PR #103 own run #221 passed 269/269 on Python 3.10 and 3.12 but remains unmerged. C2 PR #104 run #224 passed install, compile and its two privacy tests on both versions; its full suite inherits the eight main CHI-090 failures.
- CHI-087 / PR #100 and CHI-088 / PR #99 are merged. The acoustic model/vocoder remains NOT IMPLEMENTED; no corpus import, training/checkpoint, loaded runtime or genuine WAV exists.
- PR #105 now carries ten docs-only files; prior snapshots and append-only history were preserved.



## 2026-12-27 — CHI-094 architecture-neutral resource estimator

- Added standard-library functions for caller-input-driven training-state memory and uncompressed PCM payload storage estimates.
- Added a CLI with optional JSON output using exclusive-create semantics; no dataset or host inspection, runtime installation, model selection or training.
- Added synthetic unit tests and a compute/data feasibility note. No private data, model artifacts or checkpoints were accessed.


## 2026-12-27 — CHI-094 CI verification

- PR #107 latest tested source head ab52bd72e3ebede768e56fa40a0ae4840624f22b passed Actions run #232: 292/292 dependency-free tests on Python 3.10 and 3.12.
- The implementation retains unknown status for unsupplied memory components and uses exact decimal/integer PCM sample-frame arithmetic.


## 2026-12-27 — CHI-094 compatibility reconciliation and CI verification

- Preserved the owner-authored planning features while retaining explicit input validation: 16-byte-per-parameter FP32/gradient/Adam default assumption, optional workspace and safety factor, caller-supplied available-memory comparison, PCM storage margin, and exclusive-create JSON report output.
- Peak/capacity remains `UNKNOWN` until activation memory is provided. A reported memory comparison is not a training-success guarantee. The CLI does not inspect hardware or private data and does not start training.
- Compatibility test corrections were made after the intermediate failures in runs #235, #236 and #237; these failed runs are retained as failures and are not counted as verification.
- Current PR #107 head `40a2bc1831d08971beb256137a838dab219146f3` passed [run #240](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52052023915): editable install, compile and 298/298 dependency-free tests on Python 3.10 and Python 3.12.
- The PR remains open for owner review/merge. No neural architecture, runtime dependency, private data, checkpoint, training or synthesis was added.


## 2026-12-27 — CHI-094 documentation-only verification handoff

- Latest PR #107 head is `52fc1e7561b2415a8df12656d174f46fb1f1230c`; the latest source/test-bearing commit is `40a2bc1831d08971beb256137a838dab219146f3`.
- Actions [run #240](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52052023915) passed editable installation, compile and 298/298 tests on both Python 3.10 and Python 3.12 at the source/test-bearing commit.
- The documentation-only follow-up adds the final project tree, master-plan, changelog, audit, testing-history and sync-history records. No Python source or test file changed after the verified source commit.
- PR #107 remains open for owner review/merge; no direct-main write, merge, pull, force-push, reset or history rewrite was performed.


## 2026-12-27 — CHI-095 / CHI-096 / CHI-097 merge-state reconciliation

- Reconciled the repository state after PRs #107–#110 were merged.
- CHI-095 adds the custom text encoder / conditional Gaussian prior; CHI-096 adds the posterior encoder, monotonic alignment and CHITRA waveform generator; CHI-097 adds deterministic duration prediction and alignment-derived duration counts.
- Main Python contract run #253 passed on Python 3.10 and 3.12. PR #110 component CI also passed its duration, posterior/alignment/vocoder and text-encoder Python matrices.
- Recorded the PR #110 branch ownership discrepancy in issue #92 and the workstream board. No code history was rewritten.

## 2026-12-27 — CHI-099 stochastic duration distribution prototype

- Added an original CHITRA conditional diagonal-Gaussian model over log1p token frame durations, bounded log-scale, masked Gaussian NLL and seeded integer sampling.
- Added a dedicated optional CPU-only PyTorch workflow and synthetic unit tests. Base package dependencies remain unchanged.
- Added task-specific architecture and coordination/log records. No C2-claimed model paths, shared registries, README, private data or other MARK projects were modified.
- Dedicated Actions run #1 (`52058444950`) passed 15/15 synthetic tests on Python 3.11 and 3.12. Parent neural run #12 (`52058444808`) passed 19/19 on both versions; base run #255 (`52058444799`) passed 302 tests on Python 3.10 and 3.12, with four optional tests skipped.
- This component is not a complete flow-based VITS stochastic duration predictor and does not establish training or speech generation.


## 2026-12-27 — CHI-098 waveform discriminator merged

- PR #111 added CHITRA-authored multi-scale waveform discriminators and masked adversarial / feature-matching objectives on five task-owned paths.
- Dedicated PR Actions run #1 [52058362620](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058362620): Python 3.11 and 3.12 each passed 10/10 synthetic tests.
- PR #111 was merged by repository owner `amanpandit67` at 04:49:52Z as `713e294a20db5d5aa58ffc09272fc7d96be0d2ec`. The merge also advanced main after CHI-099.
- No real waveform training, checkpoint or speech generation was part of this milestone.

## 2026-12-27 — CHI-099 stochastic duration distribution merged

- Correctly numbered PR #113 added a conditional diagonal-Gaussian model over log1p token frame durations, bounded log-scale, masked Gaussian NLL and seeded positive bounded integer-duration sampling.
- Corrected branch run #3 [52058897552](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058897552): 15/15 on Python 3.11 and 3.12. Merge run #4 [52058961897](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058961897): 15/15 on both.
- Parent neural merge run #15 [52058962009](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058962009): 19/19 on both Python 3.11 and 3.12.
- PR #113 was merged by repository owner `amanpandit67` at 04:49:40Z as `75b34eaea45c290ccd2da405bb2186b0a35caaf9`.
- Superseded PR #112 was closed unmerged because CHI-098 already belonged to the earlier waveform-discriminator task; its branch is retained as audit history.
- The component is a bounded stochastic distribution baseline, not a full flow-based VITS stochastic-duration predictor. No training, checkpoint or generated audio occurred.

## 2026-12-27 — Current main verification after CHI-098/099

- Main head: `713e294a20db5d5aa58ffc09272fc7d96be0d2ec`.
- Base run #259 [52058980265](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058980265): Python 3.10 and 3.12 each passed 303 tests; five optional modules skipped in the dependency-free profile.
- Neural run #16 [52058980317](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058980317): Python 3.11 and 3.12 each passed 19/19 tests.
- These are synthetic software tests, not model training or speech-quality evidence.


## 2026-12-27 — CHI-103 free GPU provider recommendation

- Added `docs/RESEARCH/CHI-103-GPU-PROVIDER-DECISION.md` with an evidence-based Kaggle-first / free-Colab-fallback recommendation for the CHI-101 bounded Rasa baseline smoke.
- Recorded official platform session/storage/quota caveats, the full-data-versus-16/4-training-cap distinction, Python 3.10/3.11 + Coqui/Torch compatibility gate, owner-only dataset/provider privacy approval, CUDA visibility and no-paid-compute rule.
- This is documentation only. No private corpus, token, hosted session, GPU job, spend, checkpoint or speech output was accessed or created. No existing custom neural model work was removed or replaced.


## 2026-12-27 — CHI-102 Coqui runtime compatibility verified

- PR #117 / CHI-102 merged by the repository owner at 2026-12-27T04:59:02Z as `aba0fc2776f743c18fc426bde6275c77c4a3af49`.
- Dedicated runtime install run #1 [52059724622](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52059724622) passed on Python 3.10 and 3.11: pinned `TTS==0.22.0` installed, CPU-only PyTorch/TorchAudio versions matched, `pip check` reported no broken requirements, `Synthesizer` imported and the CHITRA adapter constructor parameters were present; all eight focused tests passed in each environment.
- Base contract run #264 [52059724619](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52059724619) passed 320 tests on Python 3.10 and Python 3.12, with six optional skips per environment.
- This is package/API compatibility evidence only. No CUDA GPU, Kaggle/Colab session, model checkpoint, actual training or synthesized audio was tested.

## 2026-12-27 — CHI-108 post-merge CI workflow matrix correction

- CHI-107 PR #122 was merged by the repository owner at 2026-12-27T05:19:19Z as merge commit `410cc27cf700ee58a9670e1062263f5a4f6821b4`.
- Dedicated workflow run #1 [52061842397](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52061842397) did not reach package installation, compilation or unit tests. Both Python jobs failed at `actions/setup-python` because the workflow's matrix expression included a literal leading backslash.
- Corrected the workflow expression to the native `${{ matrix.python-version }}` form. This is a CI wiring fix only; it does not change CHI-107 library or test source.
- The earlier base Python workflow run #271 [52061842409](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52061842409) completed successfully on Python 3.10 and 3.12, including install, compile and full dependency-free tests.
- The corrected dedicated workflow rerun is pending; do not claim it passed until both matrix jobs run and succeed.

## 2026-12-27 — CHI-106 through CHI-111 neural/frontend milestones

- Merged PR #120 / CHI-106 configurable CHITRA log-mel frontend; dedicated CPU PyTorch tests passed 18/18 on Python 3.11 and 3.12.
- Merged PR #122 / CHI-107 caller-configurable Hindi character vocabulary; corrected dedicated workflow passed 14/14 on Python 3.10 and 3.12.
- Merged PR #123 / CHI-108 correction of the CHI-107 setup-python matrix expression; both dedicated matrix jobs passed 14/14.
- Merged PR #124 / CHI-109 streaming Welford acoustic feature statistics and masked normalization; dedicated tests passed 20/20 on Python 3.11 and 3.12.
- Merged PR #125 / CHI-110 raw Hindi normalization-to-token-ID bridge; corrected dedicated tests passed 15/15 on Python 3.10 and 3.12.
- Merged PR #126 / CHI-111 combined the CHI-106 frontend with optional CHI-109 caller-supplied stats; dedicated and post-merge tests passed 11/11 on Python 3.11 and 3.12.
- Current main neural run #24 passed 19/19 on Python 3.11 and 3.12. Current base run #286 remains failed before tests at compileall because of the independent CHI-105 Kaggle-preflight test syntax error.
- These are synthetic software contracts only. No private dataset, transcript, audio, normalization-statistics fitting from data, training, checkpoint, generated speech, GPU/cloud session or production inference was used.

## 2026-12-27 — CHI-114 / DEC-023 अनिवार्य हिंदी आधिकारिक संवाद नियम

- स्वामी के सीधे निर्देशानुसार `AGENTS.md`, `PROJECT_RULES.md` (नियम 31), `docs/DECISIONS/DEC-023-MANDATORY-HINDI-COMMUNICATION.md`, `docs/DECISIONS/DECISION_LOG.md`, और `docs/DECISIONS/DECISION_INDEX.md` में हिंदी (देवनागरी) को सभी योगदानकर्ताओं और एजेंट्स की आधिकारिक संवाद भाषा के रूप में दर्ज किया गया।
- कोड पहचानकर्ता, फ़ाइल पथ, ब्रांच नाम, Git कमांड, CLI फ़्लैग्स, JSON कुंजियाँ, आईडी (`CHI-*`, `DEC-*`, `ASSET-007`), commit SHA और मूल त्रुटि संदेश तकनीकी सटीकता के लिए अपरिवर्तित रखे गए हैं।
- कोई Python स्रोत/टेस्ट/वर्कफ़्लो फ़ाइल, PR #128 / CHI-113 पथ, CHI-105 पथ या `docs/COORDINATION/**` नहीं बदला गया।

## 2026-12-27 — CHI-117 clarify DEC-023 (English repo artifacts, Hindi conversation only)

- Clarified `AGENTS.md`, `PROJECT_RULES.md` (rule 31), `docs/DECISIONS/DEC-023-MANDATORY-HINDI-COMMUNICATION.md`, `docs/DECISIONS/DECISION_LOG.md`, and `docs/DECISIONS/DECISION_INDEX.md` in English: direct conversation with the repository owner is always in Hindi (Devanagari), while all repository instructions, rules, docs, code, comments, logs, commits, PRs, reviews, and technical updates stay in English.
- Converted the `CHI-115` note in `docs/LOGS/CHI-105-KAGGLE-SYNTHETIC-CUDA-PREFLIGHT.md` and the `CHI-116` status headers in `README.md`, `docs/REGISTRIES/MODEL_REGISTRY.md`, `docs/REQUIREMENTS.md`, `docs/ARCHITECTURE.md`, and `docs/PROJECT_STATUS_2026-12-26.md` to English and updated them for merged PRs #128–#131.
- No source code, tests, workflows, `docs/COORDINATION/**`, or C2 reserved paths changed.

## 2026-12-27 — CHI-123 owner-provided Colab training audit

- Recorded successful lazy loading and train-only acoustic statistics for 10,694 training entries; 559 validation entries remain a separate validation manifest.
- Recorded the single private step-500 checkpoint, SHA-256/size verification, safe load and complete module plus optimizer payload. The metrics file reaches step 675, but no later checkpoint exists.
- Recorded the point-in-time absence of a training process and idle Tesla T4 GPU.
- Clarified that current resume code does not save batch cursor, batch size or RNG state; it restarts the saved epoch batch iteration and cannot exactly continue from step 675.
- Recorded current main CI: Python contract run #305 and neural run #34 pass; full custom trainer run #8 fails on both Python 3.11/3.12 due to progress JSON lines preceding the final CLI JSON payload.
- The audit is documentation-only. Private dataset content, WAVs, manifests, metrics, acoustic statistics, checkpoint files, optimizer state and model weights remain outside Git. No production WAV or speech-quality claim is made.


## 2026-12-27 — CHI-124: Exact checkpoint resume & synthetic CLI JSON fix
- Updated `ChitraTrainer` (`prototype/python/chitra_tts/neural/trainer.py`) to persist and restore `batch_cursor`, `batch_size` (with mismatch rejection), `torch_rng_state`, optional `cuda_rng_state`, and `sample_rng_state`, while remaining backward-compatible with pre-CHI-124 checkpoints lacking those fields.
- Updated `prototype/python/tests/test_chitra_full_model_and_trainer.py` to add `test_exact_resume_matches_uninterrupted_run` and `test_resume_rejects_mismatched_batch_size`, and fixed `test_synthetic_smoke_cli_runs_end_to_end` to decode streamed `train_step` JSON lines followed by the final summary JSON object.
- Updated `README.md`, `docs/MASTER_PLAN.md`, `docs/ROADMAP.md`, `docs/COORDINATION/WORKSTREAM_BOARD.md`, `docs/REGISTRIES/DEVELOPMENT_TASK_OWNERSHIP.md`, and `docs/LOGS/*`.


## 2026-12-27 — CHI-128: DEC-022 ASSET-007 model-pack CLI & Rasa baseline 12-case evaluator
- Added `prototype/python/scripts/create_custom_vits_model_pack.py` to package a verified `DEC-022` `ASSET-007` checkpoint, `vocabulary.json`, and explicit `voice-permission.json` into a SHA-256 `model-manifest.json` pack without overwriting existing directories.
- Added `prototype/python/scripts/evaluate_chitra_custom_baseline.py` to run the 12-case `hindi_baseline_corpus.json` offline against a local `DEC-022` Rasa baseline checkpoint with `"Rasa baseline (not ASSET-007)"` labelling and `analyze_wav` diagnostics.
- Added `prototype/python/tests/test_custom_pack_and_baseline_eval.py`.
## 2026-12-27 — CHI-126: Full-model test helper fix, synthesize CLI test, and pending gates
- Repaired `prototype/python/tests/test_chitra_full_model_and_trainer.py` by adding `_tiny_config()`, `_make_samples()`, and missing local imports in `test_exact_resume_matches_uninterrupted_run` and `test_resume_rejects_mismatched_batch_size` (fixing the `main` CI failure on `CHITRA full custom model and trainer tests`).
- Added `test_synthesize_chitra_custom_cli_runs_end_to_end` to verify offline Devanagari Hindi WAV synthesis from a synthetic checkpoint, exclusive-create WAV protection, and transcript privacy in stdout/stderr.
- Added `docs/PENDING_GATES.md` and `docs/superpowers/plans/2026-12-27-complete-chitra-custom-tts-and-pending-gates.md` documenting all owner/hardware/data-gated milestones.
- Updated `README.md`, `docs/MASTER_PLAN.md`, `docs/ROADMAP.md`, `docs/COORDINATION/WORKSTREAM_BOARD.md`, and `docs/LOGS/*`.
## 2026-12-27 — CHI-125: Mandatory execution logging and cross-account handoff (`DEC-024`)
- Added `docs/DECISIONS/DEC-024-MANDATORY-EXECUTION-LOGGING-AND-HANDOFF.md` and updated `AGENTS.md`, `PROJECT_RULES.md`, `docs/DECISIONS/DECISION_LOG.md`, and `docs/DECISIONS/DECISION_INDEX.md` to require logging all meaningful changes, sanitized commands, observed outputs/metrics, checkpoint states, and next actions to Git.
- Created `docs/LOGS/HANDOFF_LEDGER.md` recording current `main` (`86753d0`), Colab T4 (`step-0000500` / `600`) and Kaggle GPU run commands/outputs, plus the Cross-Account GPU Training Continuity Playbook (Shared Google Drive / Private Kaggle Dataset with matching `--batch-size`).
## 2026-12-27 — CHI-126: Skip overlong token sequences in collator and trainer
- Updated `collate_hindi_batch` (`prototype/python/chitra_tts/neural/batch_collator.py`) with optional `max_token_length` filtering so utterances exceeding `TextEncoderConfig.max_sequence_length` (`512`) are safely skipped when `skip_unalignable=True` instead of crashing mid-epoch (`ValueError: token sequence exceeds max_sequence_length.`).
- Updated `ChitraTrainer.evaluate` and `ChitraTrainer.fit` (`prototype/python/chitra_tts/neural/trainer.py`) to pass `max_token_length=self.model.text_encoder.config.max_sequence_length` while preserving `batch_cursor` alignment for existing checkpoints (`step-0003000`).
- Added `test_collate_skips_overlong_token_sequences` in `prototype/python/tests/test_chitra_full_model_and_trainer.py`.

## 2026-12-27 — CHI-127: ChitraCustomVitsBackend VoiceKit adapter & 12-case evaluation
- Added `prototype/python/chitra_tts/backends/chitra_custom.py` (`ChitraCustomVitsBackend`), a fail-closed, local-only `VoiceBackend` adapter for `DEC-022` custom VITS packs (`ASSET-007`, SHA-256 manifest, permission declaration, and lazy PyTorch/neural import).
- Exported `ChitraCustomVitsBackend` from `prototype/python/chitra_tts/backends/__init__.py`.
- Added `prototype/python/tests/test_chitra_custom_backend.py` covering dependency-free pack/permission/manifest gates and end-to-end PyTorch `VoiceKit` synthesis + 12-case `run_hindi_evaluation` over `hindi_baseline_corpus.json`.

## 2026-12-27 — CHI-128: Sync handoff ledger and pending gates with main
- Updated `docs/LOGS/HANDOFF_LEDGER.md` and `docs/PENDING_GATES.md` to reflect `main` (`0ee843b`), merged PRs `#140`–`#143`, `step-0003000` Colab resume state, and `0` open blocking PRs.

## 2026-12-30 — CHI-129: Import local Hindi TTS research and enforce research-first contributor gate

- Added `docs/RESEARCH/LOCAL_HINDI_TTS_VOICE_CLONING_RESEARCH_2026-12-30.md`, a structured intake digest of owner-supplied research on zero-shot cloning, LoRA/fine-tuning, model families, dataset preparation, architecture, evaluation and licensing cautions.
- Added a mandatory per-task reading/acknowledgement gate for all contributors and agents in `AGENTS.md` and `PROJECT_RULES.md`; updated the documentation index, master-plan note, contributor roster and workstream board.
- The research digest is explicitly non-authoritative. No model candidate, architecture, dependency, dataset, training action, voice identity or license decision was approved or changed.
- Documentation-only scope; no source code, tests, workflows, private assets, model weights or other MARK repositories were changed.

## 2026-12-30 — CHI-131: Log Colab GPU training progress through step-0009750 (DEC-024)
- Updated `docs/LOGS/HANDOFF_LEDGER.md` with the completed 2.5+ hour Colab GPU training session (`step-0005500` -> `step-0009750.pt`, `metrics.jsonl` through `step 9800` in Epoch 3).
## 2026-12-30 — CHI-130: Fix CUDA generator device index mismatch in synthesis
- Updated `sample_integer_durations` (`prototype/python/chitra_tts/neural/stochastic_duration.py`) to compare `device.type` and optional `device.index` instead of strict `torch.device` equality (`cuda` vs `cuda:0`).
- Updated `prototype/python/scripts/synthesize_chitra_custom.py` to construct `torch.Generator(device=tokens.device)` so generator and tensor device indices match.


## 2026-12-31 — CHI-132: Hindi female transcript prompt handoff

- Added `docs/VOICE/HINDI_FEMALE_TRANSCRIPT_PROMPTS_HANDOFF.md` with the 110 generic prompt lines generated in the conversation, organized into 11 batches and IDs 001–110.
- Captured the owner's latest sentence-length instruction: keep future batches to 2–4 words per prompt and produce 10 prompts per batch unless the owner changes the rule.
- Added female-speaker grammar guidance and flagged four first-person masculine forms for feminine correction before recording.
- Clarified that the prompt texts are not recorded audio, verified audio/text pairs, a training-ready corpus or training progress.

## 2026-12-31 — CHI-133: Log Colab GPU training progress through step-0016250 (DEC-024)
- Updated `docs/LOGS/HANDOFF_LEDGER.md` with the completed `amanpandit` Colab GPU session (`step-0016250.pt`, `metrics.jsonl` at `step 16350` in Epoch 5) and private `asset007_dataset` prep count (`152` clips, `4.81` min, outside Git).
