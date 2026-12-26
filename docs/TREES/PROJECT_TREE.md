# CHITRA Repository Tree

~~~text
/
├── .github/
│   ├── workflows/python-tests.yml
│   └── pull_request_template.md
├── AGENTS.md
├── PROJECT_RULES.md
├── README.md
├── SETUP-CHITRA-TEST.ps1
├── START-CHITRA-TEST.ps1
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
│   ├── DECISIONS/DECISION_LOG.md
│   ├── REGISTRIES/
│   ├── VOICE/ASSET-007_STATUS_RECONCILIATION.md
│   ├── TREES/PROJECT_TREE.md
│   ├── RESEARCH/
│   │   ├── CURRENT_MODEL_REASSESSMENT_2026-12-26.md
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
    ├── chitra_tts/
    │   ├── audio_diagnostics.py
    │   ├── evaluation.py
    │   ├── model_integrity.py
    │   ├── backends/indicf5.py
    │   ├── contracts.py
    │   ├── demo.py
    │   └── kit.py
    ├── examples/run_indicf5_local.py
    ├── tester_app.py
    ├── reference_audio.py
    ├── scripts/
    │   ├── setup_indicf5_windows.ps1
    │   ├── download_indicf5_model.ps1
    │   ├── prepare_reference_audio.ps1
    │   └── run_chitra_tts_tester.ps1
    ├── evaluation/
    │   ├── README.md
    │   └── hindi_baseline_corpus.json
    ├── tests/
    │   ├── test_indicf5_backend.py
    │   ├── test_indicf5_demo.py
    │   ├── test_reference_audio.py
    │   ├── test_voice_kit.py
    │   ├── test_windows_entrypoints.py
    │   ├── test_audio_diagnostics.py
    │   ├── test_hindi_evaluation.py
    │   └── test_model_integrity.py
    ├── models/README.md
    ├── private_voice/README.md
    └── output/README.md
~~~

This is the current source tree. Model weights, model integrity manifest, private voice files, transcripts, embeddings and generated WAVs are intentionally absent from GitHub. The manifest is created only in the local ignored model directory after the pinned download.

## New documentation file
- docs/GOOGLE_AI_STUDIO_MASTER_PROMPT.md — single native Android app + offline IndicF5 integration instruction for AI Studio. No Android application source or APK has been added by this documentation change.
