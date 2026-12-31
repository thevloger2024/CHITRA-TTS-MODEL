# CHITRA Documentation Index

## Current project status and rules
- PROJECT_STATUS_2026-12-26.md — historical snapshot before CHI-119–CHI-123 real-data training audit; see the current README and CHI-123 audit log for later evidence
- ../PROJECT_RULES.md — non-negotiable project and privacy rules
- ../AGENTS.md — repository-specific agent instructions

## Mandatory pre-work reading — CHI-129
- `RESEARCH/LOCAL_HINDI_TTS_VOICE_CLONING_RESEARCH_2026-12-30.md` — incoming owner-supplied local Hindi TTS/voice-cloning research digest. **Every contributor/agent must read it before every task; it is research input, not an approved model/architecture decision.** Follow the full reading gate in `../AGENTS.md`.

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
- LOGS/CHI-123-REAL-DATA-TRAINING-AUDIT.md — owner-provided Colab run evidence, checkpoint integrity and resume limitations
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
- CHI-083 — [resumable training, Hindi text fixes and Rasa baseline evaluator](CHI-083-IMPLEMENTATION.md)
- ../prototype/python/chitra_tts/tokenizer_validation.py — fail-closed Coqui 0.22.0 Hindi grapheme/OOV tokenizer preflight; transcript-safe diagnostics
- ../prototype/python/tests/test_tokenizer_validation.py — Coqui-compatible regression tests; does not replace real local Coqui/corpus execution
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
- VOICE/HINDI_FEMALE_MODEL_TRAINING.md — DEC-019 VITS baseline recipe, gated Rasa import and spoken-Hindi metadata normalization
- VOICE/PRIVATE_DATASET_PREPARATION.md — R5 phrase review, word alignment, rights and data sufficiency
- VOICE/ASSET-007_STATUS_RECONCILIATION.md — source permission/provenance note
- RESEARCH/ASSET007_TTS_EXECUTION_R5_DISPOSITION.md — private R5 execution archive status
- ../prototype/python/chitra_tts/rasa_dataset.py — fail-closed Rasa integrity validator
- ../prototype/python/scripts/import_rasa_hindi_female.py — authenticated local Rasa importer
- ../prototype/python/chitra_tts/training_text.py — spoken-Hindi transcript normalization before VITS metadata creation
- ../prototype/python/chitra_tts/language/hindi_inventory.py — Devanagari-only VITS character inventory
- ../prototype/python/scripts/train_hindi_female_vits.py — VITS scratch training entrypoint; not run
- ../prototype/python/training/README.md — isolated local training instructions
- ../prototype/python/chitra_tts/training_preflight.py — read-only host inventory
- ../prototype/python/requirements-training-tools.txt — minimal candidate-neutral preparation tools\n- ../prototype/python/requirements-training-audio.txt — optional SciPy/librosa stack\n- ../prototype/python/requirements-training-monitoring.txt — optional TensorBoard
- ../prototype/python/tests/test_training_preflight.py — parser tests for memory and NVIDIA inventory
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


## EthioDeploy status-only deployment
- ../deployment/ethiodeploy/README.md — deploy steps, resource limits and owner authorization boundary
- ../deployment/ethiodeploy/status_service.py — standard-library health/status service; no TTS or user-content routes
- ../prototype/python/tests/test_ethiodeploy_status_service.py — local status-service HTTP/security tests
- DECISIONS/DEC-021-ETHIODEPLOY-STATUS-ONLY.md — status-only cloud deployment decision; local/offline synthesis remains mandatory

## Conversation history and evidence archive
- CHAT_HISTORY/INDEX.md — chronological archive index and inclusion rules.
- CHAT_HISTORY/2026-12-26-TTS-CHAT-ARCHIVE.md — available TTS conversation summaries, IST timestamps, PowerShell setup/error/test evidence, consolidated owner requirements, decisions, research links, source-code map, current status and next-step plan.
- The archive is not a full account-wide ChatGPT export; exact timestamps absent from source metadata are marked unavailable. Private media, transcripts, credentials and weights are excluded.


## Current main additions — 2026-12-26

