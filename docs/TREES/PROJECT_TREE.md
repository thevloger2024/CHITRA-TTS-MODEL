# CHITRA Repository Tree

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

## Language frontend additions (2026-12-26)

    prototype/python/chitra_tts/language/
        __init__.py
        frontend.py
        normalization.py
        phonemizer.py
    prototype/python/tests/test_language_frontend.py
    docs/LANGUAGE_FRONTEND.md

This is an optional text-preparation foundation; it does not add a model, backend, audio file, private transcript or inference service.

## Training infrastructure additions (2026-12-26)

    docs/TRAINING_INFRASTRUCTURE.md
    prototype/python/requirements-training-tools.txt
    prototype/python/requirements-training-audio.txt
    prototype/python/requirements-training-monitoring.txt
    prototype/python/chitra_tts/training_preflight.py
    prototype/python/tests/test_training_preflight.py

These additions provide read-only host inventory and optional generic tools only. No model, training data, checkpoint, active provider or CUDA wheel is added.
