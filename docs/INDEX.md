# CHITRA Documentation Index

## Project baseline
- MASTER_PLAN.md — purpose, stages and exit gates
- ARCHITECTURE.md — local TTS pipeline and boundaries
- REQUIREMENTS.md — traceable owner requirements and current states
- ROADMAP.md — small incremental milestones
- ../PROJECT_RULES.md — non-negotiable repository rules

## Imported upstream research
- RESEARCH/CURRENT_MODEL_REASSESSMENT_2026-12-26.md — current IndicF5 / Indic-Speak fit and release-gate review
- RESEARCH/UPSTREAM_SOURCE_INDEX.md — provenance and mapping
- RESEARCH/JARVIS_TTS_RESEARCH_2026/README.md — original MARK 37 research pack source snapshot
- RESEARCH/JARVIS_TTS_RESEARCH_2026/01_RESEARCH_SUMMARY.md
- RESEARCH/JARVIS_TTS_RESEARCH_2026/02_MODEL_ASSESSMENT.md
- RESEARCH/JARVIS_TTS_RESEARCH_2026/03_TARGET_ARCHITECTURE.md
- RESEARCH/JARVIS_TTS_RESEARCH_2026/04_DEVELOPMENT_ROADMAP.md
- RESEARCH/JARVIS_TTS_RESEARCH_2026/05_RISKS_BUGS_AND_ERRORS.md
- RESEARCH/JARVIS_TTS_RESEARCH_2026/06_TEST_AND_ACCEPTANCE_PLAN.md
- RESEARCH/JARVIS_TTS_RESEARCH_2026/07_REFERENCES.md
- RESEARCH/JARVIS_SUPPORTING_SOURCE/PROVIDER_CONTRACT.md — original provider contract specification

## Decisions and registries
- DECISIONS/DECISION_LOG.md
- REGISTRIES/MODEL_REGISTRY.md
- REGISTRIES/ASSET_REGISTRY.md
- REGISTRIES/DEPENDENCY_REGISTRY.md
- VOICE/ASSET-007_STATUS_RECONCILIATION.md
- TREES/PROJECT_TREE.md

## Logs
- LOGS/CHANGELOG.md
- LOGS/CHANGE_AUDIT.md
- LOGS/TESTING_HISTORY.md
- LOGS/GIT_SYNC_HISTORY.md

## Windows tester
- WINDOWS_TESTER_QUICKSTART.md — root PowerShell setup/start flow and local testing steps
- TESTING_RUNBOOK.md — complete owner testing sequence: single Hindi paragraph, 12-case corpus, local output and offline/release gates
- TESTING_LISTENING_REVIEW_TEMPLATE.md — blank scorecard; copy to the ignored local output directory before entering private listening notes

## Evaluation assets
- ../prototype/python/evaluation/README.md
- ../prototype/python/evaluation/hindi_baseline_corpus.json — frozen Hindi text-only evaluation inputs

## Prototype
- ../prototype/python/README.md — isolated desktop prototype setup and test commands
- ../prototype/python/tester_app.py — minimal Windows ASSET-007 test GUI
- ../prototype/python/reference_audio.py — private reference clip trim/resample helper with source/crop fingerprinting
- ../prototype/python/chitra_tts/model_integrity.py — pinned local model manifest and SHA-256 validation
- ../prototype/python/chitra_tts/audio_diagnostics.py — local objective PCM WAV checks only
- ../prototype/python/chitra_tts/ — provider contract, fail-closed facade and IndicF5 adapter
- ../.github/workflows/python-tests.yml — dependency-free CI contract tests

## Native Android app handoff
- ARCHITECTURE.md — full local TTS pipeline, Android layers, model/voice boundaries, offline rules and mandatory Liquid Glass design.
- GOOGLE_AI_STUDIO_MASTER_PROMPT.md — single copy-paste instruction for native Kotlin/Compose app generation and on-device IndicF5 integration.
