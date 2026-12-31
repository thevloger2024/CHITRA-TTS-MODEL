# CHITRA Repository Tree — Current Main

Snapshot: 2026-12-27 — CHI-123 documentation reconciliation  
Main commit at tree capture: `d49f3f497c3f6efa5a9c7cd08c61205b4e39159d`  
Tracked file blobs at the audited main baseline: 241; this PR adds one new audit log (242 expected after merge). Private audio, transcripts, tokens, permission evidence, embeddings, model weights and generated speech are excluded by design.

## Tracked paths

```text
.gitattributes
.github/pull_request_template.md
.github/workflows/python-tests.yml
.gitignore
AGENTS.md
LICENSES_AND_ATTRIBUTIONS.md
MARK_PROJECT_REGISTRY.md
PROJECT_RULES.md
PROVENANCE.md
README.md
SECURITY.md
deployment/__init__.py
deployment/ethiodeploy/README.md
deployment/ethiodeploy/__init__.py
deployment/ethiodeploy/status_service.py
docs/ARCHITECTURE.md
docs/CHAT_HISTORY/2026-12-26-TTS-CHAT-ARCHIVE.md
docs/CHAT_HISTORY/INDEX.md
docs/CHI-083-IMPLEMENTATION.md
docs/DECISIONS/DEC-021-ETHIODEPLOY-STATUS-ONLY.md
docs/DECISIONS/DECISION_INDEX.md
docs/DECISIONS/DECISION_LOG.md
docs/GOOGLE_AI_STUDIO_MASTER_PROMPT.md
docs/HINDI_ONLY_TTS_BLUEPRINT.md
docs/INDEX.md
docs/LANGUAGE_FRONTEND.md
docs/LOGS/CHANGELOG.md
docs/LOGS/CHANGE_AUDIT.md
docs/LOGS/CHI-123-REAL-DATA-TRAINING-AUDIT.md
docs/LOGS/GIT_SYNC_HISTORY.md
docs/LOGS/TESTING_HISTORY.md
docs/MASTER_PLAN.md
docs/NATURAL_VOICE_FEATURES.md
docs/PROJECT_STATUS_2026-12-26.md
docs/REGISTRIES/ASSET_REGISTRY.md
docs/REGISTRIES/DEPENDENCY_REGISTRY.md
docs/REGISTRIES/DEVELOPMENT_TASK_OWNERSHIP.md
docs/REGISTRIES/MODEL_REGISTRY.md
docs/REQUIREMENTS.md
docs/RESEARCH/ASSET007_TTS_EXECUTION_R5_DISPOSITION.md
docs/RESEARCH/CURRENT_MODEL_REASSESSMENT_2026-12-26.md
docs/RESEARCH/JARVIS_SUPPORTING_SOURCE/PROVIDER_CONTRACT.md
docs/RESEARCH/JARVIS_TTS_RESEARCH_2026/01_RESEARCH_SUMMARY.md
docs/RESEARCH/JARVIS_TTS_RESEARCH_2026/02_MODEL_ASSESSMENT.md
docs/RESEARCH/JARVIS_TTS_RESEARCH_2026/03_TARGET_ARCHITECTURE.md
docs/RESEARCH/JARVIS_TTS_RESEARCH_2026/04_DEVELOPMENT_ROADMAP.md
docs/RESEARCH/JARVIS_TTS_RESEARCH_2026/05_RISKS_BUGS_AND_ERRORS.md
docs/RESEARCH/JARVIS_TTS_RESEARCH_2026/06_TEST_AND_ACCEPTANCE_PLAN.md
docs/RESEARCH/JARVIS_TTS_RESEARCH_2026/07_REFERENCES.md
docs/RESEARCH/JARVIS_TTS_RESEARCH_2026/README.md
docs/RESEARCH/MAYA2_NATIVE_EVALUATION_2026-12-26.md
docs/RESEARCH/UPSTREAM_SOURCE_INDEX.md
docs/ROADMAP.md
docs/TESTING_LISTENING_REVIEW_TEMPLATE.md
docs/TESTING_RUNBOOK.md
docs/TRAINING_INFRASTRUCTURE.md
docs/TREES/PROJECT_TREE.md
docs/VOICE/ASSET-007_STATUS_RECONCILIATION.md
docs/VOICE/HINDI_FEMALE_MODEL_TRAINING.md
docs/VOICE/LOCAL_VITS_BACKEND.md
docs/VOICE/PRIVATE_DATASET_PREPARATION.md
docs/WINDOWS_TESTER_QUICKSTART.md
main.py
prototype/python/README.md
prototype/python/chitra_tts/__init__.py
prototype/python/chitra_tts/artifact_manifest.py
prototype/python/chitra_tts/asset007_archive.py
prototype/python/chitra_tts/audio_diagnostics.py
prototype/python/chitra_tts/backends/__init__.py
prototype/python/chitra_tts/backends/coqui_vits.py
prototype/python/chitra_tts/contracts.py
prototype/python/chitra_tts/evaluation.py
prototype/python/chitra_tts/inference.py
prototype/python/chitra_tts/kit.py
prototype/python/chitra_tts/language/__init__.py
prototype/python/chitra_tts/language/frontend.py
prototype/python/chitra_tts/language/hindi_inventory.py
prototype/python/chitra_tts/language/languages.py
prototype/python/chitra_tts/language/normalization.py
prototype/python/chitra_tts/language/phonemizer.py
prototype/python/chitra_tts/local_io.py
prototype/python/chitra_tts/private_dataset.py
prototype/python/chitra_tts/prosody.py
prototype/python/chitra_tts/rasa_dataset.py
prototype/python/chitra_tts/tokenizer_validation.py
prototype/python/chitra_tts/training_compat.py
prototype/python/chitra_tts/training_preflight.py
prototype/python/chitra_tts/training_text.py
prototype/python/evaluation/README.md
prototype/python/evaluation/hindi_baseline_corpus.json
prototype/python/evaluation/language_pronunciation_corpus.json
prototype/python/models/README.md
prototype/python/output/README.md
prototype/python/private_voice/README.md
prototype/python/pyproject.toml
prototype/python/reference_audio.py
prototype/python/requirements-runtime-coqui-vits.txt
prototype/python/requirements-training-audio.txt
prototype/python/requirements-training-monitoring.txt
prototype/python/requirements-training-tools.txt
prototype/python/scripts/create_local_vits_model_pack.py
prototype/python/scripts/generate_hindi_female_recording_script.py
prototype/python/scripts/import_rasa_hindi_female.py
prototype/python/scripts/prepare_private_voice_dataset.py
prototype/python/scripts/prepare_reference_audio.ps1
prototype/python/scripts/synthesize_hindi.py
prototype/python/scripts/synthesize_rasa_baseline.py
prototype/python/scripts/train_hindi_female_vits.py
prototype/python/scripts/validate_asset007_r5_archive.py
prototype/python/templates/voice-permission.template.json
prototype/python/tests/test_artifact_manifest.py
prototype/python/tests/test_asset007_archive.py
prototype/python/tests/test_audio_diagnostics.py
prototype/python/tests/test_ethiodeploy_status_service.py
prototype/python/tests/test_hindi_evaluation.py
prototype/python/tests/test_hindi_inventory.py
prototype/python/tests/test_inference_engine.py
prototype/python/tests/test_language_extended.py
prototype/python/tests/test_language_frontend.py
prototype/python/tests/test_local_io.py
prototype/python/tests/test_local_vits_backend.py
prototype/python/tests/test_local_vits_model_pack.py
prototype/python/tests/test_private_dataset.py
prototype/python/tests/test_prosody.py
prototype/python/tests/test_rasa_dataset_validation.py
prototype/python/tests/test_reference_audio.py
prototype/python/tests/test_synthesize_hindi_cli.py
prototype/python/tests/test_synthesize_rasa_baseline.py
prototype/python/tests/test_tokenizer_validation.py
prototype/python/tests/test_training_compat.py
prototype/python/tests/test_training_preflight.py
prototype/python/tests/test_training_text.py
prototype/python/tests/test_vits_training_script.py
prototype/python/tests/test_voice_kit.py
prototype/python/training/README.md
prototype/python/training/requirements-data.txt
prototype/python/training/requirements-training.txt
```


