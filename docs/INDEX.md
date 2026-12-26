# CHITRA Documentation Index

## Current project status and rules
- PROJECT_STATUS_2026-12-26.md — current evidence, dataset gates, training and runtime blockers
- ../PROJECT_RULES.md — non-negotiable project and privacy rules
- ../AGENTS.md — repository-specific agent instructions
- ../MARK_PROJECT_REGISTRY.md — canonical MARK 39 registry
- REQUIREMENTS.md — unique canonical requirements IDs and current states
- DECISIONS/DECISION_INDEX.md — current decision interpretation and historical duplicate-ID note
- DECISIONS/DECISION_LOG.md — append-only historical decisions
- MASTER_PLAN.md — milestones and acceptance gates
- ROADMAP.md — incremental plan
- ARCHITECTURE.md — local TTS and Android architecture

## Language and natural voice
- LANGUAGE_FRONTEND.md — active Hindi-only Devanagari frontend and limitations
- NATURAL_VOICE_FEATURES.md — prosody settings and metadata planner; audible effects require a real backend
- ../prototype/python/chitra_tts/language/ — Hindi-only normalization, language registry and diagnostic IPA
- ../prototype/python/chitra_tts/prosody.py — pause/intonation/emotion/rate/pitch/loudness metadata
- ../prototype/python/tests/test_language_frontend.py and test_language_extended.py — Hindi frontend regression tests
- ../prototype/python/evaluation/language_pronunciation_corpus.json — text development seeds, not gold pronunciation labels

## Training and private dataset
- TRAINING_INFRASTRUCTURE.md — host preflight, isolated dependencies and current training gate
- VOICE/HINDI_FEMALE_MODEL_TRAINING.md — DEC-019 VITS baseline recipe and gated Rasa import
- VOICE/PRIVATE_DATASET_PREPARATION.md — R5 phrase review, word alignment, rights and data sufficiency
- VOICE/ASSET-007_STATUS_RECONCILIATION.md — source permission/provenance note
- RESEARCH/ASSET007_TTS_EXECUTION_R5_DISPOSITION.md — private R5 execution archive status
- ../prototype/python/chitra_tts/rasa_dataset.py — fail-closed Rasa integrity validator
- ../prototype/python/scripts/import_rasa_hindi_female.py — authenticated local Rasa importer
- ../prototype/python/scripts/train_hindi_female_vits.py — VITS scratch training entrypoint; not run
- ../prototype/python/training/README.md — isolated local training instructions
- ../prototype/python/chitra_tts/training_preflight.py — read-only host inventory
- ../prototype/python/requirements-training-tools.txt — optional minimal prep profile
- ../prototype/python/requirements-training-audio.txt — optional audio-analysis profile
- ../prototype/python/requirements-training-monitoring.txt — optional metrics profile
- ../prototype/python/chitra_tts/hindi_inventory.py — Hindi training character inventory
- ../prototype/python/scripts/generate_hindi_female_recording_script.py — barakhadi and phonetic recording prompts

## Model and asset registries
- REGISTRIES/MODEL_REGISTRY.md — VITS recipe selected; no active inference runtime
- REGISTRIES/ASSET_REGISTRY.md — ASSET-007 and Rasa baseline separation
- REGISTRIES/DEPENDENCY_REGISTRY.md — active base and optional training dependencies
- TREES/PROJECT_TREE.md — current tracked file tree
- LICENSES_AND_ATTRIBUTIONS.md and PROVENANCE.md — source/licence records

## Python contracts and local utilities
- ../prototype/python/chitra_tts/contracts.py — request/provider contracts
- ../prototype/python/chitra_tts/kit.py — fail-closed Hindi VoiceKit
- ../prototype/python/chitra_tts/inference.py — model-neutral complete/streaming orchestration contract
- ../prototype/python/chitra_tts/evaluation.py — injected-backend evaluation; fake provider tests only
- ../prototype/python/chitra_tts/audio_diagnostics.py — local WAV checks
- ../prototype/python/chitra_tts/private_dataset.py and scripts/prepare_private_voice_dataset.py — local private VAD dataset helper
- ../prototype/python/reference_audio.py — source/crop fingerprinted reference preparation
- ../prototype/python/tests/ — dependency-free helper and contract suite

## Testing and logs
- TESTING_RUNBOOK.md — contract/helper checks; no real synthesis available
- TESTING_LISTENING_REVIEW_TEMPLATE.md — blank future listening scorecard
- LOGS/TESTING_HISTORY.md — test evidence and limitations
- LOGS/CHANGELOG.md — user-facing milestones
- LOGS/CHANGE_AUDIT.md — scope, security and verification audit
- LOGS/GIT_SYNC_HISTORY.md — branch/commit history

## Historical research only
- RESEARCH/CURRENT_MODEL_REASSESSMENT_2026-12-26.md — archived candidate research
- RESEARCH/MAYA2_NATIVE_EVALUATION_2026-12-26.md — DEC-018 screen only; no adoption
- RESEARCH/UPSTREAM_SOURCE_INDEX.md — imported research provenance
- RESEARCH/JARVIS_TTS_RESEARCH_2026/ — original upstream TTS research snapshot
- RESEARCH/JARVIS_SUPPORTING_SOURCE/PROVIDER_CONTRACT.md — upstream specification snapshot

## Local VITS backend
- VOICE/LOCAL_VITS_BACKEND.md — local Coqui adapter, model-pack layout, permissions and current real-inference blockers
- ../prototype/python/chitra_tts/backends/coqui_vits.py — ASSET-007-only local VITS adapter
- ../prototype/python/tests/test_local_vits_backend.py — fake-synthesizer contract tests; no real model weights
