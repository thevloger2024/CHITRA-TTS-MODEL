# CHI-095 — First CHITRA text encoder / conditional prior

**Decision:** DEC-022 approves CHI-093 Candidate B as the first custom architecture direction.  
**Milestone state:** source implementation on an isolated branch; neural CI pending.  
**Scope:** text encoder and conditional Gaussian prior only.

## Component contract

Input is a padded token-ID matrix of shape [batch, time] and a length vector of shape [batch]. The vocabulary size and pad ID are caller-supplied. This module does not assign Hindi grapheme/phone IDs or freeze the unfinished diagnostic G2P inventory.

The encoder contains:
- A trainable token embedding and learned position embedding.
- CHITRA-authored pre-norm self-attention/feed-forward residual blocks, with explicit right-padding masks.
- A final contextual representation.
- A projection into per-token conditional Gaussian prior mean and log-scale.

Output tensors have shapes:
- hidden states: [B, T, hidden_channels]
- prior mean: [B, T, latent_channels]
- prior log-scale: [B, T, latent_channels]
- valid mask: [B, T]

Padding positions are zeroed in all output tensors. Invalid IDs, non-integer tensors, empty sequences, inconsistent lengths and malformed right-padding fail closed.

## Initial prototype settings

Defaults are deliberately small and configurable: hidden channels 128, latent channels 128, four attention blocks, four heads, feed-forward multiplier four, dropout 0.1 and maximum sequence length 512. These are testable starting values only, not frozen model/hardware decisions. Vocabulary size and pad ID are mandatory configuration inputs.

The Gaussian prior log-scale output is clamped to a configurable finite interval (initial default [-7, 2]). This is a numerical guard for the prototype and must be revisited with the complete latent/flow objective.

## Random initialization

Embedding, attention, feed-forward and prior projection trainable tensors are initialized within CHITRA source. A fixed PyTorch seed yields reproducible synthetic initialization for tests. No pretrained weights, upstream TTS source, remote artifacts or model-hub calls are used.

## Dependency boundary

The base package still has no runtime dependencies. The isolated neural CI installs CPU-only PyTorch 2.16.0 solely to run tensor/autograd tests on Python 3.11 and 3.12. No TorchAudio, Coqui TTS or upstream model package is added for this CHI-095 component.

## Acceptance tests

Synthetic tests cover shape contracts, masking/pad zeroing, prior log-scale bounds, finite outputs, random-init reproducibility, input validation and gradient flow to embeddings, attention and output projection.

## Explicitly not implemented

No posterior encoder, audio-feature frontend, monotonic alignment/search, duration predictor, latent flow, stochastic sampling, waveform generator/vocoder, discriminator/loss stack, optimizer/training loop, dataset loader integration, checkpoint, inference adapter or speech output is included in CHI-095.

Rasa and ASSET-007 privacy/licensing/consent/data-quality gates remain separate. No dataset is read or training started by this milestone.
