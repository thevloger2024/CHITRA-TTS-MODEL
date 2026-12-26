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
│   ├── NATURAL_VOICE_FEATURES.md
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
    │   ├── prosody.py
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
    │   ├── test_voice_kit.py
    │   └── test_prosody.py
    ├── models/README.md
    ├── private_voice/README.md
    └── output/README.md
~~~

## Retired active paths
The IndicF5 backend, model-integrity loader, model downloader/setup scripts, model-bound synthesis example, candidate-specific Windows GUI/launchers and their tests were removed by DEC-011. They remain recoverable from Git history; no private voice media or model weights were deleted because none were present in the tracked repository tree.

The Hindi corpus is text-only. The remaining evaluation runner accepts an injected backend, but current CI uses fake backends only; no real synthesis is available.

## Additions in the private dataset preparation batch
- `docs/VOICE/PRIVATE_DATASET_PREPARATION.md`
- `prototype/python/chitra_tts/private_dataset.py`
- `prototype/python/scripts/prepare_private_voice_dataset.py`
- `prototype/python/tests/test_private_dataset.py`

Private runtime data is deliberately not part of this tree. `prototype/python/private_voice/*` remains ignored except for its README.
## Language frontend additions (2026-12-26)

    prototype/python/chitra_tts/language/
        __init__.py
        frontend.py
        normalization.py
        phonemizer.py
    prototype/python/tests/test_language_frontend.py
    docs/LANGUAGE_FRONTEND.md

This is an optional text-preparation foundation; it does not add a model, backend, audio file, private transcript or inference service.
## Hindi-only model blueprint addition
- docs/HINDI_ONLY_TTS_BLUEPRINT.md — owner-approved monolingual Hindi model plan, data requirements and training gates.

The existing prototype/python/chitra_tts/language/ package is now Hindi-only. Its VoiceKit integration constructs PreparedHindiRequest with normalized Hindi text and word-level Hindi phoneme strings. No acoustic model/vocoder files or weights are present.


## Language frontend v2
- `prototype/python/chitra_tts/language/romanized.py`
- updated `language/__init__.py`, `languages.py`, `normalization.py` and `phonemizer.py`
- `prototype/python/evaluation/language_pronunciation_corpus.json` (text-only development seeds)
- `prototype/python/tests/test_language_extended.py`

## Training host preflight
- `prototype/python/chitra_tts/training_preflight.py`
- `prototype/python/requirements-training-tools.txt` (optional isolated profile)
## Active Hindi-only language frontend
- prototype/python/chitra_tts/language/__init__.py
- prototype/python/chitra_tts/language/languages.py (hi-IN only)
- prototype/python/chitra_tts/language/normalization.py
- prototype/python/chitra_tts/language/phonemizer.py
- prototype/python/evaluation/language_pronunciation_corpus.json (Hindi-only text seeds)
- prototype/python/tests/test_language_frontend.py
- prototype/python/tests/test_language_extended.py
- docs/LANGUAGE_FRONTEND.md

Romanized-Hindi and other-language runtime packs are not present in the active tree. The frontend remains text/IPA preparation only; it does not add a TTS model or synthesis backend.

## Training host preflight
- `prototype/python/chitra_tts/training_preflight.py`
- `prototype/python/requirements-training-tools.txt` (minimal isolated profile)
- `prototype/python/requirements-training-audio.txt` (optional SciPy/librosa)
- `prototype/python/requirements-training-monitoring.txt` (optional TensorBoard)
- `prototype/python/tests/test_training_preflight.py`
- `docs/TRAINING_INFRASTRUCTURE.md`

These additions are local/offline utilities only. They do not add a synthesizer or training loop.

## Natural voice / prosody additions (2026-12-26)

    prototype/python/chitra_tts/prosody.py
    prototype/python/tests/test_prosody.py
    docs/NATURAL_VOICE_FEATURES.md

These are dependency-free request and timing/modulation metadata utilities only. No active model, backend, voice sample or synthesized audio is added.

## Hindi-female training additions (2026-12-26)

    prototype/python/chitra_tts/language/hindi_inventory.py
    prototype/python/tests/test_hindi_inventory.py
    prototype/python/scripts/generate_hindi_female_recording_script.py
    prototype/python/scripts/import_rasa_hindi_female.py
    prototype/python/scripts/train_hindi_female_vits.py
    prototype/python/training/requirements-data.txt
    prototype/python/training/requirements-training.txt
    prototype/python/training/README.md
    docs/VOICE/HINDI_FEMALE_MODEL_TRAINING.md

All private audio, local manifests, dataset copies, HF tokens and checkpoints remain ignored and outside Git.
## Inference orchestration additions (2026-12-26)

    prototype/python/chitra_tts/
        inference.py                         # model-neutral complete/stream orchestration contract
    prototype/python/tests/
        test_inference_engine.py              # deterministic provider-contract tests only

No model adapter, model weights, private voice data or generated audio is included by these additions.


## Local VITS backend additions — 2026-12-26

- prototype/python/chitra_tts/backends/coqui_vits.py — explicit local ASSET-007 Coqui VITS runtime adapter.
- prototype/python/chitra_tts/backends/__init__.py — backend export.
- prototype/python/scripts/create_local_vits_model_pack.py — local metadata and SHA-256 manifest creator.
- prototype/python/templates/voice-permission.template.json — blank permission declaration template.
- prototype/python/requirements-runtime-coqui-vits.txt — optional pinned runtime profile.
- prototype/python/tests/test_local_vits_backend.py — fake-synthesizer contract tests.
- docs/VOICE/LOCAL_VITS_BACKEND.md — backend setup, API and blocker documentation.


## Local synthesis CLI addition — 2026-12-26

- prototype/python/scripts/synthesize_hindi.py — local-only Hindi WAV generation command.
- prototype/python/tests/test_synthesize_hindi_cli.py — text-file input and no-overwrite output tests.


## EthioDeploy status-only addition
- `main.py` — minimal deployment entrypoint; starts the status-only service.
- `deployment/__init__.py` and `deployment/ethiodeploy/__init__.py` — deployment package markers.
- `deployment/ethiodeploy/status_service.py` — standard-library HTTP health/status surface; no text/audio input or synthesis route.
- `deployment/ethiodeploy/README.md` — owner-run deployment guide and free-tier constraints.
- `prototype/python/tests/test_ethiodeploy_status_service.py` — seven local HTTP and fail-closed tests.
- `docs/DECISIONS/DEC-021-ETHIODEPLOY-STATUS-ONLY.md` — deployment policy boundary.
