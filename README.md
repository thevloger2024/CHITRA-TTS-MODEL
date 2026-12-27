# Current execution state — 2026-12-27 (after PRs #103–#106)

**Audited main base:** ad5ff6b122191e6868c2a9621b94030c126de2aa. **Latest main CI:** [run #228](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52050332608) — successful; Python 3.10 and 3.12 both completed editable install, compile and dependency-free tests.

- PRs #103 (CHI-090 strict summary counts), #104 (CHI-091 importer privacy), #105 (CHI-092 documentation reconciliation) and #106 (CHI-093 architecture research) are merged.
- CHI-093 is a research proposal recommending evaluation of a small custom VITS-inspired joint acoustic model with a CHITRA-owned waveform generator; it has **not** approved a final architecture or model graph. The FastSpeech-2-style alternative remains documented.
- No CHITRA-owned neural acoustic model or vocoder implementation, trained checkpoint, loaded synthesis runtime or genuine CHITRA-generated WAV exists. Existing Coqui-based scripts/adapters are separate baseline/runtime infrastructure, not the finished in-house model.
- Rasa data import and training remain unperformed. ASSET-007 remains blocked by insufficient one-session pilot duration, inventory/transcript/alignment and rights gates. No private dataset, token, recording or model artifact was accessed by this task.
- CHI-094 adds an architecture-neutral resource estimator driven only by caller-supplied numeric assumptions. It does not select an architecture, inspect data or hardware, install dependencies or run training.
- The passing run #228 verifies the main base only. CHI-094 source changes require their own PR CI before being marked tested.

# MARK 39 — CHITRA TTS MODEL

## Authoritative current execution state — 2026-12-27

**Current main:** `760e4882d0cdf3deb2b7c3851af14b2a5b41deda`.

- **Main CI is currently BLOCKED/FAILING:** [run #220](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52005334810) fails eight strict JSON count-coercion regression cases merged test-first in CHI-090 / PR #102.
- **CHI-090 follow-up:** C2's [PR #103](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/103) has the production validator and its own [run #221](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52005498353) passed 269/269 tests on Python 3.10 and 3.12. PR #103 remains open and unmerged; therefore this fix is not yet in main.
- **CHI-091 privacy fix:** C2's [PR #104](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/104) replaces exception-message rejection keys with fixed content-free categories. Its [run #224](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52005853710) passed install, compile and both focused privacy tests on Python 3.10/3.12. The full suite still fails only the same eight CHI-090 cases on main; C2 plans to replay it from fresh main and rerun after #103 is merged.
- **Completed and merged:** CHI-087 / [PR #100](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/100) adds a deterministic CPU smoke cap of 8 training + 2 validation samples, preserving all samples on CUDA. Codex found no major/unresolved issues; PR head and merge CI passed on both Python versions. CHI-088 / [PR #99](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/99) is also merged; its CI passed on both versions.
- **Actual model state remains NOT TRAINED:** no gated Rasa corpus import, no VITS training run, no checkpoint, no loaded inference runtime and no genuine CHITRA-generated WAV exists.
- **CHITRA-owned neural acoustic model and vocoder remain NOT IMPLEMENTED.** The existing Coqui VITS recipe is a separate Rasa female-neutral baseline training recipe, not a completed in-house CHITRA acoustic model, not ASSET-007, and not evidence of a trained model.
- **ASSET-007 remains blocked:** the one-session ~34.29-second pilot has unresolved inventory, transcript/word alignment, multi-session and purpose-specific rights issues. Do not train or adapt from it.
- **Compute remains unverified:** the last owner-PC preflight found no NVIDIA/CUDA or PyTorch in the contract environment. The pinned Coqui 0.22.0 environment must be separately validated under Python 3.10/3.11; native Windows training is not verified.
- **Next gates:** owner reviews/merges PR #103; C2 refreshes/replays PR #104 and obtains a full-suite green run; only then resume CHI-092 PR #105 review/merge. The subsequent model work must first produce a reproducible CHITRA-owned acoustic-model/vocoder prototype and compute/data feasibility evidence, while preserving Hindi-only, local/offline and licensing/voice-rights gates.

Independent, local-first **Hindi-only Text-to-Speech** project. The active product contract accepts Devanagari Hindi (`hi-IN`) only; English, Hinglish and Romanized Hindi are outside scope.

**Repository:** https://github.com/thevloger2024/CHITRA-TTS-MODEL  
**Last successful CI before CHI-090 test-first merge:** [run #181](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51985000446) — package install and compile passed; 255/255 tests passed on Python 3.10 and 3.12. This is historical baseline evidence, not the current main result.

## Current status

- Hindi normalization, diagnostic G2P, VoiceKit preparation, inference contracts, WAV validation, prosody metadata, Rasa data validation, a VITS-from-scratch recipe and a local ASSET-007 adapter exist as software.
- **No acoustic model has been trained.** The gated Rasa corpus has not been imported, no checkpoint exists, no synthesis runtime is loaded and no genuine CHITRA WAV has been generated.
- The owner must accept Rasa dataset terms in their own Hugging Face account and run the private import locally. Never share an HF token in chat or commit it.
- The last recorded owner-PC preflight showed no NVIDIA GPU/CUDA and no PyTorch in the tools environment. A separate Python 3.10/3.11 Coqui environment remains unverified.
- ASSET-007 R5 remains training-blocked by manifest inventory mismatch, estimated word boundaries, transcript issues, one-session data and user-attested-only permission evidence.

## Implemented improvements

**Hindi frontend:** INR rupees/paise, high-precision decimal preservation, one negative marker, leading-zero identifiers, natural zero-padded time/date, slash DMY dates, numeric ordinals and attached measurement units have regression coverage.

**Training recovery:** the VITS trainer supports `--continue-path` / `--resume-from`. It verifies the SHA-256 fingerprint of the import summary, manifest and train/validation/test metadata, plus original run settings and saved checkpoint. This is contract-tested; real Coqui checkpoint/optimizer restoration remains unverified.

**Rasa baseline listening:** `scripts/synthesize_rasa_baseline.py` is a separate local evaluator for a completed Rasa VITS run. Output is labelled `Rasa baseline (not ASSET-007)` and is not connected to VoiceKit, JARVIS or the ASSET-007 provider. Tests use a fake Synthesizer; no real baseline WAV exists.

**Private-text protection:** the baseline evaluator suppresses Coqui stdout/stderr because TTS 0.22.0 prints its sentence list. The regression test verifies that private text and diagnostics are not written to terminal/CI logs.

See [CHI-083 implementation details](docs/CHI-083-IMPLEMENTATION.md).

## Start here

- [Current project status](docs/PROJECT_STATUS_2026-12-26.md)
- [Canonical requirements](docs/REQUIREMENTS.md) · [Roadmap](docs/ROADMAP.md) · [Architecture](docs/ARCHITECTURE.md)
- [Project rules](PROJECT_RULES.md) · [Documentation index](docs/INDEX.md)
- [Hindi frontend](docs/LANGUAGE_FRONTEND.md) · [Training infrastructure](docs/TRAINING_INFRASTRUCTURE.md)
- [Rasa VITS training runbook](prototype/python/training/README.md)
- [ASSET-007 private dataset and alignment status](docs/VOICE/PRIVATE_DATASET_PREPARATION.md)
- [Local ASSET-007 VITS adapter](docs/VOICE/LOCAL_VITS_BACKEND.md)
- [Changelog](docs/LOGS/CHANGELOG.md) · [Testing history](docs/LOGS/TESTING_HISTORY.md)

## Next gates

1. Owner accepts the gated Rasa conditions and imports/verifies the corpus locally.
2. Validate the pinned Coqui runtime in a separate Python 3.10/3.11 environment and perform a real short stop/resume smoke run on suitable GPU/cloud compute.
3. Train a small Rasa baseline checkpoint, listen using the separate baseline CLI and evaluate held-out Hindi speech.
4. Resolve ASSET-007 inventory/transcript/alignment/rights issues and obtain sufficient clean multi-session target-speaker data before adaptation.
5. Verify genuine offline ASSET-007 inference and human listening; only then proceed to Android Kotlin/Compose and device testing.

Passing dependency-free CI does not mean a model has been trained or speech has been generated.

## Project boundaries

- Inference stays local/offline; no hosted TTS, cloud speech path or silent fallback.
- The production adapter accepts only a permission-cleared ASSET-007 pack. Rasa is a separate baseline speaker.
- Keep private recordings, transcripts, credentials, embeddings, checkpoints and generated private speech outside Git.
- MARK 38 VAANI S2S and MARK 39 CHITRA TTS are independent projects.
- Android is planned as native Kotlin + Jetpack Compose with the required Liquid Glass-only UI; no APK/device inference is verified.
- EthioDeploy is status/health only and is not a TTS runtime.

## Repository execution audit — 2026-12-27

- Main head before this audit: `68bdb1ebc2dd34b3a1ee25f4e2f26f96424e4e30`. The audit update is a normal fast-forward to `main`; no pull, reset or force-push is used.
- Latest available main CI evidence: [run #181](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51985000446), testing source commit `d49f3f497c3f6efa5a9c7cd08c61205b4e39159d`: editable install and compile passed; 255/255 dependency-free tests passed on Python 3.10 and 3.12. Commits after that tested source through `68bdb1ebc2dd34b3a1ee25f4e2f26f96424e4e30` are documentation-only.
- The public repository tree contains no model weights, checkpoint, generated WAV or other model binary.
- **Actual model state remains NOT TRAINED:** no Rasa corpus import, no VITS checkpoint, no loaded Coqui runtime and no genuine CHITRA-generated audio.
- Rasa requires owner-side acceptance of the gated Hugging Face conditions and a private local `HF_TOKEN`; the token must never be sent in chat or committed.
- Training requires an isolated Python 3.10/3.11 environment, compatible PyTorch/TorchAudio and a tested compute path. The last recorded owner-PC preflight (2026-12-26) found no NVIDIA/CUDA and no PyTorch in the contract environment.
- ASSET-007 remains a separate target-speaker path and is not trainable from the existing one-session, 34.29-second pilot with estimated word boundaries and unresolved inventory/transcript/rights gates.
- Passing contract CI is not evidence of model training, checkpoint creation, real inference, speaker similarity or production readiness.

## CHI-085 — CPU training safety

When CUDA is unavailable, the VITS trainer rejects full/default CPU training and accepts only an explicit `--allow-cpu --epochs 1 --batch-size 1` pipeline smoke test. This does not create a useful trained voice or remove the dataset/runtime/compute gates.

## CHI-087 — bounded CPU smoke samples

The accepted CPU smoke path now limits the sample lists passed to Coqui Trainer to at most 8 training and 2 validation samples; selection is deterministic. CUDA-enabled training receives the full loaded train/validation lists. This is source-level safety logic only: it does not import the gated Rasa corpus, run Coqui training, produce a checkpoint or generate genuine speech. GitHub Actions PR #100 run #207 passed package installation, compile and 265/265 dependency-free tests on both Python 3.10 and 3.12.
