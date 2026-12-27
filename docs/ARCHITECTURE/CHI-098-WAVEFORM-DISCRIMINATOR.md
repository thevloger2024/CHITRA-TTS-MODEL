# CHI-098 — CHITRA waveform discriminator and adversarial objectives

**Parent state:** CHI-094 / #107, CHI-095 / #108 and CHI-096 / #109 are merged in main.
**Direction:** DEC-022 / Candidate B; original CHITRA source with random initialization.
**State:** independent discriminator/loss component prototype; no training or speech generation.

## Component contract

`MultiScaleWaveformDiscriminator` accepts caller-supplied floating waveform tensors shaped `[batch, channels, samples]`, int64 valid sample lengths and a caller-selected set of integer downsampling factors. Each scale owns a separate temporal convolutional patch critic. Each critic returns logits, its intermediate feature maps, the valid temporal length for each feature map, and the final valid logit length.

Scale pooling pads to complete windows explicitly. This makes the last partial window deterministic when an item is evaluated alone or in a batch with longer waveforms. Right-padding must be zero. The implementation masks after every biased convolution and carries each sample's valid lengths through every stage.

## Adversarial objectives

- `discriminator_hinge_loss`: mean hinge loss over valid real and fake logits at every scale. When updating the discriminator, compute the fake discriminator output from `fake_waveforms.detach()` so gradients reach the critic but not the generator.
- `generator_hinge_loss`: negative mean fake score over valid logit positions, preserving gradients to the generator-side waveform.
- `feature_matching_loss`: L1 distance between corresponding real/fake intermediate critic features. Real features are detached as fixed targets; padded positions do not contribute.

Real/fake scale counts, tensor shapes and corresponding valid lengths must match before adversarial objectives are calculated.

## Initialization and dependencies

All convolution parameters are initialized in CHITRA source from random values. No upstream VITS, HiFi-GAN, Coqui or other TTS discriminator code/configuration/weights are imported. PyTorch is used only in the optional CPU neural-test workflow; the base package remains dependency-free.

## Verification

The synthetic test suite covers scale output shapes and lengths, valid-region masking, short-item batch-padding invariance with non-zero biases, very short lengths, invalid inputs/configurations, finite outputs, gradient flow, discriminator/generator detach boundaries, feature-matching behavior and loss invariance to padded values.

## Not included

No optimizer, training loop, real dataset, real waveform, sample-rate/feature frontend, final critic dimensions, discriminator-to-vocoder training integration, checkpoint, generated WAV, audio-quality or speaker-identity assessment, production inference, Android integration, GPU/cloud expenditure or release. Synthetic contract tests do not demonstrate model convergence or speech quality.