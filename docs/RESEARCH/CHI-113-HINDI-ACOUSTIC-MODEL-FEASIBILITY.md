# CHI-113 — CHITRA-owned Hindi acoustic model and vocoder feasibility

**Project:** MARK 39 — CHITRA TTS MODEL  
**Date:** 2026-12-27  
**State:** RESEARCH / FEASIBILITY PROTOTYPE — not a model implementation, training authorisation, or release decision.  
**Decision reference:** [DEC-022 — CHITRA custom VITS-inspired architecture](../DECISIONS/DEC-022-CHITRA-CUSTOM-VITS-INSPIRED-ARCHITECTURE.md)

## 1. Executive result

DEC-022 approves Candidate B as the architectural direction: an original CHITRA joint latent/acoustic Hindi TTS model with a separately testable CHITRA-authored waveform generator. That approval does not freeze the final graph, model dimensions, acoustic feature preset, loss weights, runtime, training corpus, or deployment hardware.

The repository already contains several individually tested neural components and a configurable waveform-to-log-mel preprocessing path. It does **not** yet contain a complete, integrated, trainable CHITRA acoustic model. In particular, the latent-flow and model-level training-objective interfaces are not present on current main and remain within C2's reserved workstream. CHI-113 does not implement or alter those paths.

**Feasibility status:**
- Architecture direction: APPROVED by DEC-022.
- Component prototypes: PARTIALLY IMPLEMENTED and synthetic-tested.
- End-to-end model graph and objective: INCOMPLETE.
- Compute/training feasibility: NOT VERIFIED on the intended machine.
- Rasa baseline data readiness: OWNER-GATED; no import performed here.
- ASSET-007 training readiness: BLOCKED by current data sufficiency, alignment, session and rights evidence.
- Real training, checkpoint, genuine WAV, local inference and Android: NOT ESTABLISHED.

## 2. Current CHITRA component audit

The audit is against main `5da4087fb87e50bf73df628daf6f68c54e47cdbd` (2026-12-27). It records source presence, not a claim that the full model is integrated.

| Area | Current source / milestone | Current boundary |
|---|---|---|
| Hindi text normalization and tokenization | `language/text_tokenizer.py`, CHI-107/110 | Spoken-form normalization and caller-selected Hindi character IDs. Final reviewed phonetic inventory/IDs are not frozen. |
| Text encoder / conditional prior | `neural/text_encoder.py`, CHI-095 | Synthetic-tested token embedding, masked contextual blocks and per-token Gaussian prior parameters. |
| Acoustic frontend | `neural/acoustic_frontend.py`, CHI-106 | Caller-configured STFT/mel transform; no final sample-rate/FFT/hop/mel preset. |
| Acoustic preprocessing | `neural/acoustic_pipeline.py`, CHI-111 | Joins frontend and optional caller-provided training-only feature statistics. Does not fit statistics or inspect splits. |
| Feature normalization | `neural/feature_normalization.py`, CHI-109 | Streaming valid-frame statistics and masked normalize/denormalize operations. |
| Audio posterior encoder | `neural/posterior_encoder.py`, CHI-096 | Synthetic-tested posterior mean/log-scale/latent from caller-provided feature tensors. |
| Monotonic alignment | `neural/alignment.py`, CHI-096 | Deterministic maximum-path alignment over explicit text/audio lengths. |
| Duration modules | `neural/duration_predictor.py`, CHI-097; `neural/stochastic_duration.py`, CHI-099 | Existing deterministic and bounded conditional Gaussian duration prototypes; not a complete flow-based stochastic duration model. |
| Waveform generator | `neural/vocoder.py`, CHI-096 | Original CHITRA latent-to-waveform prototype with caller-supplied upsampling schedule; not trained or quality-evaluated. |
| Waveform discriminator / adversarial losses | `neural/discriminator.py`, `neural/adversarial_losses.py`, CHI-098 | Synthetic tensor/gradient contracts; not evidence of stable adversarial training. |
| Latent flow | `neural/latent_flow.py` | **Not present on main.** Its implementation and related contracts are reserved to C2; do not create or modify it under CHI-113. |
| Model-level training objective | `neural/training_objectives.py` | **Not present on main.** Its implementation/test paths are reserved to C2; do not create or modify them under CHI-113. |
| Complete model assembly / training / inference | No accepted end-to-end assembly contract on main | Still requires explicit integration, deterministic checkpoint/resume and local inference acceptance. |

A module being importable or passing synthetic tensor tests does not establish a trained voice, stable optimiser behaviour, convergence, intelligibility, speaker identity, real-time factor or speech quality.

## 3. Proposed graph and data flow

The approved direction can be represented as the following staged graph:

