# CHI-097 — Duration predictor foundation

**Direction:** DEC-022 / CHI-093 Candidate B, implemented in small CHITRA-owned increments.  
**Parent:** CHI-096 / PR #109.  
**State:** independent component prototype; no training or speech generation.

## Contract

The component accepts caller-supplied text hidden states with shape [batch, text_time, hidden_channels] and int64 text lengths. Padded hidden states must be zero. It returns per-token log1p(frame-count) predictions and an explicit valid-token mask. The component is independently configurable; it does not freeze hidden width, speaker conditioning, Hindi token IDs, acoustic frontend, sample rate or frame hop.

## Alignment-derived duration targets

The durations_from_alignment helper accepts the monotonic one-hot path produced by CHI-096. It checks finite binary values, exactly one assignment per valid audio frame, positive coverage of each valid text unit, monotonic text order, boundary coverage and zeroed padded regions. It returns int64 frame counts per text unit, with zero for padded tokens.

## Predictor and objective

A CHITRA-authored stack of masked temporal convolutional residual blocks predicts log1p(frame counts). Bias-bearing layers are masked at every valid-length boundary so a padded tail cannot leak activations into valid token outputs. Normalization is per time position, not across sequence length. Dropout is configurable.

duration_prediction_loss computes mean squared error between predicted values and log1p(target frame counts), excluding all padded text positions. Valid target durations must be positive integer frame counts.

## Inference conversion

log_durations_to_integer converts finite predictions to integer frame counts. Each valid text token receives at least one frame, the caller supplies a positive max_duration, padded tokens remain zero, and the upper bound is applied before expm1 to avoid overflow.

## Verification boundary

Synthetic CPU tensors only. Tests cover path validation, counts, mask semantics, batch-padding invariance with non-zero biases, objective masking, bounded conversion, invalid inputs and gradients.

The dedicated workflow installs CPU-only PyTorch 2.16.0 only for the neural component tests on Python 3.11 and 3.12. The base package remains dependency-free.

## Not included

No dataset import, audio feature extraction, speaker conditioning, actual optimization/training, optimizer/scheduler, checkpoint, generated WAV, audio-quality or speaker-identity assessment, production inference, Android implementation, GPU/cloud expenditure or release. This component does not demonstrate convergence or a working TTS model.
