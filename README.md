# MARK 39 — CHITRA TTS MODEL

An independent, local-first **Hindi-only** text-to-speech research and model-engineering project. CHITRA accepts Devanagari Hindi (hi-IN) only; English, Hinglish, Romanized Hindi and other languages are out of scope for the first model.

**Repository:** https://github.com/thevloger2024/CHITRA-TTS-MODEL  
**Snapshot:** 2026-12-26  
**Authoritative status:** [Current Project Status](docs/PROJECT_STATUS_2026-12-26.md)

## Current truthful status

- The active synthesis runtime is **NONE**. There is no trained checkpoint and no genuine CHITRA speech WAV has been generated.
- DEC-019 selects a local VITS-from-random-initialization training recipe for a Hindi-female-neutral baseline. This is a training recipe, not a trained model or deployable inference backend.
- The gated AI4Bharat Rasa Hindi female-neutral audio has not been imported. The owner must accept the access conditions in their own Hugging Face account and authenticate locally before import.
- A new fail-closed Rasa integrity validator now checks the pinned dataset revision/licence/filter summary, split metadata, Devanagari transcripts, safe WAV paths, mono PCM-16 format and audio SHA-256 before trainer initialization. CI uses temporary test WAV fixtures; no Rasa data was imported by those tests.
- The private R5 ASSET-007 package passed ZIP integrity and all 23 listed file checksums. Four VAD phrases have phrase-level review recorded; 101 word timestamps are estimates, not forced alignment. Its 34.29-second one-session pilot is not training-ready.
- The Rasa studio speaker is not ASSET-007. The first baseline will not be represented as an ASSET-007 voice match.
- Hindi normalization and G2P are text/IPA foundations only. G2P remains partial and needs native-speaker and held-out review.
- Natural voice rate/pitch/loudness/emotion/pauses/breath features are metadata contracts/plans only. Audible quality and natural breath/emotion output are not verified.
- The former AI4Bharat IndicF5 backend, downloader, integrity loader, Windows synthesis GUI and candidate-specific setup are retired. Maya 2 Native is research-only; no download or integration.
- Android remains planned: no Kotlin source, APK, emulator or POCO M6 5G inference evidence exists.
- Private recordings, transcripts, generated samples, embeddings, keys, credentials and model weights remain outside public Git.

## Start here

- [Project Rules](PROJECT_RULES.md)
- [Agent Instructions](AGENTS.md)
- [Current Project Status and Blockers](docs/PROJECT_STATUS_2026-12-26.md)
- [Project Plan](docs/MASTER_PLAN.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Natural Voice Features and Prosody](docs/NATURAL_VOICE_FEATURES.md)
- [Canonical Requirements Register](docs/REQUIREMENTS.md)
- [Roadmap](docs/ROADMAP.md)
- [Documentation Index](docs/INDEX.md)
- [Decision Index](docs/DECISIONS/DECISION_INDEX.md)
- [Model Registry](docs/REGISTRIES/MODEL_REGISTRY.md)
- [Hindi-only Language Frontend](docs/LANGUAGE_FRONTEND.md)
- [Hindi-female VITS Training Path](docs/VOICE/HINDI_FEMALE_MODEL_TRAINING.md)
- [Rasa Dataset Integrity Gate](prototype/python/chitra_tts/rasa_dataset.py)
- [Private Dataset Preparation and R5 Alignment Status](docs/VOICE/PRIVATE_DATASET_PREPARATION.md)
- [R5 TTS Execution Pack Disposition](docs/RESEARCH/ASSET007_TTS_EXECUTION_R5_DISPOSITION.md)
- [Training Infrastructure](docs/TRAINING_INFRASTRUCTURE.md)
- [Testing Runbook](docs/TESTING_RUNBOOK.md)
- [ASSET-007 Status Reconciliation](docs/VOICE/ASSET-007_STATUS_RECONCILIATION.md)
- [Frozen Hindi Evaluation Corpus](prototype/python/evaluation/hindi_baseline_corpus.json)
- [Python Prototype Guide](prototype/python/README.md)
- [Imported JARVIS TTS Research Snapshot](docs/RESEARCH/JARVIS_TTS_RESEARCH_2026/README.md)
- [Maya 2 Native Evaluation — Research Only](docs/RESEARCH/MAYA2_NATIVE_EVALUATION_2026-12-26.md)