```text
Devanagari Hindi (hi-IN)
    -> existing normalizer + caller-reviewed token vocabulary
    -> CHI-095 text encoder / conditional prior
    -> monotonic text-audio alignment + duration conditioning
                                         ^
                                         |
training audio -> CHI-111 log-mel pipeline -> CHI-096 posterior encoder
                                         |
                                         v
                                latent transformation / flow
                                         |
                                         v
                               CHI waveform generator
                                         |
                                         v
                                  local PCM WAV

Training-only: CHI discriminator + masked adversarial / feature losses
```

The graph is incomplete until the C2-owned flow/objective interfaces are integrated and the model's complete tensor, mask, length and loss contracts are reviewed. Inference must not require training audio or the posterior encoder.

## 4. Compute feasibility — what can and cannot be concluded

### Known repository estimator

CHI-094 already provides an architecture-neutral memory and PCM-storage estimator in `prototype/python/chitra_tts/training_budget.py`. It accepts explicit assumptions for:
- parameter count and bytes per parameter;
- optimiser-state bytes and gradient bytes per parameter;
- activation memory or activation bytes per sample and batch size;
- workspace bytes, safety factor and caller-reported available memory;
- aggregate duration, sample rate, channel count, bit depth and storage margin for uncompressed PCM.

Its default 16 bytes/parameter is only a planning assumption (FP32 parameters 4 + FP32 gradients 4 + two FP32 Adam moments 8). It is not a framework guarantee. The utility withholds peak/capacity assessment when activation memory is not supplied. A reported arithmetic fit is not a training-success guarantee.

### Current limits

No defensible complete-model parameter count or peak VRAM estimate is recorded because:
1. the full graph is not yet assembled;
2. final hidden/latent widths, block counts and vocoder upsampling schedule are not frozen;
3. the latent-flow and full objective components are outstanding;
4. activations/workspace depend on actual padded batch shapes, precision, optimiser and framework behaviour;
5. intended training hardware has not been freshly inspected or benchmarked for this model.

The last recorded owner-PC preflight (2026-12-26) reported Windows 11, 12 logical CPU cores and 31.59 GiB RAM, with no NVIDIA GPU/CUDA and no PyTorch in that contract environment. This is a **historical observation only**, not a current machine probe. Refresh it on the intended machine before making a compute decision.

### Required reproducible compute gate

Before any real-data experiment:
1. Record the actual CPU/GPU model, VRAM, driver, CUDA visibility, free RAM and free disk on the intended host.
2. Record the exact isolated Python/PyTorch profile; do not alter the dependency-free base package or assume Coqui's legacy runtime is the custom model runtime.
3. Instantiate the reviewed, random-initialised CHITRA graph with a synthetic batch only; report exact trainable parameter count and tensor dimensions.
4. Run one bounded forward/backward pass with explicit lengths/masks and record elapsed time and measured peak memory on the intended device.
5. Compare the measurements with the CHI-094 estimate; document what the estimate omits and apply a separately justified safety margin.
6. Do not start a hosted GPU session, upload data or incur spend as part of this feasibility task.

Until those measurements exist, compute feasibility is **UNKNOWN**, not PASS or FAIL. No steps/second, epochs/day, real-time factor or model-fit claim is made.

## 5. Data, provenance and licence feasibility

### Rasa Hindi female-neutral baseline

The existing CHI-093 research record reports the public AI4Bharat Rasa dataset card's Hindi female subset as 27.05 hours / 15,107 utterances and notes gated account/data-access conditions and CC-BY-4.0 metadata. These are public-card facts recorded in the repository, not a fresh download or independent legal opinion.

Before use, the owner must personally review and accept the current source terms in the owner's account, then import the approved subset privately. The private preflight must establish the exact dataset revision, source hashes, file integrity, transcript/normalizer compatibility, speaker identity, duplicate handling, licence/provenance and leakage-safe train/validation/test splits. Confirm that the licence and any separate dataset terms permit the proposed training, derivative weights, intended distribution and commercial use before proceeding. A public licence label alone is not sufficient legal review.

Rasa remains a **separate baseline speaker**. A Rasa result must never be named, marketed or evaluated as ASSET-007.

### ASSET-007 target speaker

The current project record describes only an approximately 34.29-second, one-session pilot with estimated word timings, transcript/alignment disagreements and unresolved provenance/rights evidence. This is not sufficient for target-speaker training or adaptation. No ASSET-007 audio, transcript, credentials or permission evidence was accessed for CHI-113.

The target-speaker route remains blocked until the owner has a substantially larger, clean multi-session set, human-verified transcripts/word alignment, session-disjoint splits, provenance and purpose-specific training/voice rights.

### Privacy boundary

Do not commit recordings, exact transcripts, access tokens, embeddings, checkpoints, weights, private manifests, permission evidence or generated private speech. Use aggregate duration/count inputs only where the owner has approved those aggregate facts for reporting.

## 6. Architecture and licensing constraints

