# MARK 39 — CHITRA TTS MODEL

Independent, local-first **Hindi-only Text-to-Speech** project. The active product contract accepts Devanagari Hindi (`hi-IN`) only. English, Hinglish, Romanized Hindi and other languages are deferred.

**Repository:** https://github.com/thevloger2024/CHITRA-TTS-MODEL  
**Current main:** `172fe13ea4c3af66037801ce1a0066ba18de3691`  
**Latest source CI:** [run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755), testing source commit `66f3126f98bfef346f8310c0d40fbbf12894285f` — Python 3.10: **216/216 PASS**; Python 3.12: **216/216 PASS**; editable package installation and compile passed. The current main commit after that source validation contains documentation-only PR #75.

## Current truthful status

- Hindi-only text normalization, diagnostic G2P, VoiceKit request preparation, inference orchestration, WAV validation, prosody metadata, private-data helpers, Rasa integrity validation, a VITS baseline training recipe and local Coqui VITS adapter/CLI software exist in source.
- Hindi normalization covers INR rupees/paise, preserves every digit in standalone zero-padded identifiers, retains extended decimal precision without rounding, and emits exactly one negative marker for negative INR amounts. Regression tests cover `₹-1.234` and `₹-0.005`.
- CHI-079 Coqui TTS 0.22.0 tokenizer preflight is merged. It checks OOV characters, exact Hindi vocabulary, special/blank tokens, token-ID bounds, train/validation/test text and fixed prompts before VITS construction. Coqui's transcript-printing diagnostics are suppressed.
- **There is no loaded synthesis runtime, trained checkpoint or genuine CHITRA Hindi WAV.** CI uses fake tokenizer/synthesizer fixtures; it does not install Coqui, import the gated corpus, train a model or establish audible quality or speaker identity.
- DEC-019's Hindi-female-neutral VITS baseline uses gated AI4Bharat Rasa data. The owner must accept dataset conditions in their own Hugging Face account and authenticate locally before import. The Rasa speaker is not ASSET-007.
**Current main:** `93a886b750fd1a38ee825a5b397be1ade4563f58`  
**Latest source CI:** [run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755) — Python 3.10: **216/216 PASS**; Python 3.12: **216/216 PASS**; editable package installation and compile passed.

## Current truthful status

