# CHI-111 — Integrated log-mel acoustic preprocessing pipeline

**Status:** MERGED in PR #126; synthetic-only validation  
**Base:** main at `aa6e84ad742342347860e69297ccb18961680106`  
**Branch:** `feat/chi111-logmel-acoustic-pipeline-main-20261227`

## Purpose

Compose the existing CHI-106 configurable waveform-to-log-mel frontend and CHI-109 masked acoustic-feature normalizer behind one caller-facing preprocessing component.

The result is a reusable software boundary, not a trained acoustic model, a speech synthesizer or a frozen final frontend preset.

## API contract

- Construct `LogMelAcousticPipeline` with an explicit `AcousticFrontendConfig`.
- Optionally provide an immutable `AcousticFeatureStats` object prepared by the caller from training-split-only features.
- Call the pipeline with mono waveform batches `[B, samples]` and explicit int64 valid sample lengths.
- Return padded log-mel features `[B, frames, mel_bins]`, frame lengths, a boolean valid-frame mask and a `normalization_applied` flag.
- With no statistics, return the raw CHI-106 log-mel frontend output unchanged.
- With statistics, apply CHI-109 masked channel normalization only over valid frames. Padded frames remain exact zero.
- Reject invalid frontend configuration, invalid statistics type and statistics whose channel count differs from the configured mel-bin count.

## Ownership of statistics

This pipeline does not fit statistics, read datasets, inspect manifests, infer training/validation splits or verify provenance. The caller remains responsible for supplying statistics fitted only on the training split. Validation/test data must not be used to fit or update normalization values.

Statistics stay immutable caller-owned values; the pipeline does not mutate them or the input waveform tensor.

## Architecture and configuration boundary

All acoustic parameters remain explicit through `AcousticFrontendConfig`: sample rate, FFT size, hop length, window length, mel count, frequency bounds, mel scale/normalization, power, centering and padding mode. This milestone chooses no default/final sample rate, FFT/hop, mel-bin count, model dimensions or production feature preset.

The pipeline adds no TorchAudio, Coqui or other runtime dependency. PyTorch remains an optional neural test/runtime layer; the CHITRA base package remains dependency-free.

## Validation

Synthetic CPU tests cover raw and normalized paths, shapes, variable lengths, masks, zero-padded tails, padding-partition invariance, deterministic repeatability, dtype, gradient flow, input/statistics immutability and invalid config/statistics/lengths.

Dedicated GitHub Actions checks run Python 3.11 and 3.12 with CPU-only PyTorch. They validate software contracts only; they do not prove real audio quality, trained-model convergence, GPU performance, speech generation, speaker identity or production readiness.

No private Rasa/ASSET-007 data, transcripts, audio, credentials, checkpoints or weights are included. No training, data-based statistics fitting, GPU/cloud session, WAV generation, inference, Android integration or release is part of CHI-111.

## Merge and verification record

- PR #126 merged into main at 2026-12-27T05:56:25Z as bab565aaa4da9bae667166eb33f0fc021fa41f19.
- Dedicated CHI-111 run #2 passed 11/11 synthetic tests on Python 3.11 and 3.12; post-merge main run #3 also passed 11/11 on both.
- Parent neural run #24 passed 19/19 on Python 3.11 and 3.12.
- Current base full-suite run #286 remains blocked by the separate CHI-105 Kaggle-preflight syntax error; this is not a CHI-111 failure.