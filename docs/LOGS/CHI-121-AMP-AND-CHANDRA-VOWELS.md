# CHI-121 — Fix CUDA AMP float32 frontend cast and Devanagari candra vowels

Date: 2026-12-27  
Base: `origin/main` at `5d50fe3313507639f31d41522b1fb229110339df`  
Branch: `fix/chi121-amp-float32-and-chandra-vowels-20261227`

## Root causes found on live T4 GPU run

1. Under `--amp`, `ChitraWaveformGenerator` outputs `bfloat16`/`float16`, while `ConfigurableLogMelFrontend` (`torch.stft`) requires `float32`/`float64`, raising `TypeError: waveforms must use float32 or float64 dtype.`
2. `HINDI_TRAINING_CHARACTERS` omitted Devanagari candra vowels/matras (`ऍ`, `ऑ`, `ॅ`, `ॉ`), causing `HindiTextTokenizer` to reject everyday Hindi words like `मॉडल`.
3. `load_manifest_samples` needed an opt-in `skip_unalignable=True` flag for real datasets where an occasional short fast utterance has `frames < tokens`.

## Changes

- `vits_model.py`: cast waveforms to `.float()` when calling `self.acoustic_pipeline(...)`.
- `hindi_inventory.py`: add `ऍऑ` to `EXTENDED_VOWELS` and `ॅॉ` to `MATRA_SIGNS`.
- `batch_collator.py`, `train_chitra_custom.py`, `fit_chitra_acoustic_stats.py`: add opt-in `skip_unalignable=True` for real training manifests.
