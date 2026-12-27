# CHI-093 — CHITRA-owned Hindi TTS model architecture options

**Project:** MARK 39 — CHITRA TTS MODEL  
**Assessment date:** 2026-12-27  
**Status:** RESEARCH / PROPOSAL ONLY — no model architecture is approved by this document.  
**Scope:** Hindi-only `hi-IN`, Devanagari input, locally trained from random initialization, local/offline inference.

## 1. Executive recommendation

For the first genuinely CHITRA-owned neural prototype, evaluate a **custom, VITS-inspired joint text-to-waveform architecture** with a separately testable CHITRA waveform-generator/vocoder module. Implement all neural modules, loss functions, alignment logic, training loop and inference code in CHITRA-owned source; initialise every trainable parameter randomly. Use the VITS paper only as a scientific reference for latent-variable learning, monotonic alignment and duration modelling—not as an upstream implementation, dependency, checkpoint or weight source.

Keep a **custom FastSpeech-2-style acoustic model plus independent custom vocoder** as the comparison path. It is more modular and provides explicit duration, pitch and energy controls, but needs reliable aligned duration targets. The original FastSpeech 2 method conditions on extracted duration, pitch and energy values; that is useful only after those targets are reliable for the accepted Hindi corpus.

This is a recommendation for a small, reversible prototype—not an approved final architecture, training run, model identity or release decision. The exact graph, token IDs, sample rate, feature configuration, model size, loss weights and runtime must remain unset until the owner reviews the prototype and the hardware/data feasibility evidence.

## 2. Non-negotiable implementation boundary

The following are required for any implementation arising from this proposal:

1. All model source code must be authored in the CHITRA repository. Do not copy or vendor upstream VITS, FastSpeech 2, HiFi-GAN, Coqui or other TTS source implementations.
2. All trainable weights must start from random initialization. Do not download, wrap, fine-tune, distil from or silently initialise from a third-party pretrained TTS model.
3. The neural acoustic model and vocoder must be CHITRA components, not a service or a wrapper around an external synthesis engine. A separate dataset/import utility is not the production model.
4. Research papers may inform mathematical design; their code, weights, configuration files and trained speakers are not imported by this proposal.
5. The inference path remains local/offline. No hosted TTS API, cloud inference, online fallback, telemetry or hidden model download.
6. The active language contract remains Devanagari Hindi (`hi-IN`) only. Do not expand to English, Hinglish, Romanized Hindi or other language packs as part of this model milestone.
7. Keep all private recordings, transcripts, permission evidence, tokens, embeddings, checkpoints, model weights and generated private speech outside Git.
8. A Rasa baseline speaker is not ASSET-007. Do not use or relabel its checkpoint as the target speaker.
9. Do not claim a trained model, usable checkpoint, genuine WAV, speaker identity, naturalness or device support until it has been executed and independently reviewed.

## 3. Candidate A — custom two-stage acoustic model + custom vocoder

### Proposed graph

```text
Devanagari Hindi text
        |
        v
Existing CHITRA Hindi normalizer
        |
        v
Frozen, reviewed CHITRA grapheme/phone token inventory
        |
        v
Custom text encoder
        |
        +---- custom duration predictor <---- verified phone/akshara durations
        +---- custom pitch predictor    <---- pitch targets
        +---- custom energy predictor   <---- energy targets
        |
        v
Length regulator / prosody conditioning
        |
        v
Custom acoustic decoder (e.g. mel representation)
        |
        v
Custom waveform generator / vocoder
        |
        v
Validated local PCM WAV
```

FastSpeech 2 is a useful research reference because it predicts speech in parallel and conditions its variance adaptor with duration, pitch and energy extracted from the training waveform. That makes duration and prosody controllable, but it creates a data requirement: the duration/pitch/energy targets must be accurate and reproducible. A target made from guessed word boundaries is not acceptable.

**Advantages**
- Acoustic model and vocoder can be tested independently.
- Duration, pitch and energy pathways are explicit and can later support controlled rate/prosody.
- Failures can be isolated to text encoding, duration, acoustic decoding or waveform generation.

**Risks / gates**
- Requires reliable phone/akshara-level duration alignment; utterance transcripts alone are insufficient.
- The current Hindi G2P/lexicon is partial and needs native-speaker review before a phoneme vocabulary is frozen.
- Pitch and energy extraction must be validated for the chosen sampling and segmentation rules.
- A two-stage training schedule adds model hand-off and vocoder-matching risks.

**Assessment:** a credible fallback if alignment tooling and labels become reliable; not the lowest-risk first experiment while precise duration labels remain unavailable.

