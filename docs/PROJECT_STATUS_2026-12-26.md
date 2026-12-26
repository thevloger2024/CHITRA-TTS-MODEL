# CHITRA — Current Project Status

**Project:** MARK 39 — CHITRA TTS MODEL  
**Audit date:** 2026-12-26  
**Source commit audited:** `43355f65ac7599f9344353ea2009ab2893e6c93c`  
**CI evidence:** run #119 — Python 3.10: 168/168 PASS; Python 3.12: 168/168 PASS.

## Verified implementation

| Area | State | Evidence boundary |
|---|---|---|
| Project identity | IMPLEMENTED | MARK 39 CHITRA; MARK 38 VAANI is separate. |
| Hindi product frontend | TESTED | hi-IN Devanagari normalization, numeric/date/time/currency expansion, punctuation and explicit unsupported-token handling. |
| Hindi G2P | PARTIAL / TESTED | Curated lexicon and conservative grapheme rules; native-speaker review, wider lexicon and held-out accuracy remain. |
| VoiceKit and inference orchestration | TESTED | Fail-closed provider, input/output checks, lifecycle, complete/streaming contracts and metrics; unit tests use fake providers. |
| Prosody | TESTED as metadata | Rate/pitch/loudness/emotion settings, pauses, intonation and optional breath markers. No claim of audible effects. |
| WAV/audio helpers | TESTED | Reference prep, local diagnostics, VAD dataset helper and format/hash checks. |
| Rasa dataset integrity gate | TESTED with fixtures | Pinned provenance/revision/licence/filter checks, manifest/split/text/path/WAV/SHA-256 checks and held-out test isolation. No real Rasa audio was imported. |
| VITS training recipe | IMPLEMENTED as scripts; NOT RUN | Hindi-female-neutral VITS from random initialization using gated Rasa baseline data. No checkpoint. |
| Local ASSET-007 Coqui VITS adapter | IMPLEMENTED / TESTED with fake synthesizer | Local-only loader, permission declaration gate, model metadata, artifact checksums, output WAV serialization and CLI. No real Coqui model loaded. |
| Local model-pack helper | IMPLEMENTED / TESTED with synthetic fixtures | Private pack metadata/manifest and permission-template path. The helper does not create model weights or verify speaker identity. |
| ASSET-007 real model/output | BLOCKED | No target checkpoint/model pack, no installed Coqui runtime and no genuine CHITRA WAV. |
| R5 private intake | TECHNICAL CHECK PASS | ZIP integrity and 23/23 listed checksums pass; cleaned 24 kHz mono PCM-16 master and four VAD WAVs pass technical checks. |
| R5 transcript | PARTIAL | Four phrases marked reviewed; 101 word boundaries are estimates, not forced alignment or training labels. |
| R5 rights | BLOCKED for training/inference release | Permission record is user-attested only, not independent identity/rights verification. |
| Android | PLANNED / BLOCKED | No Android source, APK, emulator or physical-device inference. |

## R5 dataset findings

The private R5 manifest records one source recording and four VAD windows of 7.89, 3.24, 9.72 and 13.44 seconds (34.29 seconds total). Phrase-level review is recorded for all four. The 101-word timing index is duration-weighted and explicitly estimated/not-for-training. Train, validation and test splits remain excluded.

The cleaned master is 36.614 seconds, mono 24 kHz PCM-16, peak -1.15 dBFS and zero full-scale samples. The four VAD WAVs are mono 24 kHz PCM-16 with no full-scale samples. The original source master has full-scale peaks. These are file-integrity/audio-level checks only; they do not establish word boundaries, speaker identity or legal rights.

## Training status

1. The VITS-from-random-initialization recipe targets a Rasa Hindi-female-neutral **baseline speaker**. It is not ASSET-007.
2. The Rasa importer is gated. The owner must accept the dataset conditions in their own Hugging Face account and authenticate locally. No HF token was requested or handled in chat.
3. A fail-closed validator checks the imported dataset before Coqui/PyTorch/model initialization. CI uses temporary generated WAV fixtures only.
4. The trainer has not run. No Rasa corpus import, checkpoint, training log or held-out score exists.
5. The owner PC currently has no reported NVIDIA GPU, no `nvidia-smi`, no PyTorch in the tools venv and no CUDA. Coqui TTS 0.22.0 needs a separate Python 3.10/3.11 environment; Windows installation is unverified and CPU training unbenchmarked.
6. ASSET-007 needs more clean multi-session recordings, exact word-level transcript alignment, separate training/adaptation rights review and its own target-speaker training/adaptation workflow.

## Local inference adapter status

A separate Coqui TTS 0.22.0 VITS adapter accepts a local ASSET-007 pack with Devanagari character input, owner permission declaration and SHA-256 artifact manifest. It does not download models or use Rasa as a substitute speaker. Its fake-synthesizer tests verify software contracts only.

The permission JSON is an owner-supplied declaration. Its flags and evidence-hash format are checked mechanically, but the software cannot independently verify the underlying consent evidence or biometric identity. Human review and the private evidence remain required.

Supported by this adapter: VITS duration-scale speech-rate control, prosody-planned digital pauses, and loudness gain. Explicitly unsupported: pitch shifting, non-neutral emotion, breath synthesis and streaming. These requests are rejected rather than silently ignored.

## Remaining work, in order

1. Accept Rasa gated data terms and authenticate locally; import and verify all source/split hashes and licence attribution.
2. Install-test a separate Python 3.10/3.11 environment for Coqui TTS 0.22.0 and matching PyTorch/TorchAudio. Do not install CUDA without compatible NVIDIA hardware/driver.
3. Complete the Rasa baseline training run only after dataset, environment, rights and experiment authorization pass; retain the checkpoint privately.
4. Build a separate ASSET-007 training/adaptation path after word-level transcript QA, more multi-session recordings, and training-specific rights review.
5. Produce a permitted ASSET-007 checkpoint, create its private model pack and verify model-manifest revision/hash consistency.
6. Load the real checkpoint with the local Coqui runtime, generate a genuine Hindi WAV and test with networking disabled.
7. Perform human listening for intelligibility, pronunciation, naturalness, prosody and target-speaker similarity separately.
8. Expand Hindi G2P with native-speaker review and held-out pronunciation evaluation.
9. Build Android only after desktop acceptance; then verify model portability, APK and POCO M6 5G airplane-mode inference.
10. Complete privacy, licensing, security, reproducibility, quality and owner release reviews.

## Project boundary

MARK 38 VAANI S2S and MARK 39 CHITRA TTS must not share code, datasets, voice media, transcripts, checkpoints, dependencies, runtime services, private assets or development logs.

## EthioDeploy deployment status — DEC-021

- A status-only Python service is implemented on the review branch; it exposes health and non-sensitive readiness metadata only.
- It has no synthesis, text, transcript, audio, upload, database, storage or model-loading route. It always reports speech generation unavailable.
- Seven local HTTP/security tests pass on Python 3.13.5. This does not prove hosted deployment.
- EthioDeploy account connection, GitHub App authorization and project creation remain owner actions; no live URL is claimed.
- Free-tier compute is for the status process only; it is not suitable for the CHITRA VITS model or speech inference.
