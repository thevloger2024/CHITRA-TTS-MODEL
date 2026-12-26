# CHITRA Repository Tree — Current Main

Snapshot: 2026-12-26
Main commit at tree capture: 93a886b750fd1a38ee825a5b397be1ade4563f58
Main commit at tree capture: 172fe13ea4c3af66037801ce1a0066ba18de3691
Tracked file blobs: 130. Private audio, transcripts, tokens, permission evidence, embeddings, model weights and generated speech are excluded by design.

## Tracked paths

~~~text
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
docs/DECISIONS/DEC-021-ETHIODEPLOY-STATUS-ONLY.md
docs/DECISIONS/DECISION_INDEX.md
docs/DECISIONS/DECISION_LOG.md
docs/GOOGLE_AI_STUDIO_MASTER_PROMPT.md
docs/HINDI_ONLY_TTS_BLUEPRINT.md
docs/INDEX.md
docs/LANGUAGE_FRONTEND.md
docs/LOGS/CHANGELOG.md
docs/LOGS/CHANGE_AUDIT.md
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
prototype/python/scripts/train_hindi_female_vits.py
prototype/python/templates/voice-permission.template.json
prototype/python/tests/test_artifact_manifest.py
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
prototype/python/tests/test_tokenizer_validation.py
prototype/python/tests/test_training_compat.py
prototype/python/tests/test_training_preflight.py
prototype/python/tests/test_training_text.py
prototype/python/tests/test_vits_training_script.py
prototype/python/tests/test_voice_kit.py
prototype/python/training/README.md
prototype/python/training/requirements-data.txt
prototype/python/training/requirements-training.txt
~~~

## Current project boundaries

- MARK 39 CHITRA accepts Devanagari Hindi (hi-IN) only.
- The main source includes spoken-Hindi transcript normalization, Devanagari VITS inventory, Rasa import/validation safeguards, a random-initialization VITS trainer, local Coqui VITS adapter, and fail-closed tokenizer preflight.
- CHI-079 tokenizer validation checks exact vocabulary membership, OOV state, explicit blank token and token IDs across train/validation/held-out test text and fixed Hindi smoke prompts before VITS model construction.
- Inference reuses one PreparedHindiRequest across complete and provider-streaming interfaces; Coqui itself does not stream.
- EthioDeploy service is health/status only; speech synthesis is unavailable.
- Latest source CI at tree capture: run #163 tested source commit 66f3126f98bfef346f8310c0d40fbbf12894285f and passed editable package installation, compile and 216 tests on Python 3.10 and Python 3.12. Main commit 172fe13 is a later documentation-only merge.
- Latest main CI at tree capture: run #163 passed editable package installation, compile and 216 tests on Python 3.10 and Python 3.12.
- Latest main source CI at tree capture: run #163 passed 216 tests on Python 3.10 and Python 3.12 (source commit `66f3126f98bfef346f8310c0d40fbbf12894285f`).
- Hindi INR normalization preserves the negative sign exactly once for extended precision (CHI-081). No new tracked asset was added.
- No trained ASSET-007 checkpoint or genuine CHITRA-generated WAV exists. The Rasa baseline has not been imported/trained and is not ASSET-007.
- MARK 38 VAANI S2S is a separate repository and must not be merged into CHITRA.

## CHI-080 tracked-path update — 2026-12-26

No new source or asset path was created. CHI-080 updates the existing Hindi normalization module and frontend regression test, plus the documented plan, requirement, architecture, registries, audit/testing and Git sync history. No private voice asset or runtime binary is tracked.

## CHI-080 completion note — 2026-12-26

The negative INR precision correction is merged to main through PR #72 (`66f3126f98bfef346f8310c0d40fbbf12894285f`). CI run #161 passed 216 dependency-free tests on Python 3.10 and 216 on Python 3.12. This update adds no model, checkpoint, runtime binary, private audio or new source path.
## CHI-081 tracked-path note — 2026-12-26

The source/test correction is contained in existing paths `prototype/python/chitra_tts/language/normalization.py` and `prototype/python/tests/test_language_frontend.py`, already merged through PR #72. This documentation PR introduces no new source or private asset paths. The tracked-file inventory remains at 130 blobs at main commit `172fe13ea4c3af66037801ce1a0066ba18de3691`.


## ASSET-007 R5 archive preflight additions — 2026-12-26

- prototype/python/chitra_tts/asset007_archive.py — local-only ZIP/checksum/inventory and training-readiness checks; sanitized aggregate report only.
- prototype/python/scripts/validate_asset007_r5_archive.py — owner-run CLI; no extraction or upload.
- prototype/python/tests/test_asset007_archive.py — synthetic fixture tests for valid package, hash/inventory failure, unsafe paths, session overlap, rights, estimated boundaries and report privacy.
