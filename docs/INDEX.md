# CHITRA Documentation Index

## Project baseline
- MASTER_PLAN.md — purpose, stages and exit gates
- ARCHITECTURE.md — local TTS pipeline and current no-backend boundary
- REQUIREMENTS.md — traceable owner requirements and current states
- ROADMAP.md — small incremental milestones
- ../PROJECT_RULES.md — non-negotiable repository rules
- ../AGENTS.md — repository-specific agent instructions

## Historical upstream research and provenance
- RESEARCH/CURRENT_MODEL_REASSESSMENT_2026-12-26.md — ARCHIVED candidate research; superseded by DEC-011/DEC-012 and not active implementation guidance
- RESEARCH/MAYA2_NATIVE_EVALUATION_2026-12-26.md — DEC-018; owner-approved external candidate screen only; no download or integration
- RESEARCH/UPSTREAM_SOURCE_INDEX.md — provenance and mapping of imported TTS-only material
- RESEARCH/JARVIS_TTS_RESEARCH_2026/README.md — original MARK 37 research-pack source snapshot
- RESEARCH/JARVIS_TTS_RESEARCH_2026/01_RESEARCH_SUMMARY.md through 07_REFERENCES.md — preserved historical research
- RESEARCH/JARVIS_SUPPORTING_SOURCE/PROVIDER_CONTRACT.md — original provider-contract specification

## Decisions and registries
- DECISIONS/DECISION_LOG.md
- REGISTRIES/MODEL_REGISTRY.md — no active model selected
- REGISTRIES/ASSET_REGISTRY.md
- REGISTRIES/DEPENDENCY_REGISTRY.md — active dependency/toolchain record
- VOICE/ASSET-007_STATUS_RECONCILIATION.md
- TREES/PROJECT_TREE.md

## Logs
- LOGS/CHANGELOG.md
- LOGS/CHANGE_AUDIT.md
- LOGS/TESTING_HISTORY.md
- LOGS/GIT_SYNC_HISTORY.md

## Current owner utilities and testing
- WINDOWS_TESTER_QUICKSTART.md — local reference-audio preparation only; former synthesis GUI and model setup are retired
- TESTING_RUNBOOK.md — contract, helper and CI test steps; no real synthesis is currently available
- TESTING_LISTENING_REVIEW_TEMPLATE.md — blank scorecard for a future separately approved backend

## Evaluation assets
- ../prototype/python/evaluation/README.md
- ../prototype/python/evaluation/hindi_baseline_corpus.json — frozen Hindi text-only evaluation inputs, not generated speech

## Python foundation
- ../prototype/python/README.md — dependency-free contracts and reusable local utilities
- ../prototype/python/chitra_tts/contracts.py — provider and voice data contracts
- ../prototype/python/chitra_tts/kit.py — fail-closed provider facade; no default backend
- ../prototype/python/chitra_tts/prosody.py — backend-independent natural-voice settings and metadata planner; no audio synthesis
- ../prototype/python/chitra_tts/evaluation.py — generic local evaluation runner requiring an injected approved backend
- ../prototype/python/chitra_tts/local_io.py — private transcript input and atomic local WAV helper
- ../prototype/python/chitra_tts/audio_diagnostics.py — local objective PCM WAV checks
- ../prototype/python/reference_audio.py — source/crop fingerprinting and private reference preparation
- ../prototype/python/scripts/prepare_reference_audio.ps1 — optional local FFmpeg conversion helper
- ../prototype/python/tests/ — dependency-free contract and utility tests

## Native Android app handoff
- ARCHITECTURE.md — Android layers, voice boundary, offline rules and mandatory Liquid Glass design.
- GOOGLE_AI_STUDIO_MASTER_PROMPT.md — single prompt for a native Kotlin/Compose app shell with speech generation disabled until a future backend is approved.