## Active language and model scope

- **Input:** Hindi (India), hi-IN, Devanagari only.
- **First training milestone:** Hindi female neutral baseline, VITS from random initialization.
- **Training source:** gated AI4Bharat Rasa Hindi female-neutral subset; local access acceptance and authenticated import still pending.
- **ASSET-007:** separate future target-speaker adaptation; not the Rasa baseline speaker.
- English, Hinglish, Romanized Hindi and other languages are deferred. Earlier multilingual frontend experiments are historical, not active product scope.

## Development and release gates

The owner must accept the gated Rasa dataset conditions in their own Hugging Face account and authenticate locally using a private HF_TOKEN; never paste the token into chat or Git. After import, verify complete split counts, manifest integrity, sample checksums and license attribution. ASSET-007 still needs more clean recordings across multiple sessions, exact word-level transcript review, and a training/adaptation-specific rights review. The owner's actual training-PC hardware and CUDA compatibility must also be measured.

Do not report a model as complete until it produces genuine Hindi WAV audio offline, passes held-out evaluation and human listening, and clears identity/licence/privacy checks.

## Natural voice features

The current prosody module plans pause, intonation, emotion, rate, pitch, loudness and optional breath-placement metadata. It does not alter real audio or synthesize breath sounds. Actual audible controls and human-like quality can only be tested after a real local backend exists.

## Native Android direction

Training guide: docs/VOICE/HINDI_FEMALE_MODEL_TRAINING.md.


## Local Hindi voice-generation backend

CHITRA now includes an optional **local-only Coqui VITS adapter** for a future approved ASSET-007 Hindi checkpoint. It does not download a model, call a hosted TTS API or substitute another speaker. A real voice is produced only when an owner-approved ASSET-007 model pack, verified local permission declaration, checksum manifest and compatible local runtime are present. See [Local VITS backend](docs/VOICE/LOCAL_VITS_BACKEND.md).

The adapter is backend software, not a trained model. The available private pilot has only 34.29 seconds across four segments and unverified transcript drafts from one session; it is not training-ready. The separate gated Rasa baseline speaker is not ASSET-007. No target-speaker checkpoint or real CHITRA-generated sample currently exists.


### Local command-line entry point

After an approved ASSET-007 model pack is installed locally, the CLI can create a WAV using Devanagari text or a UTF-8 text file. It never overwrites an existing output and never uses a hosted TTS service. Usage and model requirements are documented in docs/VOICE/LOCAL_VITS_BACKEND.md.
- Native Kotlin + Jetpack Compose.
- Liquid Glass only.
- Local/offline model and audio path; no hosted speech runtime, Gemini runtime dependency, telemetry or online fallback.
- Android follows desktop model/training and inference acceptance; no app is claimed today.

## Local ASSET-007 VITS backend (software only)

A local Coqui TTS 0.22.0 VITS adapter is available behind CHITRA's inference engine. It accepts only a checksum-verified, Devanagari Hindi hi-IN model pack explicitly attested for ASSET-007. It never downloads a model or calls hosted inference. The adapter is not a trained checkpoint: real speech generation remains blocked until the owner provides the permitted ASSET-007 model and a compatible local runtime. See [Local VITS backend](docs/VOICE/LOCAL_VITS_BACKEND.md).


## EthioDeploy status-only deployment

A tiny Python-standard-library service is prepared for EthioDeploy at the repository root. It exposes only `/healthz` and `/v1/status`; it has no speech-generation, audio-upload, transcript or user-content endpoint, and it always reports synthesis unavailable. CHITRA's speech path remains local/offline. See [the deployment guide](deployment/ethiodeploy/README.md) and [DEC-021](docs/DECISIONS/DEC-021-ETHIODEPLOY-STATUS-ONLY.md). Connecting the owner's EthioDeploy account and creating the hosted project still require the owner to authorize GitHub access.
