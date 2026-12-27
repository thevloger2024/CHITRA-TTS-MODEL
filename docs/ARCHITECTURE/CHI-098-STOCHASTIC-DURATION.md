# CHI-098 — Conditional stochastic duration distribution

**Direction:** DEC-022 / CHI-093 Candidate B; original CHITRA source only.  
**Parent components:** CHI-095 text encoder, CHI-096 alignment, CHI-097 deterministic duration baseline.  
**State:** isolated prototype implementation; synthetic validation only.

## Purpose and boundary

CHI-098 adds a stochastic alternative to CHI-097 deterministic token-duration estimates. It conditions a per-token diagonal Gaussian distribution on CHI-095 text hidden states. Random variables represent log1p(audio-frame count) for each valid text token.

This is a deliberately bounded distribution baseline. It is not a complete VITS-style stochastic duration predictor, not an affine-flow implementation, and not evidence of a trained model.

## Distribution

For each valid token representation h_i, the CHITRA network predicts a mean mu_i(h_i) and bounded log standard deviation ell_i(h_i). In transformed space:

    y_i = log(1 + d_i)
    y_i | h_i ~ Normal(mu_i, exp(2 * ell_i))

The objective is the mean diagonal-Gaussian negative log likelihood in log-duration space:

    L_dur = mean_valid[
        0.5 * ((y_i - mu_i) / exp(ell_i))^2
        + ell_i
        + 0.5 * log(2*pi)
    ]

This is a continuous Gaussian objective on transformed integer frame counts. It is not an exact discrete probability mass over integer durations.

## Sampling contract

With temperature tau, valid token samples are drawn using a caller-controlled random generator:

    y_hat_i = mu_i + tau * exp(ell_i) * epsilon_i
    epsilon_i ~ Normal(0, 1)

The sampled log duration is clamped before exponentiation, then converted to an integer frame count in [1, max_duration]. Padded tokens always return zero. temperature=0 selects the conditional mean without sampling noise. A fixed PyTorch generator seed makes CPU synthetic sampling reproducible.

Each token is sampled independently conditioned on its text state. This milestone does not enforce a global utterance-duration budget, speaking-rate control, cross-token duration covariance, or target total frame count.

## Numerical and padding safeguards

- Input hidden states and valid output parameters must be finite.
- Lengths are explicit int64 vectors; padded hidden states and padded output parameters must be zero.
- Temporal convolution and normalization blocks re-apply the mask after every bias-bearing stage.
- Log standard deviation is clamped to [-5, 2].
- Log durations are clamped to [0, log1p(max_duration)] before expm1, preventing exponential overflow.
- Valid samples are at least one frame; padded samples remain zero.

## Verification

The dedicated CPU-only neural workflow tests Python 3.11 and 3.12 with optional PyTorch 2.16.0. Synthetic tests cover distribution shapes, finite values, masking, batch-padding invariance with non-zero convolution biases, gradients, masked Gaussian NLL, invalid targets, seeded sampling reproducibility, temperature-zero sampling, positive integer output and maximum-duration bounds.

The dependency-free base package is unchanged. No TorchAudio, upstream TTS code, pretrained checkpoint or external model runtime is introduced.

## Explicit non-goals

No private Rasa or ASSET-007 data access/import, training, optimizer, checkpoint, real audio feature extraction, generated WAV, speaker adaptation, speaker-identity evaluation, production inference, Android port, cloud compute or release is part of CHI-098.

The conditional latent flow and the more expressive flow-based stochastic-duration design remain separate model work. Final sample rate, feature hop, acoustic frontend, token IDs and model dimensions remain unfrozen.