## Contributor coordination — 2026-12-27

- `docs/COORDINATION/README.md` — shared three-contributor protocol and no-overlap rules.
- `docs/COORDINATION/CONTRIBUTOR_ROSTER.md` — contributor IDs, observed account evidence and registration template.
- `docs/COORDINATION/WORKSTREAM_BOARD.md` — task status, branch reservations and exclusive path claims.
- GitHub issue #92 is the live contributor communication/handoff thread.

## Current boundaries

- MARK 39 CHITRA accepts Devanagari Hindi (`hi-IN`) only.
- CHI-083 contains resume guards, Hindi frontend fixes and a separate Rasa baseline evaluator.
- CHI-084 captures Coqui stdout/stderr and repairs synthetic R5 fixture newline/test discovery.
- Rasa is not ASSET-007; no trained checkpoint or genuine CHITRA speech WAV exists.
- The private ASSET-007 R5 archive remains blocked by manifest inventory, transcript/alignment, rights and session-split issues.
- MARK 38 VAANI and MARK 39 CHITRA remain separate.

docs/TEAM_COORDINATION.md


## CHI-094 additions — PR #107 branch-only paths (2026-12-27)

The following paths are present on branch `feat/chi094-architecture-neutral-resource-budget-20261227` and proposed in [PR #107](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/107). They are **not part of the historical `main` tree snapshot above until PR #107 is merged**:

- `prototype/python/chitra_tts/training_budget.py` — architecture-neutral memory and uncompressed PCM storage estimates.
- `prototype/python/scripts/report_training_budget.py` — numeric-input planning CLI with optional exclusive-create JSON report.
- `prototype/python/tests/test_training_budget.py` — synthetic regression tests for arithmetic, capacity, input validation and report-file safety.
- `docs/RESEARCH/COMPUTE_DATA_FEASIBILITY.md` — assumptions, limitations and owner-gated next steps.

The 136-file count and tracked-path block above remain the earlier `main` snapshot at commit `d49f3f497c3f6efa5a9c7cd08c61205b4e39159d`; do not read this branch-only section as a statement that PR #107 has already merged.


## CHI-103 additive documentation path (2026-12-27)

- `docs/RESEARCH/CHI-103-GPU-PROVIDER-DECISION.md` — official Kaggle/Colab comparison, no-cost recommendation, storage/runtime/data privacy gates and preflight commands.

This is an additive Markdown research record. Existing tree snapshots and historical file counts above are retained unchanged as historical snapshots.

## CHI-123 audit addition

- Added docs/LOGS/CHI-123-REAL-DATA-TRAINING-AUDIT.md for the owner-provided Colab execution audit. The training directory, source WAVs, manifests, metrics, acoustic statistics and checkpoint remain outside Git.


## CHI-132 additive documentation path — 2026-12-31

- `docs/VOICE/HINDI_FEMALE_TRANSCRIPT_PROMPTS_HANDOFF.md` — standalone cross-account handoff with 110 generic Hindi female-voice prompt texts, QA and Batch 12 continuation rules.

The historical tree snapshots and tracked-file counts above are retained unchanged. This document contains no private recording, private speaker transcript, model weight or checkpoint.
