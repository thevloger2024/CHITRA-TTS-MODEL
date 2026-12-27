# CHI-113 — From-scratch Hindi acoustic model and vocoder plan

**Architecture direction:** DEC-022 Candidate B — owner approved 2026-12-27.  
**Project:** MARK 39 / CHITRA TTS MODEL.  
**Status:** integration plan only; no final hyperparameters or training prescription are frozen.

## 1. System boundary

The first target remains local/offline Hindi `hi-IN` synthesis from Devanagari text. Every trainable model component must be CHITRA-authored and randomly initialised. No external TTS API, upstream implementation, pretrained TTS checkpoint or model-hub download is part of the design.

```text
INFERENCE
Hindi text
  -> Hindi normalizer / caller-reviewed token IDs
  -> CHI-095 text encoder + conditional prior
  -> duration/alignment-conditioned latent sequence
  -> [CHI-097-owned flow interface; C2 reservation must be honoured]
  -> CHITRA waveform generator
  -> local PCM WAV

TRAINING ONLY
paired, owner-approved Hindi text + waveform
  -> CHI-111 waveform-to-log-mel preprocessing
  -> CHI-096 posterior encoder
  -> alignment / duration supervision or estimator
  -> latent flow + reviewed model-level objective
  -> CHITRA waveform generator
  -> CHI-098 discriminator + masked adversarial / feature losses
```

Training-only audio encoders, posterior statistics, discriminators and target waveforms must not be required by the eventual inference graph. The inference graph must load local, versioned CHITRA artifacts and run with network access disabled.

## 2. Existing component contracts

| Component | Input | Output | Integration constraint |
|---|---|---|---|
| Hindi tokenizer bridge | Spoken normalized Hindi text + supplied vocabulary | Immutable token IDs, locale and segments | Caller owns vocabulary order/IDs; no final inventory freeze. |
| CHI-095 `TextEncoder` | Long token IDs `[B,T_text]` + int64 lengths | Hidden states, prior mean/log-scale and valid mask `[B,T_text,C]` | Vocabulary size and PAD ID are caller-supplied. |
| CHI-111 `LogMelAcousticPipeline` | Mono waveforms `[B,samples]` + int64 sample lengths | Log-mel `[B,T_audio,M]`, frame lengths and boolean mask | Explicit frontend config; optional immutable training-only stats supplied by caller. |
| CHI-096 `AudioPosteriorEncoder` | Acoustic features `[B,T_audio,M]` + lengths | Hidden states, posterior mean/log-scale, latent and mask | Feature channels and latent width must match reviewed graph config. |
| CHI-096 alignment | Scores `[B,T_text,T_audio]`, text/audio lengths | Detached monotonic hard path | Every valid audio frame is assigned once; each text unit receives a frame. |
| CHI-097 deterministic duration | Text hidden states + lengths | Per-token log-duration prediction | C2's reserved duration/flow scope is not edited by CHI-113. |
| CHI-099 stochastic duration | Text hidden states + lengths | Conditional log-duration distribution / integer samples | Current module is a bounded Gaussian baseline, not an invertible flow-based duration model. |
| CHI-096 `ChitraWaveformGenerator` | Latent sequence `[B,T,C]` + lengths | Waveform `[B,channels,samples]` + sample lengths | Upsampling rates are supplied by caller; exact final schedule is not selected. |
| CHI-098 discriminator/losses | Real/fake waveform tensors + valid lengths | Multi-scale logits/features and masked objectives | Training-only; synthetic contracts do not establish stable GAN training. |

## 3. Unimplemented interfaces and ownership guard

Current main does not contain `neural/latent_flow.py` or `neural/training_objectives.py`. The first is needed for the approved latent-variable path; the latter is needed to compose and weight the complete objective. Their corresponding code/test/workflow/architecture paths are reserved to C2.

CHI-113 therefore does **not**:
- add another latent flow, objective, duration predictor or variable-length batch collator;
- edit `duration_predictor.py`, `latent_flow.py`, `training_objectives.py`, `test_neural_duration_flow.py`, C2's neural training workflow or task docs;
- alter C1's Kaggle-preflight notebook, tests or workflow;
- update shared board/roadmap/registry/README or append-only global logs.

When the owner of the reserved interfaces provides a handoff, the integrator should first agree on function signatures, tensor layouts, mask semantics, log-determinant accounting, dtype/device behaviour, and exact output lengths. Do not infer the contract or duplicate the owner's work.

## 4. Configuration policy

The following remain caller/owner decisions and must not be silently frozen:
- final Hindi grapheme/phone inventory and token-ID order;
- waveform sample rate and target mono PCM format;
- STFT FFT/window/hop, centering/padding, mel count and frequency range;
- text hidden width, latent width, block count, attention heads and dropout;
- posterior and flow depth/kernel/coupling structure;
- duration limits and total-utterance duration control;
- waveform generator upsampling rates, residual block schedule and output channels;
- discriminator scales, receptive fields and loss coefficients;
- precision, optimiser, batch limits, learning-rate schedule and stopping criteria;
- desktop inference packaging and any later Android export.

Values already present in component constructors are testable prototype defaults only; they are not project-wide architecture decisions.

## 5. Required system-level software tests

After all reserved interfaces are available and a model assembly contract is approved, synthetic CPU tests should include:

1. **Shape and alignment:** valid text/audio masks, monotonic path coverage, output sample lengths exactly matching the supplied upsampling product.
2. **Padding invariance:** compare a short utterance alone and batched with a longer utterance at every valid output boundary; include non-zero layer biases.
3. **Invertibility:** forward/inverse flow round-trip, log-determinant sign/shape and finite-value checks.
4. **Objective:** masked terms exclude right-padding, each loss component has a finite scalar, and expected gradients reach each intended module.
5. **Random initialisation:** fixed seeds reproduce synthetic initialisation; no checkpoint/model download path exists.
6. **Checkpoint contract:** atomic local writes, manifest/hash checks, optimizer/scheduler/RNG restoration and no overwrite without explicit opt-in.
7. **Inference isolation:** the inference graph runs from local approved artifacts with network access unavailable and does not instantiate training-only posterior/discriminator modules.

These tests prove software contracts only. Real voice quality and identity require permitted data, training and human listening.

## 6. Training and inference separation

### Training path — not authorised by CHI-113

Requires owner-accepted dataset terms and rights, verified paired text/audio, leakage-safe splits, a fresh hardware/runtime preflight, approved hyperparameters and separate explicit run authorisation. No dataset import, training, cloud compute, checkpoint or audio generation occurs in this task.

### Inference path — not yet complete

Requires a complete trained checkpoint and local artifact manifest, text normalization/token-ID compatibility, explicit sample-rate/output config, duration/latent generation, waveform generator, deterministic output-length validation and network-disabled cold-start testing. There is no current trained CHITRA checkpoint or genuine CHITRA WAV to test.

## 7. Exit criteria for CHI-113

- Current code inventory, missing interfaces, reserved ownership, compute uncertainty, data/licence gates and current CI blocker are accurately documented.
- DEC-022 is treated as an architecture-direction approval, not final configuration approval.
- No source code, existing tests, model data, private records, third-party weights or shared coordination files are altered.
- The next source milestone is claimed only after C2 interface handoff and owner-gated compute/data decisions are available.

