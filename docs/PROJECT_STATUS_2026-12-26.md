## Current execution state — 2026-12-27 (`CHI-117`, base `main`: `cee48bf`)

- **Conversation language rule (`DEC-023`, clarified by `CHI-117`):** direct conversation with the owner is always in Hindi (Devanagari); all repository docs, instructions, rules, logs, code, commits, PRs, and technical updates stay in English.
- **Merged on `main`:** `CHI-095`–`CHI-099`, `CHI-101`–`CHI-103`, `CHI-106`–`CHI-116` (including PR #128 `CHI-113`, PR #129 `CHI-114`, PR #130 `CHI-115`, PR #131 `CHI-116`).
- **CI status:** PR #130 (`CHI-115`) repaired `CHI-105` merge corruption and passed `notebook-contract` and `python-tests` on Python 3.10 and 3.12.
- **Model state:** no trained model, checkpoint, loaded synthesis runtime, or genuine CHITRA WAV exists yet.
- **Pending gates:** (1) live Kaggle GPU preflight, (2) owner acceptance and local import of gated Rasa dataset, (3) `ASSET-007` multi-session data / word alignment / rights review, (4) remaining neural training/inference integration.

---

## Current execution update — 2026-12-27 after CHI-094 PR #107

- **Audited main:** `ad5ff6b122191e6868c2a9621b94030c126de2aa`; main CI [run #228](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52050332608) passed on Python 3.10 and 3.12.
- **CHI-094 / PR #107:** open for owner review; latest tested source head `ab52bd72e3ebede768e56fa40a0ae4840624f22b`. Actions [run #232](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52051022521) passed editable installation, compile and **292/292 dependency-free tests** on Python 3.10 and Python 3.12.
- The utility calculates only explicitly supplied training-memory components; absent gradient/activation values remain unknown. Raw PCM sizing uses exact Decimal/integer sample-frame arithmetic. It does not estimate peak VRAM, throughput or training time.
- CHI-093 remains a research proposal; no owner-approved final architecture or architecture-specific neural source implementation is recorded.
- **Actual CHITRA model status remains NOT TRAINED:** no CHITRA-owned acoustic model/vocoder, trained checkpoint, loaded synthesis runtime or genuine CHITRA-generated WAV exists.
- Rasa import/training and ASSET-007 training remain blocked by separate owner dataset, data-quality, speaker-rights and compute/runtime gates. No private data or model artifact was accessed by CHI-094.

# Current execution state — 2026-12-27 (after PRs #103–#106)

**Audited main base:** ad5ff6b122191e6868c2a9621b94030c126de2aa. **Latest main CI:** [run #228](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52050332608) — successful; Python 3.10 and 3.12 both completed editable install, compile and dependency-free tests.

- PRs #103 (CHI-090 strict summary counts), #104 (CHI-091 importer privacy), #105 (CHI-092 documentation reconciliation) and #106 (CHI-093 architecture research) are merged.
- CHI-093 is a research proposal recommending evaluation of a small custom VITS-inspired joint acoustic model with a CHITRA-owned waveform generator; it has **not** approved a final architecture or model graph. The FastSpeech-2-style alternative remains documented.
- No CHITRA-owned neural acoustic model or vocoder implementation, trained checkpoint, loaded synthesis runtime or genuine CHITRA-generated WAV exists. Existing Coqui-based scripts/adapters are separate baseline/runtime infrastructure, not the finished in-house model.
- Rasa data import and training remain unperformed. ASSET-007 remains blocked by insufficient one-session pilot duration, inventory/transcript/alignment and rights gates. No private dataset, token, recording or model artifact was accessed by this task.
- CHI-094 adds an architecture-neutral resource estimator driven only by caller-supplied numeric assumptions. It does not select an architecture, inspect data or hardware, install dependencies or run training.
- The passing run #228 verifies the main base only. CHI-094 source changes require their own PR CI before being marked tested.

# CHITRA — Current Project Status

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

**Project:** MARK 39 — CHITRA TTS MODEL  
**Snapshot:** 2026-12-26  
**Source commit tested by latest main CI:** `d49f3f497c3f6efa5a9c7cd08c61205b4e39159d`  
**Last successful CI before CHI-090 test-first merge:** [run #181](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51985000446) — editable install and compile passed; 255/255 dependency-free tests passed on Python 3.10 and 3.12. This is historical baseline evidence, not current main status.

## Implemented software

- Hindi-only Devanagari validation/normalization, diagnostic G2P, VoiceKit preparation, inference orchestration, WAV validation and prosody metadata.
- Rasa corpus integrity/import tooling and a VITS-from-random-initialization baseline recipe.
- Local Coqui VITS adapter and ASSET-007 model-pack, permission and hash gates.
- CHI-083 dataset-bound resume support, reviewed Hindi text fixes and a separate local Rasa baseline WAV evaluator.
- CHI-084 private-text output suppression for the Coqui baseline evaluator and corrected R5 synthetic checksum fixtures/test discovery.

## Model and audio truth

**No acoustic model has been trained.** No checkpoint or loaded synthesis runtime exists, and no genuine CHITRA-generated WAV has been verified. CI uses temporary files, fake tokenizers and fake synthesizers; it does not install Coqui, load real weights, import Rasa, run VITS training or assess audible quality.

## Training status

- **Rasa baseline:** gated AI4Bharat Rasa data is not imported. The owner must accept access terms in their own Hugging Face account and perform the private import locally.
- **Resume path:** implemented using Coqui Trainer `continue_path` and a SHA-256 fingerprint over import summary, manifest and all three split metadata files. Tests cover changed data/settings, missing checkpoints and finalized-run rejection. Real local Coqui resume/optimizer restoration remains unverified.
- **Rasa baseline evaluator:** separate offline CLI, explicitly labelled `Rasa baseline (not ASSET-007)`. It is not connected to VoiceKit, JARVIS or the ASSET-007 production adapter. No genuine baseline WAV exists.
- **Compute:** last recorded owner-PC preflight showed Windows 11, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM, no NVIDIA GPU/CUDA and no PyTorch in the tools environment. Native Windows Coqui installation and CPU training have not been benchmarked.

## ASSET-007 target voice

The R5 archive preflight found valid ZIP CRC and 23/23 listed checksum entries, but an inconsistent internal file inventory: 28 declared paths, 22 archive data files, 15 missing, 9 unlisted and one README size/hash mismatch. Other blockers include one short source session/34.29 seconds, estimated word timestamps, transcript disagreements/Latin tokens, no session-disjoint split and user-attested-only permission. The archive is not training-ready.

## Remaining work in order

1. Owner accepts the gated Rasa conditions and imports/verifies data locally; keep the token private.
2. Validate the pinned Coqui runtime in a separate Python 3.10/3.11 environment and run a short real stop/resume smoke test on suitable GPU/cloud compute.
3. Train a small Rasa baseline checkpoint, listen with the separate baseline CLI and evaluate held-out Hindi speech.
4. Resolve R5 inventory/transcript/alignment/rights issues; obtain sufficient multi-session target-speaker data and independent permission review.
5. Verify real offline ASSET-007 inference and human listening, then proceed to Android Kotlin/Compose and device testing.

## Project boundaries

Inference remains local/offline. Rasa is a separate baseline speaker, not ASSET-007. Private audio, transcripts, credentials, embeddings and checkpoints remain outside Git. MARK 38 VAANI and MARK 39 CHITRA remain strictly separate. Android and live EthioDeploy deployment are not complete.

## Repository execution audit — 2026-12-27

- Main head before this audit: `68bdb1ebc2dd34b3a1ee25f4e2f26f96424e4e30`. The audit update is a normal fast-forward to `main`; no pull, reset or force-push is used.
- Latest available main CI evidence: [run #181](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51985000446), testing source commit `d49f3f497c3f6efa5a9c7cd08c61205b4e39159d`: editable install and compile passed; 255/255 dependency-free tests passed on Python 3.10 and 3.12. Commits after that tested source through `68bdb1ebc2dd34b3a1ee25f4e2f26f96424e4e30` are documentation-only.
- The public repository tree contains no model weights, checkpoint, generated WAV or other model binary.
- **Actual model state remains NOT TRAINED:** no Rasa corpus import, no VITS checkpoint, no loaded Coqui runtime and no genuine CHITRA-generated audio.
- Rasa requires owner-side acceptance of the gated Hugging Face conditions and a private local `HF_TOKEN`; the token must never be sent in chat or committed.
- Training requires an isolated Python 3.10/3.11 environment, compatible PyTorch/TorchAudio and a tested compute path. The last recorded owner-PC preflight (2026-12-26) found no NVIDIA/CUDA and no PyTorch in the contract environment.
- ASSET-007 remains a separate target-speaker path and is not trainable from the existing one-session, 34.29-second pilot with estimated word boundaries and unresolved inventory/transcript/rights gates.
- Passing contract CI is not evidence of model training, checkpoint creation, real inference, speaker similarity or production readiness.

## 2026-12-27 — CHI-085 CPU training safety

A code-level guard now restricts CPU-only VITS execution to an explicit one-epoch, batch-size-one smoke run. The normal 1000-epoch/batch-size-12 defaults and all larger CPU configurations are rejected when CUDA is unavailable. CUDA-enabled runs retain their normal configured training settings. CI for this change is pending on its pull request; no dataset import, training, checkpoint or WAV was produced by this guard change.

## 2026-12-27 — CHI-087 bounded CPU smoke correction

The CPU path continues to require explicit `--allow-cpu --epochs 1 --batch-size 1` and now caps the actual sample lists sent to Coqui Trainer at 8 train and 2 validation items. Selection is deterministic; CUDA retains the complete loaded lists. PR #100 contains the implementation and regression tests. GitHub Actions PR #100 run #207 passed editable package installation, compileall and 265/265 dependency-free tests on Python 3.10 and 3.12. This is code/contract verification only; it does not run training or prove the installed Coqui runtime, checkpoint restoration, speech quality or real inference.
