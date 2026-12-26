# MARK 39 — CHITRA TTS MODEL

Independent, local-first **Hindi-only Text-to-Speech** project. The active product contract accepts Devanagari Hindi (hi-IN) only. English, Hinglish, Romanized Hindi and other languages are deferred.

**Repository:** https://github.com/thevloger2024/CHITRA-TTS-MODEL  
**Snapshot:** 2026-12-26  
**Audited source commit:** `43355f65ac7599f9344353ea2009ab2893e6c93c`  
**Latest source CI:** GitHub Actions run #119 — Python 3.10: **168/168 PASS**; Python 3.12: **168/168 PASS**.

## Current truthful status

- Hindi text normalization, diagnostic G2P, VoiceKit contracts, inference orchestration, prosody metadata, WAV diagnostics and private dataset helpers are implemented and covered by dependency-free tests.
- The first baseline training recipe is Hindi-female-neutral VITS from random initialization using gated AI4Bharat Rasa Hindi female-neutral data. The importer and trainer exist; Rasa access has not been accepted/imported and no training job or checkpoint exists.
- A local Coqui TTS 0.22.0 VITS adapter, model-pack manifest creator and Hindi synthesis CLI now exist for a **separate ASSET-007 checkpoint**. They use local files only, enforce identity/config/permission declarations and verify SHA-256 manifests. This is adapter software, not a trained model.
- **No ASSET-007 checkpoint/model pack is present. No Coqui model has been loaded and no genuine CHITRA speech WAV has been generated.** Adapter tests use a fake synthesizer and test-only checkpoint bytes.
- The Rasa baseline speaker is not ASSET-007 and must never be passed off as the target voice.
- The private ASSET-007 R5 intake passed ZIP integrity and all 23 listed checksums. Four VAD phrases have phrase-level review recorded; 101 word timestamps remain estimated/not-for-training. The one-session, 34.29-second speech-window pilot is not training-ready.
- Permission recorded for the R5 intake is user-attested only. Software flags and an evidence hash do not independently verify consent, legal rights or speaker identity.
- Rate/pause/loudness support is implemented in the optional VITS adapter; pitch shift, non-neutral emotion, breathing audio and streaming are explicitly unsupported and rejected.
- Android remains planned: no Kotlin app, APK, emulator or POCO M6 5G offline inference evidence exists.
- Private recordings, exact transcripts, credentials, embeddings, checkpoints and generated private speech remain outside public Git.

## Start here

- [Project rules](PROJECT_RULES.md) · [Agent instructions](AGENTS.md)
- [Current project status](docs/PROJECT_STATUS_2026-12-26.md)
- [Master plan](docs/MASTER_PLAN.md) · [Roadmap](docs/ROADMAP.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Canonical requirements register](docs/REQUIREMENTS.md)
- [Documentation index](docs/INDEX.md)
- [Decision index](docs/DECISIONS/DECISION_INDEX.md)
- [Model registry](docs/REGISTRIES/MODEL_REGISTRY.md)
- [Hindi-only frontend](docs/LANGUAGE_FRONTEND.md)
- [Natural voice/prosody features](docs/NATURAL_VOICE_FEATURES.md)
- [Rasa VITS training path](docs/VOICE/HINDI_FEMALE_MODEL_TRAINING.md)
- [Private ASSET-007 dataset and alignment status](docs/VOICE/PRIVATE_DATASET_PREPARATION.md)
- [Local ASSET-007 VITS adapter and CLI](docs/VOICE/LOCAL_VITS_BACKEND.md)
- [Training infrastructure and owner-PC preflight](docs/TRAINING_INFRASTRUCTURE.md)
- [Testing runbook](docs/TESTING_RUNBOOK.md)
- [R5 archive disposition](docs/RESEARCH/ASSET007_TTS_EXECUTION_R5_DISPOSITION.md)

## Training and inference are separate

**Rasa baseline:** gated AI4Bharat Rasa Hindi-female-neutral corpus, imported only after the owner accepts the dataset terms locally. Its VITS-from-scratch trainer is not run. The resulting Rasa speaker is not ASSET-007.

**ASSET-007 target voice:** the optional local adapter accepts only a separate ASSET-007 model pack. The current private pilot needs exact word-level alignment, additional multi-session recordings, and specific training/adaptation rights review. No ASSET-007 adaptation/training checkpoint exists.

## Owner-PC and dependency gates

The latest recorded host preflight reports Windows 11, Python 3.12.10 in `.venv-training`, 12 logical CPU cores, 31.59 GiB RAM, 169.99 GiB free storage, no NVIDIA GPU/`nvidia-smi`, no PyTorch in the current tools environment and no CUDA. Coqui TTS 0.22.0 requires a separate Python 3.10/3.11 environment. Windows installation and CPU training have not been verified or benchmarked.

The owner must accept Rasa's gated terms in their own Hugging Face account and configure `HF_TOKEN` locally; never paste a token into chat or Git.

## Natural voice and Android

The prosody planner provides metadata for pauses, intonation, rate, pitch, loudness, emotion and optional breath placement. It is not proof of audible control. The local VITS adapter currently rejects pitch changes, non-neutral emotion, breathing synthesis and stream requests rather than claiming unsupported behavior.

The Android target is native Kotlin + Jetpack Compose with Liquid Glass only, after desktop training/inference passes. Do not create fake Generate output or use Android system TTS as a fallback.

## Project separation

MARK 38 is VAANI S2S. MARK 39 is CHITRA TTS. Their source, datasets, voice recordings, transcripts, model weights, dependencies, runtime services, private assets and logs must remain separate.

## EthioDeploy status-only deployment

A tiny Python-standard-library service is prepared for EthioDeploy at the repository root. It exposes only `/healthz` and `/v1/status`; it has no speech-generation, audio-upload, transcript or user-content endpoint, and it always reports synthesis unavailable. CHITRA's speech path remains local/offline. See [the deployment guide](deployment/ethiodeploy/README.md) and [DEC-021](docs/DECISIONS/DEC-021-ETHIODEPLOY-STATUS-ONLY.md). Connecting the owner's EthioDeploy account and creating the hosted project still require the owner to authorize GitHub access.
