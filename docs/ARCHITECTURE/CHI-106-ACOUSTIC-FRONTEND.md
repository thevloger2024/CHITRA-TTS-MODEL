# CHI-106 — Configurable acoustic feature frontend

**Base:** main at `26acad1507ea5774e0975d7ff20033580da8deff`.  
**State:** implementation added; dedicated optional CPU PyTorch CI pending.  
**Purpose:** provide a configurable, CHITRA-authored mono-waveform-to-log-mel frontend for the existing posterior encoder without freezing the final acoustic-analysis configuration.

## Explicit configuration

Every instance requires caller-supplied sample rate, FFT size, hop length, window length, mel-bin count, frequency bounds, mel scale/normalization, power exponent, center/padding mode and log floor. There is no default sample rate, FFT, hop or model preset. Waveforms must already be mono and resampled to the configured rate; the module does not resample.

The filterbank is implemented in CHITRA using triangular filters with selectable HTK or Slaney mel scaling and optional Slaney area normalization. It uses only PyTorch STFT; TorchAudio is not imported.

## Input/output

Input is a float32/float64 tensor `[batch, samples]` plus int64 sample lengths. Waveform tails beyond each declared length must be zero. Each valid waveform is cropped and transformed independently so longer batch members cannot change the shorter item's features.

Output is `AcousticFrontendOutput(features, lengths, valid_mask)`:
- features: natural-log mel-power tensor `[batch, max_frames, n_mels]`;
- lengths: int64 valid frame counts;
- valid_mask: boolean `[batch, max_frames]`.

Padded feature frames are exact zeros. Centered reflect padding rejects waveforms too short for reflection; callers may select constant padding for short examples. Centering and frame counts remain explicit.

## Boundaries

This component does not tokenize, normalize text, convert sample rates, select a final feature configuration, train a model, load weights/checkpoints, access datasets, or synthesize speech. It makes no claims about acoustic quality or speaker identity. No private Rasa/ASSET-007 audio, credentials or transcripts are used. PyTorch remains an optional development/test dependency and the base package is unchanged.
