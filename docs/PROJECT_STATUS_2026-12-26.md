# CHITRA — Current Project Status

**Project:** MARK 39 — CHITRA TTS MODEL  
**Snapshot:** 2026-12-26  
**Source commit tested by latest main CI:** `d49f3f497c3f6efa5a9c7cd08c61205b4e39159d`  
**Latest main CI:** [run #181](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51985000446) — editable install and compile passed; 255/255 dependency-free tests passed on Python 3.10 and 3.12.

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

## Three-contributor coordination — 2026-12-27

- Shared coordination issue: [#92](https://github.com/thevloger2024/CHITRA-TTS-MODEL/issues/92).
- Coordination docs: [protocol](COORDINATION/README.md), [roster](COORDINATION/CONTRIBUTOR_ROSTER.md), [workstream board](COORDINATION/WORKSTREAM_BOARD.md).
- The visible 90-PR history contains two unique PR-author logins. C1 is the repo owner, C2 is the historically observed `kgsvideo2025-star` login pending identity/task confirmation, and C3 is the ChatGPT repo-coordination role. The C3 role is not represented as an independent GitHub login.
- `fix/chi085-cpu-smoke-only-guard-20261227` exists at the inspected main SHA but has no branch-only commit/diff. Its creator and intended path ownership are unknown; the workstream remains reserved pending registration.
- No trained model, checkpoint, real synthesis, dataset access or owner-only right/permission state changed as part of coordination. The latest recorded source CI remains run #181 (255/255 contract tests on Python 3.10 and 3.12); this documentation-only branch has not run CI yet.