## 4. Candidate B — custom joint latent acoustic model + CHITRA waveform generator

### Proposed graph

```text
TEXT PATH — TRAINING AND INFERENCE
Devanagari Hindi text
        |
        v
Existing CHITRA Hindi normalizer
        |
        v
Frozen, reviewed CHITRA grapheme/phone token inventory
        |
        v
Custom text encoder / conditional prior
        |
        +---------------------- token-level prior statistics --------------------+
        |                                                                       |
        |                                                                TRAINING ONLY
        |                                                                       |
        |                                      +--------------------------------+
        |                                      v
        |                     Monotonic alignment search (MAS)
        |                                      ^
        |                                      |
        |                         posterior latent z + valid masks
        |                                      ^
        |                                      |
        |                         Custom posterior encoder
        |                                      ^
        |                                      |
        |                        paired training audio features
        | 
        +--> Inference duration predictor
                  ^
                  |
         Training duration targets derived from alignment path
                  |
                  v
         Expanded text-conditioned prior
                  |
                  v
         Latent sampling / flow transformation
                  |
                  v
         CHITRA waveform generator / vocoder
                  |
                  v
         Validated local PCM WAV

TRAINING OBJECTIVES
- MAS consumes BOTH the text-conditioned prior statistics and posterior latent z.
- Its monotonic path expands the text prior and supplies duration targets.
- The posterior latent and aligned prior are compared through the flow/latent objective;
  the posterior latent also conditions waveform-decoder training.

INFERENCE PATH
- No audio or posterior encoder is present at inference.
- The duration predictor expands the text prior; a latent is sampled and passed
  through the inverse flow before the CHITRA waveform generator emits the WAV.
```

VITS is a research reference for a single-stage parallel approach using variational inference, normalizing flows, adversarial learning and a stochastic duration predictor. Its paper describes a learned monotonic alignment between text units and speech latents. This is relevant because it does not require CHITRA to treat the existing estimated ASSET-007 word timestamps as training truth.

The waveform generator should be an explicitly separated CHITRA module even if it is jointly trained with the acoustic/latent model. HiFi-GAN research shows why periodic patterns matter in waveform generation and studies multi-period discrimination. CHITRA may evaluate a custom periodic/multi-scale discriminator design, but must implement it independently and train it from random initialization. This document does not approve importing the upstream generator, discriminators, code or weights.

**Advantages**
- Text/audio alignment can be learned inside the training objective instead of relying entirely on externally supplied phone durations.
- The acoustic/latent and waveform generation stages can be optimised together.
- A single-speaker Hindi baseline can be trained from scratch on paired text/audio after data acceptance.

**Risks / gates**
- More difficult optimisation and debugging than Candidate A; alignment collapse, posterior/prior mismatch and unstable adversarial training need explicit diagnostics.
- Training needs validated audio/text pairs, a reproducible split and suitable compute; a CPU one-epoch/8+2-sample smoke run is only a pipeline check.
- Explicit pitch, emotion, breathing and streaming controls are not automatically provided. Do not expose them until separate modules and audible tests exist.
- The model is not suitable for ASSET-007 until that speaker's data, consent, provenance and training-use rights are independently resolved.

**Assessment:** preferred first *research prototype* because the currently documented Rasa baseline provides paired utterance text/audio, while the target-speaker pilot does not provide trustworthy phone-level timings. This preference is conditional and must be approved by the owner before implementation.

## 5. Data and speaker feasibility

### Rasa female-neutral baseline — separate speaker only

The public AI4Bharat Rasa dataset card currently lists a Hindi female subset of **27.05 hours and 15,107 utterances**, mono 48 kHz audio, and a CC-BY-4.0 licence. The Hugging Face page also states that the user must agree to share account information/conditions before accessing the files. The owner must personally accept those conditions in the owner's account and perform the import privately. Do not access through another identity, bypass the gate, or ask for the access token in chat.

Rasa may support a first neutral Hindi baseline after:
- owner-side access acceptance and local authenticated import;
- complete revision/manifest/hash/audio/text/split verification;
- speaker and use-term review;
- duplicate-source and transcript/normalization checks;
- a leakage-safe train/validation/test split, preferably session/source-aware;
- tokenizer inventory and held-out Hindi pronunciation preflight.

A model trained on the Rasa female speaker remains **Rasa baseline (not ASSET-007)**.

### ASSET-007 — separate target-speaker path

