# MARK 39 — CHITRA TTS MODEL

An independent, local-first **Hindi-only** text-to-speech research and model-engineering project. CHITRA accepts Devanagari Hindi text only; English, Hinglish and Romanized Hindi are out of scope.

**Repository:** https://github.com/thevloger2024/CHITRA-TTS-MODEL  
**Upstream research provenance:** MARK 37 — JARVIS, `docs/TTS_RESEARCH_2026`  
**Snapshot:** 2026-12-26

## Current truthful status

- CHITRA has **no trained checkpoint or active synthesis backend yet**. DEC-019 selects a Hindi-female VITS training path from random initialization; dataset import and training remain pending.
- The former AI4Bharat IndicF5 prototype/backend, model downloader, model-integrity loader, Windows synthesis GUI and candidate-specific setup flow have been removed from the active project at the owner's request.
- VITS is selected as the first local training architecture. It is not an active inference backend, and no checkpoint exists. Do not substitute another model, voice, operating-system TTS service or hosted API.
- The project retains dependency-free TTS contracts and the fail-closed `VoiceKit`, a frozen 12-case Hindi text corpus, local reference-audio preparation, WAV diagnostics and a generic evaluation runner. The evaluation runner has only been exercised with fake test backends; it is not a real synthesizer.
- No CHITRA model has been trained or fine-tuned. No real CHITRA/ASSET-007 synthesis, speaker-similarity result, Android inference or release is verified.
- The prior IndicF5 reassessment and imported JARVIS research are retained as **historical research/provenance only**. They are not current implementation instructions or model approval.
- Hindi is the initial research/evaluation scope; language support is not claimed as working synthesis.
- Private voice recordings, exact private transcripts, generated voice samples, embeddings, unlock keys, credentials and model weights do not belong in this public repository.

## Non-negotiable engineering rules

1. Runtime synthesis, once a future backend is approved, must be local/offline. No hosted TTS API, cloud inference, telemetry or silent cloud fallback.
2. No model candidate or backend may be added without a separate, documented, owner-approved decision and rights/licence review.
3. IndicF5 is retired from active CHITRA use. Do not restore its adapter, downloader, runtime dependencies or Android integration.
4. Do not silently substitute Android system TTS, another speaker, Piper, Indic-Speak or any other model/voice.
5. Keep the original reference immutable. Work only with separately verified local copies.
6. A speaker-reference recording is not a trained TTS model. Reference conditioning, adaptation/fine-tuning and training from scratch are separate processes.
7. Preserve completed work and history. Update plans, registries, tests, tree, changelog, audit and Git sync history for every meaningful change.
8. CI contract tests, fake-backend tests and model cards are not evidence of real speech synthesis or speaker similarity.

## Start here

- [Project rules](PROJECT_RULES.md)
- [Agent instructions](AGENTS.md)
- [Project plan](docs/MASTER_PLAN.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Natural voice features and prosody](docs/NATURAL_VOICE_FEATURES.md)
- [Requirements](docs/REQUIREMENTS.md)
- [Roadmap](docs/ROADMAP.md)
- [Documentation index](docs/INDEX.md)
- [Model registry](docs/REGISTRIES/MODEL_REGISTRY.md)
- [Maya 2 Native evaluation — DEC-018, research-only; no integration/download](docs/RESEARCH/MAYA2_NATIVE_EVALUATION_2026-12-26.md)
- [Historical model-candidate reassessment — archived](docs/RESEARCH/CURRENT_MODEL_REASSESSMENT_2026-12-26.md)
- [Frozen Hindi evaluation corpus](prototype/python/evaluation/hindi_baseline_corpus.json)
- [Imported JARVIS research snapshot](docs/RESEARCH/JARVIS_TTS_RESEARCH_2026/README.md)
- [ASSET-007 status reconciliation](docs/VOICE/ASSET-007_STATUS_RECONCILIATION.md)
- [Local reference-audio preparation guide](docs/WINDOWS_TESTER_QUICKSTART.md)
- [Current contract/helper testing runbook](docs/TESTING_RUNBOOK.md)
- [Private listening-review template for future approved synthesis](docs/TESTING_LISTENING_REVIEW_TEMPLATE.md)
- [Python contracts and utility guide](prototype/python/README.md)

## Development principle

Build and verify one small foundation at a time. Keep the provider contract independent of any specific model. The next model-selection milestone is blocked until a separate owner-approved candidate decision records technical fit, source/code/data/model licences, speaker rights, offline feasibility, resource requirements and acceptance tests. No downloads or inference should be started before that decision.

## Native Android direction

- The native Android tester remains a future delivery surface, not a model substitute.
- The approved visual direction remains Liquid Glass only, using Kotlin + Jetpack Compose.
- Do not implement or advertise speech generation until an approved local backend is integrated and verified.
- Google AI Studio may be used as a code-generation/build environment only; it must not introduce a hosted speech runtime.

## Hindi-only pipeline — 2026-12-26

- CHITRA's active text contract is now hi-IN only. English, mixed Latin/Devanagari and Romanized Hindi inputs are rejected.
- The Hindi normalizer, Devanagari pronunciation layer and PreparedHindiRequest are connected to VoiceKit. Every future backend receives normalized Hindi text plus a word-level Hindi phoneme sequence.
- IPA/G2P remains partial and provisional; dictionary coverage, medial schwa deletion and native-speaker phonetics review are still required.
- The owner-approved direction is an in-house monolingual Hindi model. No third-party checkpoint, multilingual model, TTS runtime, hosted API or substitute voice has been added.
- No active acoustic model/vocoder, trained weights, real inference or training run exists. Dataset sufficiency and ASSET-007 training-use rights remain separate gates.
- See docs/HINDI_ONLY_TTS_BLUEPRINT.md and docs/LANGUAGE_FRONTEND.md.
## Private voice dataset preparation — 2026-12-26

