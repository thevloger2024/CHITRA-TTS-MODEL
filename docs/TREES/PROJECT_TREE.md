# CHITRA Repository Tree — Current Main

~~~text
/
├── .github/
│   ├── workflows/python-tests.yml
│   └── pull_request_template.md
├── AGENTS.md
├── PROJECT_RULES.md
├── README.md
├── MARK_PROJECT_REGISTRY.md
├── LICENSES_AND_ATTRIBUTIONS.md
├── SECURITY.md
├── PROVENANCE.md
├── .gitignore
├── .gitattributes
├── docs/
│   ├── INDEX.md
│   ├── WINDOWS_TESTER_QUICKSTART.md
│   ├── TESTING_RUNBOOK.md
│   ├── TESTING_LISTENING_REVIEW_TEMPLATE.md
│   ├── MASTER_PLAN.md
│   ├── ARCHITECTURE.md
│   ├── REQUIREMENTS.md
│   ├── ROADMAP.md
│   ├── GOOGLE_AI_STUDIO_MASTER_PROMPT.md
│   ├── DECISIONS/DECISION_LOG.md
│   ├── REGISTRIES/
│   ├── VOICE/ASSET-007_STATUS_RECONCILIATION.md
│   ├── TREES/PROJECT_TREE.md
│   ├── RESEARCH/
│   │   ├── CURRENT_MODEL_REASSESSMENT_2026-12-26.md (ARCHIVED)
│   │   ├── UPSTREAM_SOURCE_INDEX.md
│   │   ├── JARVIS_TTS_RESEARCH_2026/ (original eight-file snapshot)
│   │   └── JARVIS_SUPPORTING_SOURCE/PROVIDER_CONTRACT.md
│   └── LOGS/
│       ├── CHANGELOG.md
│       ├── CHANGE_AUDIT.md
│       ├── TESTING_HISTORY.md
│       └── GIT_SYNC_HISTORY.md
└── prototype/python/
    ├── README.md
    ├── pyproject.toml
    ├── requirements-training-tools.txt
    ├── requirements-training-audio.txt
    ├── requirements-training-monitoring.txt
    ├── chitra_tts/
    │   ├── __init__.py
    │   ├── audio_diagnostics.py
    │   ├── evaluation.py
    │   ├── local_io.py
    │   ├── contracts.py
    │   ├── kit.py
    │   └── backends/__init__.py (no active provider)
    ├── reference_audio.py
    ├── scripts/prepare_reference_audio.ps1
    ├── evaluation/
    │   ├── README.md
    │   └── hindi_baseline_corpus.json
    ├── tests/
    │   ├── test_audio_diagnostics.py
    │   ├── test_hindi_evaluation.py
    │   ├── test_local_io.py
    │   ├── test_reference_audio.py
    │   └── test_voice_kit.py
    ├── models/README.md
    ├── private_voice/README.md
    └── output/README.md
~~~

## Retired active paths
The IndicF5 backend, model-integrity loader, model downloader/setup scripts, model-bound synthesis example, candidate-specific Windows GUI/launchers and their tests were removed by DEC-011. They remain recoverable from Git history; no private voice media or model weights were deleted because none were present in the tracked repository tree.

The Hindi corpus is text-only. The remaining evaluation runner accepts an injected backend, but current CI uses fake backends only; no real synthesis is available.
**Snapshot:** 2026-12-26  
**Main at start of this tree refresh:** `fdfa35a74ab81e7815ca84bc5d44629f7403b1d5`  
**Tracked file blobs before this documentation commit:** 118. Private voice recordings, exact transcripts, permissions, credentials, model weights and generated speech are excluded by design.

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
docs/ARCHITECTURE.md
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
prototype/python/tests/test_training_compat.py
prototype/python/tests/test_training_preflight.py
prototype/python/tests/test_training_text.py
prototype/python/tests/test_vits_training_script.py
prototype/python/tests/test_voice_kit.py
prototype/python/training/README.md
prototype/python/training/requirements-data.txt
prototype/python/training/requirements-training.txt
~~~

- prototype/python/scripts/synthesize_hindi.py — local-only Hindi WAV generation command.
- prototype/python/tests/test_synthesize_hindi_cli.py — text-file input and no-overwrite output tests.


## EthioDeploy status-only addition
- `main.py` — minimal deployment entrypoint; starts the status-only service.
- `deployment/__init__.py` and `deployment/ethiodeploy/__init__.py` — deployment package markers.
- `deployment/ethiodeploy/status_service.py` — standard-library HTTP health/status surface; no text/audio input or synthesis route.
- `deployment/ethiodeploy/README.md` — owner-run deployment guide and free-tier constraints.
- `prototype/python/tests/test_ethiodeploy_status_service.py` — seven local HTTP and fail-closed tests.
- `docs/DECISIONS/DEC-021-ETHIODEPLOY-STATUS-ONLY.md` — deployment policy boundary.
    docs/TRAINING_INFRASTRUCTURE.md
    prototype/python/requirements-training-tools.txt
    prototype/python/requirements-training-audio.txt
    prototype/python/requirements-training-monitoring.txt
    prototype/python/chitra_tts/training_preflight.py
    prototype/python/tests/test_training_preflight.py
## Current scope and exclusions

- Product text input is Devanagari Hindi (hi-IN) only.
- Active source includes spoken-Hindi training text normalization, Devanagari character inventory, Rasa dataset validation, VITS baseline training script, and local ASSET-007 Coqui VITS adapter/model-pack CLI.
- Main CI run #123 passed 175 tests on Python 3.10 and 175 on Python 3.12.
- No trained ASSET-007 checkpoint or real CHITRA-generated WAV exists.
- Gated Rasa baseline has not been imported/trained; Rasa is not ASSET-007.
- Private R5 ASSET-007 media remains outside Git; phrase review is recorded but word timing estimates are not training labels.
- MARK 38 VAANI S2S is a separate project. Never copy its code, data or runtime into CHITRA.

## Conversation archive addition — 2026-12-26
```text
docs/CHAT_HISTORY/INDEX.md
docs/CHAT_HISTORY/2026-12-26-TTS-CHAT-ARCHIVE.md
```
These files contain dated, evidence-labelled conversation summaries and terminal-log provenance only. They contain no private audio, exact private transcripts, credentials, embeddings, model weights or MARK 38 VAANI project material.


## CHI-079 engineering note
- `docs/ENGINEERING/CHI-079_TOKENIZER_PREFLIGHT.md` — tokenizer design, validation contract, integration command, tests and evidence limitations.
