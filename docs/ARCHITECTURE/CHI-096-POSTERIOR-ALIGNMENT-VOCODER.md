# CHI-096 — Posterior encoder, monotonic alignment and waveform generator

**Decision direction:** DEC-022 / CHI-093 Candidate B, implemented incrementally.  
**Base:** stacked on PR #108 / CHI-095 text encoder head.  
**Status:** source prototype with a variable-length padding-invariance correction; updated CI pending.

## Scope

This milestone adds three original CHITRA components without editing the CHI-095 text encoder or its configuration:

1. **Audio posterior encoder:** accepts caller-supplied floating acoustic features [B, T_audio, feature_channels] and returns hidden states plus diagonal Gaussian posterior mean/log-scale and optional reparameterized latents [B, T_audio, latent_channels].
2. **Maximum monotonic alignment:** consumes text/audio score matrix [B, T_text, T_audio], assigns every valid audio frame exactly once, visits all valid text units in order, and uses deterministic stay-on-tie backtracking. It is a CPU dynamic program intended for short prototype batches, not a high-throughput production kernel.
3. **CHITRA waveform generator:** upsamples latent frames to bounded waveform tensors using an explicit caller-supplied upsampling-rate tuple. Sample rate and feature hop remain unfrozen; output lengths are reported exactly from the product of the supplied rates.

## Tensor contracts

- Text encoder is provided by CHI-095 and emits hidden/prior tensors [B, T_text, C].
- Posterior input/output use batch/time/channel layout [B, T_audio, C].
- Alignment scores/path use [B, T_text, T_audio]. Every valid audio frame gets one assignment and each text unit must have at least one frame; therefore a sample with fewer valid audio frames than text units is rejected.
- Vocoder input uses [B, T_audio, latent_channels]; output samples use [B, output_channels, samples] with per-item valid lengths.
- Right-padding is explicit and zero-valued for acoustic feature/latent tensors. Padding output values are zeroed after each stage.

## Configuration and non-goals

No sample rate, FFT/hop size, acoustic feature transform, final hidden width, upsampling schedule, duration predictor, latent flow, adversarial discriminator, training loss, optimiser or production runtime is selected here. Upsampling rates and channel sizes are caller-configurable prototype values, not a final architecture freeze.

All trainable layers are authored in CHITRA and initialized from random values. There is no upstream TTS source, pretrained weight, data download or checkpoint loader.

## Verification

Synthetic tests cover length/type/padding validation, output shapes, finite posterior statistics, reparameterized sampling, monotonic path coverage and padding, deterministic tie-breaking, gradient flow through posterior/vocoder components, and a combined tensor path with the CHI-095 text encoder.

The dedicated component CI uses the optional CPU-only PyTorch test profile introduced by CHI-095. The base CHITRA package remains dependency-free. A regression test also compares one short item's valid waveform prefix when run alone versus in a padded batch, with non-zero convolution biases simulating trained parameters. Input projections, transposed-convolution outputs and intermediate residual activations are masked at each valid-length boundary so padding cannot leak into valid samples. No real audio feature extraction, Rasa/ASSET-007 data access, training, checkpoint, generated WAV or speech-quality evaluation is performed.

## Remaining work

The next model stages still need a duration model, latent flow/invertibility tests, a separately designed CHITRA waveform discriminator/loss suite, a model-level training objective and deterministic checkpoint/resume handling. Real-data work stays blocked by the independent owner dataset/rights/compute gates.
