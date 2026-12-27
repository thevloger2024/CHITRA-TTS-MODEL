# DEC-022 — Approve CHITRA-owned VITS-inspired architecture (2026-12-27)

**Owner approval:** Explicitly confirmed by the repository owner in this conversation on 2026-12-27 and recorded in GitHub issue #92.

## Decision

Select CHI-093 Candidate B as CHITRA's first custom neural TTS architecture direction: a VITS-inspired joint latent/acoustic architecture with a separately testable CHITRA-authored waveform generator/vocoder.

This is an architecture-direction approval, not a claim that a trained model or complete neural graph exists. The implementation is incremental; each component and stage must be authored, tested and recorded in CHITRA.

## From-scratch and source boundary

- Every CHITRA model component, alignment algorithm, duration model, latent transformation, loss, training routine and waveform generator must be original CHITRA source.
- All trainable tensors must be initialized from random values for CHITRA training experiments.
- Research papers may inform mathematical concepts. Do not copy, vendor, wrap, fine-tune, distil from, or initialize from third-party TTS source code or pretrained weights/checkpoints (including upstream VITS, HiFi-GAN, Coqui, FastSpeech and other TTS systems).
- PyTorch is permitted as a tensor/autograd framework. It is not a TTS model or a source of pretrained speech weights.
- The base CHITRA package remains dependency-free. The initial neural component test profile uses CPU-only PyTorch 2.16.0 on Python 3.11/3.12; this is a reproducible CI/dev baseline, not a final production runtime or CUDA/Android commitment.

## First implementation sequence

1. **Text encoder / conditional prior:** token embeddings, masked contextual encoder blocks and per-token Gaussian prior mean/log-scale. This is the scope of CHI-095.
2. Posterior encoder operating only on training audio features.
3. Monotonic alignment estimator and stochastic duration model.
4. Latent transformation / flow components and their invertibility/finite-value tests.
5. CHITRA waveform generator/vocoder and separately tested waveform/discriminator blocks.
6. Training losses, deterministic training loop, checkpoint/optimizer-state handling and local inference assembly.
7. Only after data/rights and compute acceptance: a tiny approved real-data overfit trial, then separately approved training/evaluation.

The above sequence is a staged plan. CHI-095 does not implement or imply completion of steps 2–7.

## Hindi input and configuration boundary

- Active language stays Hindi hi-IN, Devanagari only.
- Existing Hindi normalization and diagnostic G2P are reused as current CHITRA inputs, but phonetic coverage remains partial and needs native-speaker review.
- Do not freeze final token IDs or claim phone-level input acceptance in CHI-095. The text encoder receives a caller-supplied vocabulary size/pad ID until a separately reviewed tokenizer inventory is approved.
- Prototype hidden size/layer/head/dropout/log-scale defaults remain configurable experimental values; final graph dimensions, sample rate, acoustic representation and losses are not frozen by this decision.

## Data, speaker, training and deployment gates retained

- The Rasa Hindi female-neutral corpus is a distinct baseline speaker and never ASSET-007. Owner access acceptance, local import, provenance/licence validation, transcript review and leakage-safe splits remain required.
- ASSET-007 remains a separate future target-speaker path. Its existing approximately 34-second one-session pilot with estimated timings and incomplete rights evidence is insufficient; do not train/adapt from it.
- This decision does not authorize gated corpus access, private-data transfer, a real-data training run, cloud GPU charges, target-speaker training/adaptation, checkpoint publication or release.
- Training starts only after owner data terms/rights, accurate verified transcripts/splits, isolated runtime and measured compute gates have passed and a run has been separately authorized.
- Inference remains local/offline. No hosted TTS, remote inference, telemetry, hidden download or alternate speaker/system-TTS fallback.
- Keep private recordings/transcripts, credentials, embeddings, checkpoints, weights and generated private speech outside public Git.

## Acceptance evidence

Synthetic tensor tests must cover shapes, right-padding masks, invalid IDs/lengths, finite output, deterministic random initialization with fixed seeds and nonzero gradient flow. These tests do not prove speech synthesis, dataset fitness, model convergence, speaker identity, audio quality, GPU performance, Android deployment or release readiness.

**Status after approval:** architecture direction APPROVED; full architecture IMPLEMENTATION IN PROGRESS; trained model/checkpoint/runtime/genuine WAV remain NONE.
