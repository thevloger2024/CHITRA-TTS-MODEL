# MARK 39 — CHITRA TTS MODEL

An independent, local-first **Hindi-only** text-to-speech research and model-engineering project. CHITRA accepts Devanagari Hindi text only; English, Hinglish and Romanized Hindi are out of scope.

**Repository:** https://github.com/thevloger2024/CHITRA-TTS-MODEL  
**Upstream research provenance:** MARK 37 — JARVIS, `docs/TTS_RESEARCH_2026`  
**Snapshot:** 2026-12-26

## Current truthful status

- CHITRA has **no active TTS model candidate or synthesis backend**.
- The former AI4Bharat IndicF5 prototype/backend, model downloader, model-integrity loader, Windows synthesis GUI and candidate-specific setup flow have been removed from the active project at the owner's request.
- No replacement model has been selected. Do not automatically substitute another model, voice, operating-system TTS service or hosted API.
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
- [Requirements](docs/REQUIREMENTS.md)
- [Roadmap](docs/ROADMAP.md)
- [Documentation index](docs/INDEX.md)
- [Model registry](docs/REGISTRIES/MODEL_REGISTRY.md)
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