- Added a local-only dataset preparation utility for VAD audio segments. It creates mono 24 kHz PCM-16 WAV clips, a JSONL manifest and a blank transcript template.
- The first private pilot contains four VAD windows totaling 34.29 seconds. Sample audio, cleaned master, transcript template and per-file hashes remain on the owner's machine and are not stored in Git.
- Exact transcript annotation is pending. VAD windows are not sentence-aligned utterances, and the pilot is not training-ready.
- No ASR model, training/fine-tuning, speaker embedding, TTS backend or replacement model was added. CHITRA's existing model-selection and speaker-rights gates remain in force.
- See [Private Voice Dataset Preparation](docs/VOICE/PRIVATE_DATASET_PREPARATION.md).

## Transcript and training readiness reassessment — 2026-12-26

A provisional Hindi/Hinglish text draft from wording previously supplied by the owner has been attached locally to the four VAD clips. It remains **unverified**: the text has not been independently acoustically checked or forced-aligned to the clips. It is retained as `transcript_draft`, never as a training label. The current pilot still has only 34.29 seconds from one session, four coarse VAD windows, no session-aware split and no active approved model candidate. Training readiness remains BLOCKED and no training run has been started. See [private dataset preparation](docs/VOICE/PRIVATE_DATASET_PREPARATION.md).


## Language frontend v2 — partial multilingual foundation

- Hindi G2P now has additional curated schwa, conjunct, nukta and nasalization regression cases.
- Romanized-Hindi conversion has a common-word map and a conservative fallback; ambiguous tokens are preserved and reported.
- Starter Marathi, Bengali and Tamil pronunciation packs and English starter routing are available as **partial text/IPA utilities only**.
- These packs are not complete pronunciation systems and do not provide speech synthesis. Native-speaker review and held-out language-specific evaluation remain pending.
- IPA remains diagnostic metadata and is not sent to a TTS backend.
## Language frontend status — Hindi only

- **Active language: Hindi (India), hi-IN, Devanagari input.**
- Hindi normalization covers common numbers, dates, times, currency, symbols and punctuation. Hindi G2P uses curated word entries plus conservative grapheme rules and explicit uncertainty warnings.
- Romanized Hindi, Hinglish, English, Marathi, Bengali and Tamil are deferred. The previous English dictionary was limited and Romanized-Hindi fallback was approximate, so these optional packs are not claimed as reliable.
- A fresh Python 3.10/3.12 CI run is required for the Hindi-only source. Earlier multilingual v2 CI does not validate this scope change.
- The frontend returns normalized text and diagnostic IPA only. No TTS backend is selected and no speech audio is synthesized.
- Details: [Hindi Language Frontend](docs/LANGUAGE_FRONTEND.md).

## Training host preflight

- A read-only preflight inventories Python, CPU, RAM, workspace storage, NVIDIA GPU and PyTorch/CUDA visibility.
- Optional audio/data tools are isolated in `requirements-training-tools.txt`; the base CHITRA package remains dependency-free.
- No PyTorch/CUDA runtime has been pinned or installed by this change. No model candidate, training loop or training run is active.
- See [Language Frontend](docs/LANGUAGE_FRONTEND.md) and [Training Infrastructure](docs/TRAINING_INFRASTRUCTURE.md).

## Private dataset v0.4 correction (local-only)

The local owner-controlled pilot package was corrected to align its four provisional text drafts with the existing R4 phrase-level VAD mapping. All four remain unverified (`verified=false`; manifest `text=null`), word-level timestamps are not present, the split remains unassigned, and training remains blocked. The corrected archive is a private local artifact and is deliberately not stored in this public repository.


## Hindi-female first model milestone — 2026-12-26

The owner approved one first milestone: Hindi-only female neutral speech. A reproducible local VITS-from-random-initialization path now exists under prototype/python/training. Its initial public corpus is AI4Bharat Rasa Hindi, filtered to female + neutral rows only, CC-BY-4.0. The Hugging Face dataset is gated: the owner must accept its conditions and authenticate locally before audio import. The trainer refuses partial data and never consumes the held-out test split.

The Rasa studio speaker is different from ASSET-007. This first checkpoint, when trained, is a Hindi-female baseline, not an ASSET-007 voice match. The owner's approximately 36.6-second ASSET-007 clip remains private and is insufficient for scratch training; target-speaker adaptation is a separate later stage requiring more verified same-speaker audio. See docs/VOICE/HINDI_FEMALE_MODEL_TRAINING.md.

Training guide: docs/VOICE/HINDI_FEMALE_MODEL_TRAINING.md.


## Local Hindi voice-generation backend

CHITRA now includes an optional **local-only Coqui VITS adapter** for a future approved ASSET-007 Hindi checkpoint. It does not download a model, call a hosted TTS API or substitute another speaker. A real voice is produced only when an owner-approved ASSET-007 model pack, verified local permission declaration, checksum manifest and compatible local runtime are present. See [Local VITS backend](docs/VOICE/LOCAL_VITS_BACKEND.md).

The adapter is backend software, not a trained model. The available private pilot has only 34.29 seconds across four segments and unverified transcript drafts from one session; it is not training-ready. The separate gated Rasa baseline speaker is not ASSET-007. No target-speaker checkpoint or real CHITRA-generated sample currently exists.


### Local command-line entry point

After an approved ASSET-007 model pack is installed locally, the CLI can create a WAV using Devanagari text or a UTF-8 text file. It never overwrites an existing output and never uses a hosted TTS service. Usage and model requirements are documented in docs/VOICE/LOCAL_VITS_BACKEND.md.
