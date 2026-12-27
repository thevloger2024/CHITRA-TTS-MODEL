# CHI-119 — Complete CHITRA Custom DEC-022 Model, Trainer, and CLI Pipeline

## Overview

Everything required in software to train, resume, and run offline inference for CHITRA's original from-scratch VITS-inspired Hindi (`hi-IN`) TTS model is now implemented. Only live GPU compute and approved dataset acquisition remain for execution on Kaggle (or any local CUDA workstation).

## Architecture & Modules

- `neural/coupling_flow.py`: masked invertible affine coupling flow (`z <-> u`) with exact log-determinant Jacobian on valid frames only.
- `neural/batch_collator.py`: deterministic variable-length Devanagari dataset loader (`metadata_*.csv` + mono PCM-16 WAV), right-padding collator, and reproducible `vocabulary.json` persistence.
- `neural/vits_model.py`: `ChitraFullModel` uniting `LogMelAcousticPipeline`, `TextEncoder`, `AudioPosteriorEncoder`, `LatentNormalizingFlow`, `maximum_monotonic_path`, `DurationPredictor`, `StochasticDurationModel`, `ChitraWaveformGenerator`, and `MultiScaleWaveformDiscriminator`, with flow-based KL divergence, log-mel L1 reconstruction loss, waveform L1 loss, adversarial hinge/feature-matching losses, audio-free `synthesize(...)`, and PCM-16 mono WAV encoding.
- `neural/trainer.py`: `ChitraTrainer` with seeded random init, gradient clipping, optional CUDA AMP (`bf16`/`fp16`), periodic/final SHA-256-verified checkpoints (`checkpoint.py`), seamless resume, and privacy-safe JSONL metrics logging.

## Ready-to-Run CLIs & Kaggle Notebook

- `scripts/fit_chitra_acoustic_stats.py`: computes training-split-only Welford log-mel normalization stats JSON (never reads val/test; refuses overwrite).
- `scripts/train_chitra_custom.py`: unified entrypoint for `--synthetic-smoke` GPU/VRAM probing, full dataset training, AMP, and `--resume-checkpoint`.
- `scripts/synthesize_chitra_custom.py`: offline Devanagari Hindi text → exclusive-create mono PCM-16 WAV inference CLI (verifies checkpoint SHA-256; never logs private text).
- `notebooks/kaggle_train_chitra_custom.ipynb`: ready-to-upload private Kaggle GPU runner (env check → synthetic GPU smoke → gated dataset training/resume → offline Hindi WAV check).

## Boundaries

- Random initialization only (`DEC-022`). Zero third-party TTS source or pretrained weights.
- No trained checkpoint or genuine Hindi WAV exists yet until live GPU + approved dataset execution is completed.
- `ASSET-007` target voice remains strictly separate from the Rasa baseline and blocked on multi-session data, alignment, and rights gates.
