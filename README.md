# MARK 39 — CHITRA TTS MODEL

Independent, local-first **Hindi-only Text-to-Speech** project. The active product contract accepts Devanagari Hindi (hi-IN) only. English, Hinglish, Romanized Hindi and other languages are deferred.

**Repository:** https://github.com/thevloger2024/CHITRA-TTS-MODEL  
**Snapshot:** 2026-12-26  
**Latest main/source commit:** `66f3126f98bfef346f8310c0d40fbbf12894285f` (PR #72 merged)  
**Latest source CI:** [run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755) — Python 3.10: **216/216 PASS**; Python 3.12: **216/216 PASS**. Editable install and compile passed.

**Latest Hindi text fixes:** PR #63 adds rupees/paise and leading-zero identifier pronunciation; PR #72 preserves one negative marker for high-precision negative INR values such as `₹-1.234` and `₹-0.005`. These are text-normalization changes, not acoustic-model improvements.

**Current runtime status:** no active synthesis runtime, trained checkpoint or genuine CHITRA-generated WAV. Software/contract tests do not establish audible speech quality or speaker identity.

## Current truthful status

- Hindi text normalization, diagnostic G2P, VoiceKit contracts, inference orchestration, prosody metadata, WAV diagnostics and private dataset helpers are implemented and covered by dependency-free tests.
**Audited source commit:** `4ba951647a40c58f7ea6243ebd4ecbe13fb435c7`  
## Current truthful status

- The active synthesis runtime is **NONE**. There is no trained checkpoint and no genuine CHITRA speech WAV has been generated.
- DEC-019 selects a local VITS-from-random-initialization training recipe for a Hindi-female-neutral baseline. This is a training recipe, not a trained model; a local Coqui VITS adapter now exists as software infrastructure, but the active synthesis runtime remains NONE until a permitted ASSET-007 model pack is supplied.
- The gated AI4Bharat Rasa Hindi female-neutral audio has not been imported. The owner must accept the access conditions in their own Hugging Face account and authenticate locally before import.
- A new fail-closed Rasa integrity validator now checks the pinned dataset revision/licence/filter summary, split metadata, Devanagari transcripts, safe WAV paths, mono PCM-16 format and audio SHA-256 before trainer initialization. CI uses temporary test WAV fixtures; no Rasa data was imported by those tests.
- The private R5 ASSET-007 package passed ZIP integrity and all 23 listed file checksums. Four VAD phrases have phrase-level review recorded; 101 word timestamps are estimates, not forced alignment. Its 34.29-second one-session pilot is not training-ready.
- The Rasa studio speaker is not ASSET-007. The first baseline will not be represented as an ASSET-007 voice match.
- Hindi normalization and G2P are text/IPA foundations only. G2P remains partial and needs native-speaker and held-out review.
- Natural voice rate/pitch/loudness/emotion/pauses/breath features are metadata contracts/plans only. Audible quality and natural breath/emotion output are not verified.
- The former AI4Bharat IndicF5 backend, downloader, integrity loader, Windows synthesis GUI and candidate-specific setup are retired. Maya 2 Native is research-only; no download or integration.
- Android remains planned: no Kotlin source, APK, emulator or POCO M6 5G inference evidence exists.
- Private recordings, transcripts, generated samples, embeddings, keys, credentials and model weights remain outside public Git.
- Hindi text normalization, spoken-Hindi training-text normalization, Devanagari training inventory, diagnostic G2P, VoiceKit contracts, inference orchestration, prosody metadata, WAV diagnostics and private dataset helpers are implemented and covered by dependency-free tests.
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
MARK 38 is VAANI S2S. MARK 39 is CHITRA TTS. Their source, datasets, voice recordings, transcripts, model weights, dependencies, runtime services, private assets and logs must remain separate.

## Conversation history and project archive

The dated CHITRA conversation/evidence archive is indexed in [docs/CHAT_HISTORY](docs/CHAT_HISTORY/INDEX.md). It consolidates the available 2026-12-26 chat summaries, terminal-log evidence, research pointers, decisions, source-code map and next steps. It is not a full account-wide chat export; unavailable timestamps are marked as such. Private voice recordings, exact private transcripts, credentials, embeddings and model weights are excluded.