The current private pilot is approximately 34.29 seconds from one session, with estimated word times, transcript disagreements and unresolved rights/provenance gates. It is not sufficient for training or adaptation. Do not use it for a neural training experiment or create target-speaker weights from it. Obtain substantially more clean multi-session source recordings, exact human-verified transcripts/alignment and purpose-specific permission before any target-speaker work.

## 6. Compute and environment gates

The last recorded owner-PC preflight (2026-12-26) found Windows 11, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM, no NVIDIA GPU/CUDA and no PyTorch in the contract environment. The pinned legacy Coqui VITS profile requires a separate Python 3.10/3.11 environment; this is not evidence that CHITRA's custom model dependency stack has been selected or installed.

Before implementation/training, record:
- actual CPU/GPU model, VRAM, driver, CUDA and free disk from the machine on which training will run;
- an approved, isolated PyTorch/TorchAudio version profile for the custom code;
- a tiny random-initialised forward/backward smoke test with measured peak memory;
- one short, owner-approved training trial on a legally accepted corpus, with time/step, memory and validation diagnostics;
- whether the selected target runtime is desktop-only initially or has a feasible Android export path.

Do not use the existing 8-train/2-validation CPU smoke allowance as evidence of useful model training. No full training run, cloud GPU charge, dataset transfer or remote artifact publication is authorised by CHI-093.

## 7. Proposed acceptance sequence

| Gate | Deliverable | Pass criteria |
|---|---|---|
| G0 | Owner architecture decision | Candidate A or B explicitly approved; no silent final selection |
| G1 | Frozen Hindi input contract | Reviewed grapheme/phone inventory, versioned IDs, normalizer and held-out text tests |
| G2 | CHITRA model source | Every trainable module authored in this repo; random-init assertion; no upstream TTS code/weights |
| G3 | Tensor/gradient smoke | Shape, masking, padding, alignment, finite-loss, deterministic seed and gradient-flow tests pass on a tiny synthetic batch |
| G4 | Dataset preflight | Owner-approved Rasa import (baseline only), integrity checks, speaker/rights evidence and leakage-safe splits pass |
| G5 | Tiny real-data overfit | Loss finite/decreasing on a deliberately tiny approved subset; checkpoint write/read and resume validated |
| G6 | Baseline training/evaluation | Full approved train/validation run, held-out intelligibility/pronunciation/audio metrics and human listening |
| G7 | Offline inference | Cold-start with network disabled, local artifact hashes pass, real Hindi PCM WAV generated and reviewed |
| G8 | ASSET-007 target path | Separate dataset sufficiency, transcript/alignment and permission gates pass before any target-speaker training/adaptation |
| G9 | Android | Only after desktop model/inference acceptance: native Kotlin/Compose, fully local graph, physical-device airplane-mode test |

Every gate is PLANNED until its command, environment, artifacts and result are recorded. A synthetic batch passing does not prove real training or speech quality.

## 8. Owner decision required before neural model implementation

**Recommendation:** approve Candidate B only as the first small prototype, while keeping Candidate A as a comparison/fallback if joint training is unstable. The intended implementation would be original CHITRA code, random initialisation, its own Hindi input pipeline, alignment/latent modules and a custom waveform generator; no external pretrained TTS checkpoint or source implementation.

This proposal intentionally does **not** freeze token IDs, hidden dimensions, layers, FFT/hop/sample rate, exact loss weights, PyTorch/TorchAudio versions, GPU requirement or Android deployment target. Those must be set after owner approval and a small, measured prototype.

## 9. Research references

1. Kim, Kong & Son (2021), *Conditional Variational Autoencoder with Adversarial Learning for End-to-End Text-to-Speech* (VITS), PMLR 139, 5530–5540: https://proceedings.mlr.press/v139/kim21f.html
2. Ren et al. (2020), *FastSpeech 2: Fast and High-Quality End-to-End Text to Speech*: https://arxiv.org/abs/2006.04558
3. Kong, Kim & Bae (2020), *HiFi-GAN: Generative Adversarial Networks for Efficient and High Fidelity Speech Synthesis*, NeurIPS 33: https://papers.nips.cc/paper_files/paper/2020/hash/c5d736809766d46260d816d8dbc9eb44-Abstract.html
4. AI4Bharat, *Rasa dataset card*: https://huggingface.co/datasets/ai4bharat/Rasa (the owner must accept the access conditions before private data import; public card reports CC-BY-4.0 and Hindi female subset statistics).

## 10. Explicit non-completion statement

CHI-093 is an architecture research/proposal artifact only. No model architecture has been adopted, no neural model source was written, no dependency was installed, no dataset was downloaded/imported, no training/inference was run, no checkpoint or audio was generated, and no other MARK repository was accessed.
