# MARK 39 — CHITRA TTS MODEL

Independent, local-first **Hindi-only Text-to-Speech** project. The product contract accepts Devanagari Hindi (`hi-IN`) only. English, Hinglish, Romanized Hindi and other languages are deferred.

**Repository:** https://github.com/thevloger2024/CHITRA-TTS-MODEL  
**Main at this task branch base:** `465cf6bd09f07970f2609044de61a9c4a5b5ef57`.  
**Latest merged source baseline:** PR #77 merge `b49141f38affafb10651197fc5977f928a6d3b4a`; GitHub Actions run [#170](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51982173699) passed editable package install, compile and 224 dependency-free tests on Python 3.10 and 3.12. This follow-up adds fail-closed R5 archive checks and synthetic tests; its CI is pending.

## Current model status

- Hindi-only text normalization, diagnostic G2P, VoiceKit request preparation, inference orchestration, WAV validation, prosody metadata, private-data helpers, Rasa integrity validation, VITS training recipe and local Coqui VITS adapter/CLI software exist in source.
- INR normalization covers rupees/paise, preserves high decimal precision, retains leading zeroes in numeric identifiers and emits exactly one negative marker for negative high-precision INR.
- CHI-079 Coqui 0.22.0 tokenizer preflight checks OOV, exact Hindi vocabulary, special/blank symbols and token-ID bounds before VITS construction. Its CI uses a fake tokenizer; real Coqui/corpus validation remains an owner-environment task.
- **No loaded synthesis runtime, trained checkpoint or genuine CHITRA Hindi WAV exists.** Coqui VITS adapter is complete-WAV only; streaming, pitch changes, non-neutral emotion and breath synthesis are unsupported.
- Rasa baseline import is gated by the owner's Hugging Face terms acceptance and local authentication; no Rasa audio has been imported and VITS training has not run. The Rasa speaker is not ASSET-007.
- ASSET-007 R5 has one source recording and 34.29 seconds of VAD speech. Four phrase reviews exist; 101 word timestamps are estimates with zero verified boundaries, four transcript disagreement rows remain, and 13 Latin tokens conflict with the Hindi-only trainer. Permission is user-attested only, without signed consent or independent identity/rights verification.
- The Library ZIP's initial audit found CRC PASS and 23/23 SHA entries PASS, but its dataset manifest inventory fails: 28 declared paths, 22 data files, 15 missing, 9 unlisted, one size/hash mismatch. Four VAD WAVs pass technical format checks. Train/validation/test remain quarantined.
- The R5 preflight tool inspects ZIPs in place, does not extract/upload, and reports aggregate counts/blocker IDs only. Every report sets `training_authorized=false` and `rights_human_review_required=true`; a mechanical pass is not authority to train.
- The last owner-PC report showed Windows 11, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM, no NVIDIA GPU/`nvidia-smi`, and no PyTorch/CUDA in the tools environment. Coqui 0.22.0 needs a separate Python 3.10/3.11 environment; native Windows install and CPU training are unverified.
- Android remains planned: no Kotlin app, APK, emulator or POCO M6 5G inference evidence exists. Private recordings, transcripts, embeddings, credentials, checkpoints and generated voice samples stay outside public Git.

## Current truthful status

- Hindi-only text normalization, diagnostic G2P, VoiceKit request preparation, inference orchestration, WAV validation, prosody metadata, private-data helpers, Rasa integrity validation and the local Coqui VITS adapter/CLI exist in source.
- INR amounts with up to two decimals are normalized to rupees/paise; greater-than-two-decimal precision is spoken digit-by-digit without rounding. Negative INR values retain exactly one negative marker. Standalone zero-padded identifiers preserve every digit; ordinary quantities, dates and times use natural Hindi number wording.
- CHI-079 Coqui TTS 0.22.0 tokenizer preflight is merged. It checks OOV characters, exact Hindi vocabulary, special/blank tokens, token-ID bounds, train/validation/test text and fixed prompts before VITS construction. The tokenizer's transcript-printing diagnostics are suppressed.
- **No loaded synthesis runtime, trained checkpoint or genuine CHITRA Hindi WAV exists.** CI uses fake tokenizer/synthesizer fixtures; it does not install Coqui, import the gated corpus, train a model or establish voice quality.
- DEC-019's Hindi-female-neutral VITS baseline uses gated AI4Bharat Rasa data. The owner must accept the dataset conditions in their own Hugging Face account and authenticate locally before import. Rasa's speaker is not ASSET-007.
- The private ASSET-007 R5 pilot contains 34.29 seconds of VAD speech from one session. Four phrases have phrase-level review, but 101 word timestamps are estimates/not-for-training; this is not training-ready data. Permission is user-attested only, not independent rights or identity verification.
- The owner-PC report showed Windows 11, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM, no NVIDIA GPU/`nvidia-smi`, and no PyTorch/CUDA in the tools environment. Coqui 0.22.0 requires a separate Python 3.10/3.11 environment; native Windows installation and CPU training have not been verified.
- Android remains planned: no Kotlin app, APK, emulator or POCO M6 5G inference evidence exists. The Coqui adapter is complete-WAV only; pitch change, non-neutral emotion, breath synthesis and streaming are unsupported and rejected.
- Private recordings, transcripts, embeddings, credentials, checkpoints and generated voice samples remain outside public Git.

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

- [ASSET-007 R5 ZIP preflight](prototype/python/scripts/validate_asset007_r5_archive.py) — inspect the private package in place; no extraction/upload; sanitized aggregate report only; never authorizes training.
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


## ASSET-007 private dataset audit

CHITRA includes a local-only R5 archive preflight. It checks ZIP CRC, SHA-256 checksums, declared file inventory, WAV format and training-readiness gates without extracting or uploading private files. The current R5 archive is checksum-valid but has an inconsistent file inventory and remains training-blocked; see docs/VOICE/PRIVATE_DATASET_PREPARATION.md. This tool does not perform ASR/forced alignment, grant speaker rights, import data or train a model.


## Latest R5 preflight verification

PR #77 is merged. Main CI run #170 passed package installation, compilation and 224/224 tests on Python 3.10 and Python 3.12. The private R5 archive preflight still reports BLOCKED because its file inventory, verified word alignment, rights evidence, Hindi-only transcript and session-disjoint data gates have not passed. See docs/VOICE/PRIVATE_DATASET_PREPARATION.md.