- Hindi-only text normalization, diagnostic G2P, VoiceKit request preparation, inference orchestration, WAV validation, prosody metadata, private-data helpers, Rasa integrity validation, a VITS baseline training recipe, and local Coqui VITS adapter/CLI software exist in source.
- Hindi text normalization covers INR rupees/paise, preserves every digit in standalone zero-padded identifiers, retains more-than-two-digit decimal precision without rounding, and reads negative INR values with exactly one negative marker. Tests include `₹-1.234` and `₹-0.005`.
- CHI-079 Coqui TTS 0.22.0 tokenizer preflight is merged. It checks OOV characters, exact Hindi vocabulary, special/blank tokens, token-ID bounds, train/validation/test text and fixed prompts before VITS construction. Coqui transcript-printing diagnostics are suppressed.
- **There is no loaded synthesis runtime, trained checkpoint or genuine CHITRA Hindi WAV.** CI uses fake tokenizer/synthesizer fixtures; it does not install Coqui, import the gated corpus, train a model or establish audible quality or speaker identity.
- DEC-019's Hindi-female-neutral VITS baseline uses gated AI4Bharat Rasa data. The owner must accept dataset conditions in their own Hugging Face account and authenticate locally before import. The Rasa speaker is not ASSET-007.
**Current main documentation commit:** `93a886b750fd1a38ee825a5b397be1ade4563f58` (PR #74 docs sync).  
**Latest source commit:** `66f3126f98bfef346f8310c0d40fbbf12894285f` (PR #72 merged).  
**Latest source CI:** [run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755) — Python 3.10: **216/216 PASS**; Python 3.12: **216/216 PASS**. Both jobs completed successfully.  
**Latest merged Hindi text fixes:** PR #63 (rupees/paise, leading-zero IDs, padded dates/times) and PR #72 (single negative marker for high-precision negative INR decimals).
**Snapshot:** 2026-12-26  
**Latest main commit:** `93a886b750fd1a38ee825a5b397be1ade4563f58` (documentation snapshot after PR #74).  
**Latest source CI:** [run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755) on source commit `66f3126f98bfef346f8310c0d40fbbf12894285f` — Python 3.10: **216/216 PASS**; Python 3.12: **216/216 PASS**.
**Snapshot:** 2026-12-26  
**Main baseline audited for this docs sync:** `172fe13ea4c3af66037801ce1a0066ba18de3691` (after PR #75).  
**Latest source commit:** `66f3126f98bfef346f8310c0d40fbbf12894285f` (PR #72 merged).  
**Latest source CI:** [run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755) — Python 3.10: **216/216 PASS**; Python 3.12: **216/216 PASS**.  
**Hindi text fixes:** PR #63 / CHI-080 (rupees/paise, leading-zero identifiers, date/time) and PR #72 / CHI-081 (one negative marker for high-precision negative INR).

**Current runtime status:** no active synthesis runtime, trained checkpoint or genuine CHITRA-generated WAV. Software/contract tests do not establish audible speech quality or speaker identity.

## Current truthful status

- Hindi-only text normalization, diagnostic G2P, VoiceKit request preparation, inference orchestration, WAV validation, prosody metadata, private-data helpers, Rasa integrity validation and the local Coqui VITS adapter/CLI exist in source.
- INR amounts with up to two decimals are normalized to rupees/paise; greater-than-two-decimal precision is spoken digit-by-digit without rounding. Negative INR values retain exactly one negative marker. Standalone zero-padded identifiers preserve every digit; ordinary quantities, dates and times use natural Hindi number wording.
- CHI-079 Coqui TTS 0.22.0 tokenizer preflight is merged. It checks OOV characters, exact Hindi vocabulary, special/blank tokens, token-ID bounds, train/validation/test text and fixed prompts before VITS construction. The tokenizer's transcript-printing diagnostics are suppressed.
- **No loaded synthesis runtime, trained checkpoint or genuine CHITRA Hindi WAV exists.** CI uses fake tokenizer/synthesizer fixtures; it does not install Coqui, import the gated corpus, train a model or establish voice quality.
- DEC-019's Hindi-female-neutral VITS baseline uses gated AI4Bharat Rasa data. The owner must accept the dataset conditions in their own Hugging Face account and authenticate locally before import. Rasa's speaker is not ASSET-007.
- The private ASSET-007 R5 pilot contains 34.29 seconds of VAD speech from one session. Four phrases have phrase-level review, but 101 word timestamps are estimates/not-for-training; this is not training-ready data. Permission is user-attested only, not independent rights or identity verification.
- The last owner-PC report showed Windows 11, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM, no NVIDIA GPU/`nvidia-smi`, and no PyTorch/CUDA in the tools environment. Coqui 0.22.0 requires a separate Python 3.10/3.11 environment; native Windows installation and CPU training have not been verified.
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
- [Local ASSET-007 VITS adapter and CLI](docs/VOICE/LOCAL_VITS_BACKEND.md)
- [Training infrastructure and owner-PC preflight](docs/TRAINING_INFRASTRUCTURE.md)
- [Testing runbook](docs/TESTING_RUNBOOK.md)
- [R5 archive disposition](docs/RESEARCH/ASSET007_TTS_EXECUTION_R5_DISPOSITION.md)

## Training and inference are separate

**Rasa baseline:** gated AI4Bharat Rasa Hindi-female-neutral corpus. Import only after the owner accepts the dataset terms locally and completes source/licence/transcript checks. The VITS-from-scratch trainer has not run. The Rasa speaker is not ASSET-007.

**ASSET-007 target voice:** the optional local adapter accepts only a separate permission-cleared ASSET-007 model pack. The current private pilot needs exact word-level alignment, additional multi-session recordings and purpose-specific training/adaptation rights review. No ASSET-007 adaptation checkpoint exists.

## Local validation gate

After accepting Rasa's gated terms and importing the dataset privately, run the real tokenizer preflight in a separate Python 3.10/3.11 environment with pinned `TTS==0.22.0`:

~~~powershell
.\.venv-vits\Scripts\python.exe scripts\train_hindi_female_vits.py --dataset-dir private_voice\rasa_hindi_female --validate-tokenizer-only
~~~

This validates the real local Coqui tokenizer and local train/validation/test metadata; it does not start training. CI's fake-tokenizer tests are not a substitute for this owner-environment check. Keep `HF_TOKEN` local; never paste it into chat or Git.

The latest recorded owner-PC inventory showed no NVIDIA GPU/CUDA and no PyTorch in the tools environment. CPU training is unbenchmarked.

## Local validation and training gates

After accepting Rasa's gated terms and importing the dataset privately, run the real tokenizer preflight in a separate Python 3.10/3.11 environment with pinned `TTS==0.22.0`:

~~~powershell
.\.venv-vits\Scripts\python.exe scripts\train_hindi_female_vits.py --dataset-dir private_voice\rasa_hindi_female --validate-tokenizer-only
~~~

This validates the real local Coqui tokenizer and local train/validation/test metadata; it does not start training. CI's fake-tokenizer tests are not a substitute for this owner-environment check. Keep `HF_TOKEN` local; never paste it into chat or Git.

The latest recorded owner-PC inventory showed no NVIDIA GPU/CUDA and no PyTorch in the tools environment. CPU training is unbenchmarked and must not be represented as production-ready.

## Natural voice and Android

The prosody planner provides metadata for pauses, intonation, rate, pitch, loudness, emotion and optional breath placement; it is not proof of audible control. The Coqui VITS adapter currently rejects pitch changes, non-neutral emotion, breathing synthesis and stream requests.

The Android target is native Kotlin + Jetpack Compose with Liquid Glass only, after desktop training/inference passes. Do not create fake Generate output or use Android system TTS/cloud fallback.

## Project separation

MARK 38 is VAANI S2S. MARK 39 is CHITRA TTS. Their source, datasets, voice recordings, transcripts, model weights, dependencies, runtime services, private assets and logs must remain separate.

## EthioDeploy status-only deployment

The repository includes a Python-standard-library status service exposing only `/healthz` and `/v1/status`. It has no speech-generation, audio-upload, transcript or user-content endpoint and always reports synthesis unavailable. Connecting the owner's EthioDeploy account and creating the hosted project still require owner authorization. See [the deployment guide](deployment/ethiodeploy/README.md) and [DEC-021](docs/DECISIONS/DEC-021-ETHIODEPLOY-STATUS-ONLY.md).

## Conversation archive

The available CHITRA TTS conversation/evidence archive is indexed in [docs/CHAT_HISTORY](docs/CHAT_HISTORY/INDEX.md). It is not a full account-wide export; unavailable timestamps are marked as such. Private voice recordings, exact private transcripts, credentials, embeddings and model weights are excluded.

## Conversation archive

The available CHITRA TTS conversation/evidence archive is indexed in [docs/CHAT_HISTORY](docs/CHAT_HISTORY/INDEX.md). It is not a full account-wide export; unavailable timestamps are marked as such. Private voice recordings, exact private transcripts, credentials, embeddings and model weights are excluded.
The dated CHITRA conversation/evidence archive is indexed in [docs/CHAT_HISTORY](docs/CHAT_HISTORY/INDEX.md). It consolidates the available 2026-12-26 chat summaries, terminal-log evidence, research pointers, decisions, source-code map and next steps. It is not a full account-wide chat export; unavailable timestamps are marked as such. Private voice recordings, exact private transcripts, credentials, embeddings and model weights are excluded.


## ASSET-007 private dataset audit

CHITRA includes a local-only R5 archive preflight. It checks ZIP CRC, SHA-256 checksums, declared file inventory, WAV format and training-readiness gates without extracting or uploading private files. The current R5 archive is checksum-valid but has an inconsistent file inventory and remains training-blocked; see docs/VOICE/PRIVATE_DATASET_PREPARATION.md. This tool does not perform ASR/forced alignment, grant speaker rights, import data or train a model.


## Latest R5 preflight verification

PR #77 is merged. Main CI run #170 passed package installation, compilation and 224/224 tests on Python 3.10 and Python 3.12. The private R5 archive preflight still reports BLOCKED because its file inventory, verified word alignment, rights evidence, Hindi-only transcript and session-disjoint data gates have not passed. See docs/VOICE/PRIVATE_DATASET_PREPARATION.md.
