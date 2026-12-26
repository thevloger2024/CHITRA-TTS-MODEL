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
│   ├── MASTER_PLAN.md
│   ├── RESEARCH/CURRENT_MODEL_REASSESSMENT_2026-12-26.md
│   ├── ARCHITECTURE.md
│   ├── REQUIREMENTS.md
│   ├── ROADMAP.md
│   ├── DECISIONS/DECISION_LOG.md
│   ├── REGISTRIES/
│   ├── VOICE/ASSET-007_STATUS_RECONCILIATION.md
│   ├── TREES/PROJECT_TREE.md
│   ├── RESEARCH/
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
    │   └── audio_diagnostics.py
    ├── examples/run_indicf5_local.py
    ├── tester_app.py (minimal Windows ASSET-007 test GUI)
    ├── reference_audio.py (short prompt preparation)
    ├── scripts/
    │   └── run_chitra_tts_tester.ps1
    ├── evaluation/
    │   ├── README.md
    │   └── hindi_baseline_corpus.json
    ├── tests/
    │   └── test_audio_diagnostics.py
    │   └── test_windows_entrypoints.py
    ├── models/README.md
    ├── private_voice/README.md
    └── output/README.md
~~~

This is the intended bootstrap tree. Update this document in the same change whenever a directory or subsystem is added, removed or renamed. Model weights and private voice files are intentionally absent.