## Private voice dataset preparation
- VOICE/PRIVATE_DATASET_PREPARATION.md — local-only VAD dataset workflow, transcript gate and readiness status.
- ../prototype/python/chitra_tts/private_dataset.py — private audio conversion, manifest generation and human-verified transcript gate.
- ../prototype/python/scripts/prepare_private_voice_dataset.py — local-only CLI.
- ../prototype/python/tests/test_private_dataset.py — manifest and transcript-safety unit tests.
- LANGUAGE_FRONTEND.md — v1 frontend API, support matrix, limitations and acceptance gates
- ../prototype/python/chitra_tts/language/ — dependency-free Unicode/text normalization and optional IPA metadata
- ../prototype/python/tests/test_language_frontend.py — text normalization, number expansion, punctuation, G2P and lexicon tests

- Current local pilot update: provisional transcript is present but unverified; dataset and model training gates remain blocked.
## Hindi-only TTS system
- HINDI_ONLY_TTS_BLUEPRINT.md — the in-house Hindi-only TTS architecture, component status, dataset and training gates.
- LANGUAGE_FRONTEND.md — strict Hindi-only text normalization, G2P and VoiceKit input contract.


## Language frontend v2 and training preflight
- LANGUAGE_FRONTEND.md — Hindi-first v2 frontend, partial Romanized Hindi and starter Indic packs, limitations and acceptance gates.
- NATURAL_VOICE_FEATURES.md — prosody controls, natural-pause planning, emotion/intonation metadata and remaining acoustic gates.
- TRAINING_INFRASTRUCTURE.md — read-only host preflight and candidate-neutral optional environment.
- ../prototype/python/chitra_tts/language/romanized.py — conservative local Romanized-Hindi conversion.
- ../prototype/python/chitra_tts/language/languages.py — locale capability/status registry.
- ../prototype/python/evaluation/language_pronunciation_corpus.json — text-only development seeds, not native-speaker gold labels.
- ../prototype/python/chitra_tts/training_preflight.py — read-only host inventory.
- ../prototype/python/requirements-training-tools.txt — optional candidate-neutral training utilities, not installed in base package.


## Hindi-female first-model training
- VOICE/HINDI_FEMALE_MODEL_TRAINING.md — Hindi-only female VITS path, gated Rasa access and ASSET-007 identity boundary
- ../prototype/python/training/README.md — local data import and scratch training instructions
- ../prototype/python/scripts/import_rasa_hindi_female.py — authenticated female/neutral/Hindi corpus importer
- ../prototype/python/scripts/train_hindi_female_vits.py — local VITS training from random initialization
- ../prototype/python/scripts/generate_hindi_female_recording_script.py — vowel/consonant/matra/nukta/conjunct/barakhadi prompts
- ../prototype/python/chitra_tts/language/hindi_inventory.py — Hindi grapheme inventory and coverage checks
## Active Hindi language frontend
- LANGUAGE_FRONTEND.md — Hindi-only frontend API, limitations and pronunciation acceptance gates.
- ../prototype/python/chitra_tts/language/ — Hindi-only Devanagari normalization, registry and diagnostic IPA.
- ../prototype/python/tests/test_language_frontend.py — Hindi normalization, numbers, punctuation, G2P and fail-closed unsupported-language tests.
- ../prototype/python/tests/test_language_extended.py — Hindi schwa, conjunct, nukta, nasalization and scope regressions.
- ../prototype/python/evaluation/language_pronunciation_corpus.json — Hindi-only text development seed; not a gold standard.

## Training host preflight
- TRAINING_INFRASTRUCTURE.md — read-only host preflight and candidate-neutral optional environment.
- ../prototype/python/chitra_tts/training_preflight.py — read-only host inventory.
- ../prototype/python/requirements-training-tools.txt — minimal candidate-neutral preparation tools.
- ../prototype/python/requirements-training-audio.txt — optional SciPy/librosa signal-analysis stack.
- ../prototype/python/requirements-training-monitoring.txt — optional TensorBoard metrics.


## Inference engine foundation
- ../prototype/python/chitra_tts/inference.py — model-neutral complete-WAV and optional streaming orchestration, local runtime attestation and latency metrics; no model bundled
- ../prototype/python/tests/test_inference_engine.py — fail-closed, WAV validation, streaming and lifecycle contract tests using test doubles only


- [Local VITS backend](VOICE/LOCAL_VITS_BACKEND.md) — runtime adapter, local model-pack layout, permission/hash requirements and current synthesis blockers.