- deployment/ethiodeploy/README.md and status_service.py — status/health endpoints only; no text/audio or TTS.
- prototype/python/chitra_tts/local_io.py — exact transcript input and exclusive local file creation.
- prototype/python/chitra_tts/training_text.py — spoken-Hindi training transcript normalization.
- prototype/python/tests/test_ethiodeploy_status_service.py — local HTTP/security contract tests.
- docs/DECISIONS/DEC-021-ETHIODEPLOY-STATUS-ONLY.md — no-synthesis deployment boundary.
- Latest CI run #153: editable install, compile and 191/191 tests on Python 3.10 and Python 3.12.

 
## Current main additions — 2026-12-26
 
- deployment/ethiodeploy/README.md and status_service.py — status/health only; no text/audio or TTS.
- prototype/python/chitra_tts/local_io.py — exact transcript input and exclusive local WAV creation.
- prototype/python/chitra_tts/training_text.py — spoken-Hindi training transcript normalization.
- prototype/python/tests/test_ethiodeploy_status_service.py — local HTTP/security contract tests.
- docs/DECISIONS/DEC-021-ETHIODEPLOY-STATUS-ONLY.md — status-only deployment decision.
- Latest source CI run #153: editable package install, compile and 191 tests on Python 3.10 and Python 3.12.


- ASSET-007 R5 private archive preflight: docs/VOICE/PRIVATE_DATASET_PREPARATION.md — local ZIP/checksum/inventory/readiness validator and actual R5 blockers.

## Local training resume and Rasa baseline evaluation

- ../prototype/python/scripts/train_hindi_female_vits.py — local VITS-from-scratch trainer with dataset-fingerprint resume guard.
- ../prototype/python/tests/test_vits_training_script.py — deterministic dataset/run-resume contract tests; does not run Coqui or training.
- ../prototype/python/scripts/synthesize_rasa_baseline.py — separate local WAV evaluator for a completed Rasa run; explicitly not ASSET-007.
- ../prototype/python/tests/test_synthesize_rasa_baseline.py — synthetic-run and fake-synthesizer tests; no real model weights or speech quality claim.
- ../prototype/python/training/README.md — isolated environment, Rasa import, tokenizer preflight, training, resume and baseline listening commands.

## Team coordination and non-overlap
- TEAM_COORDINATION.md — three workstreams, task claim template, path ownership, handoff and evidence rules.
- REGISTRIES/DEVELOPMENT_TASK_OWNERSHIP.md — active and completed CHI task reservations.
- Shared GitHub communication thread: [issue #94](https://github.com/thevloger2024/CHITRA-TTS-MODEL/issues/94).
## Three-contributor coordination
- COORDINATION/README.md — mandatory claim-before-edit, one-path/one-owner and handoff rules.
- COORDINATION/CONTRIBUTOR_ROSTER.md — observed GitHub identities, declared coordinator role and self-registration template.
- COORDINATION/WORKSTREAM_BOARD.md — exclusive path claims, reserved branches, owner-only blockers and gated next work.
- GitHub issue [#92](https://github.com/thevloger2024/CHITRA-TTS-MODEL/issues/92) — shared communication and progress/handoff thread for all contributors.


## CHI-094 compute/data feasibility
- RESEARCH/COMPUTE_DATA_FEASIBILITY.md — architecture-neutral parameter/activation memory and PCM storage estimates; planning only.
- prototype/python/chitra_tts/training_budget.py — standard-library estimate functions.
- prototype/python/scripts/report_training_budget.py — numeric-input CLI; no dataset/hardware access or training.
- prototype/python/tests/test_training_budget.py — synthetic memory, capacity, PCM and no-overwrite CLI regressions.

## CHI-103 GPU provider decision
- RESEARCH/CHI-103-GPU-PROVIDER-DECISION.md — Kaggle-first / free-Colab-fallback recommendation for the bounded Rasa baseline smoke; official provider specifications, full-data size caveat, privacy gates and preflight checklist.


## Hindi female voice prompt handoff — CHI-132
- [Hindi Female Transcript Prompt Handoff](VOICE/HINDI_FEMALE_TRANSCRIPT_PROMPTS_HANDOFF.md) — 110 generic prompts across 11 batches, female-speaker grammar audit, strict 2–4-word rule for Batch 07 onward, recording guidance, progress distinction and Batch 12 continuation instructions. These are prompt texts, not verified audio labels or a completed dataset.
