# CHI-122 — Lazy disk-streaming dataset loader

Date: 2026-12-27  
Base: `origin/main` at `8a5e620c9cb45d05a4d0e6d04d538a7c7594495cba037e246ff6358`  
Branch: `feat/chi122-lazy-disk-streaming-loader-20261227`

## Motivation

Preloading the full ~27h Rasa Hindi female corpus (~15k WAVs) into RAM in `fit_chitra_acoustic_stats.py` and `train_chitra_custom.py` caused slow startup and high CPU RAM usage (~9 GB) on free Colab instances (12.7 GB RAM).

## Changes

- `batch_collator.py`: added `ChitraManifestEntry` and `load_manifest_entries()` so metadata/tokenization happens upfront (< 5 MB RAM) while `collate_hindi_batch()` loads WAV files lazily per batch only.
- `trainer.py`: updated `evaluate()` and `fit()` to accept `ChitraManifestEntry` sequences and print live JSON progress lines.
- `fit_chitra_acoustic_stats.py` & `train_chitra_custom.py`: switched to `load_manifest_entries()` with progress output.