- Keep the product contract Hindi `hi-IN`, Devanagari input only.
- Author every model module, flow, objective, training routine and waveform generator in CHITRA. Research papers may inform mathematics; no upstream TTS implementation may be copied, vendored, wrapped or used as an initialisation source.
- Initialise all trainable tensors from random values for CHITRA experiments. No third-party TTS checkpoints or pretrained weights.
- Keep inference local/offline, with no hosted TTS fallback, hidden downloads or telemetry.
- Keep Rasa baseline and ASSET-007 target-speaker work separate.
- Do not freeze vocabulary IDs, sample rate, FFT/hop, mel bins, model width, loss weights, optimiser or Android target in this feasibility note.
- Do not touch C2's reserved CHI-097 latent-flow/training-objective paths or variable-length batching paths, nor C1's CHI-105 Kaggle-preflight paths.

## 7. Gates and explicit acceptance evidence

| Gate | Required evidence | State |
|---|---|---|
| G0 — architecture direction | Owner-approved DEC-022 Candidate B | PASS — direction only |
| G1 — component inventory | Main source-path audit and owner/path-reservation check | PASS — this report |
| G2 — full model graph | Reviewed interfaces including reserved flow/objective hand-off | BLOCKED — C2 workstream / integration pending |
| G3 — synthetic graph smoke | End-to-end forward/backward, masks, finite losses, gradients, deterministic random init | NOT RUN for a complete graph |
| G4 — measured compute | Fresh host probe and measured bounded forward/backward peak memory/time | NOT RUN |
| G5 — dataset acceptance | Owner-approved source terms, private import, validation, transcripts and splits | NOT RUN |
| G6 — tiny real-data overfit | Separately authorised and bounded real-data run with private checkpoint/resume validation | NOT AUTHORISED |
| G7 — full training/evaluation | Approved compute/data, held-out Hindi and human listening | NOT AUTHORISED |
| G8 — offline inference | Network-disabled local cold start and reviewed genuine PCM WAV | NOT RUN |
| G9 — ASSET-007 adaptation | Separate multi-session data and rights gates | BLOCKED |
| G10 — Android/release | Desktop model and offline inference accepted first | NOT READY |

A gate changes state only when its command, host, commit, artifacts (kept private where required) and actual result are recorded. Synthetic tests do not advance data, training, audio-quality or speaker-identity gates.

## 8. Current CI evidence and repository blocker

On current main at the audit point:
- CHI-111 log-mel pipeline run #5 / [52073086769](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52073086769): both Python 3.11 and 3.12 jobs passed; each ran 11/11 synthetic tests.
- Base Python contract run #287 / [52073086820](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52073086820): Python 3.10 and 3.12 both fail at compileall before unit tests because C1/owner-owned `prototype/python/tests/test_kaggle_synthetic_cuda_preflight.py` has an unclosed `NOTEBOOK = (` at line 8.
- Kaggle preflight workflow run #31 / [52073085400](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52073085400) has no executable jobs. The malformed notebook/test/workflow remain outside CHI-113's scope.

The focused acoustic-pipeline success is not a green full-repository suite. CHI-113 does not repair or modify C1's paths.

## 9. Reproducibility inputs for the next compute review

Use the existing CHI-094 estimator only after the graph/config and device facts are supplied. The minimum report input set is:

- exact source commit and model component versions;
- trainable parameter count and precision bytes;
- optimiser-state and gradient assumptions;
- actual batch size, sequence lengths and padded tensor shapes;
- measured activation peak and workspace allowance;
- measured device memory and a documented safety factor;
- aggregate audio duration, feature sample rate and PCM format, with storage margin;
- explicit unknowns and components excluded from the estimate.

Do not infer these values from the DEC-022 reference architecture, a paper's benchmark, or the historical owner-PC snapshot.

## 10. References

- Repository decision: `docs/DECISIONS/DEC-022-CHITRA-CUSTOM-VITS-INSPIRED-ARCHITECTURE.md`.
- Existing architecture analysis: `docs/RESEARCH/CHITRA_OWNED_MODEL_ARCHITECTURE_OPTIONS_2026-12-27.md`.
- CHI-094 estimator and caveats: `docs/RESEARCH/COMPUTE_DATA_FEASIBILITY.md`.
- Kim, Kong & Son (2021), [VITS, PMLR](https://proceedings.mlr.press/v139/kim21f.html).
- Ren et al. (2020), [FastSpeech 2](https://arxiv.org/abs/2006.04558).
- Kong, Kim & Bae (2020), [HiFi-GAN, NeurIPS](https://papers.nips.cc/paper_files/paper/2020/hash/c5d736809766d46260d816d8dbc9eb44-Abstract.html).
- AI4Bharat, [Rasa dataset card](https://huggingface.co/datasets/ai4bharat/Rasa) — owner must independently re-check current access and licence terms.

---

**Conclusion:** CHITRA has a credible custom architecture direction and a useful set of tested component prototypes, but complete-model, compute, data, training and speech-generation feasibility are not established. The next implementation step must wait for the reserved flow/objective interfaces and the owner-controlled data/compute gates.
