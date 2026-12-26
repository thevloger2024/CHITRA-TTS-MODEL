# Model Registry

## Current synthesis runtime
**None.** No trained checkpoint or synthesis backend is active. DEC-019 approves a first training recipe only: Hindi-female neutral VITS from random initialization. Dataset access and training have not yet completed; this is not a runtime model.

| Model / runtime | Historical purpose | Current state |
|---|---|---|
| AI4Bharat IndicF5 | Former first Hindi reference-conditioned proof-of-concept candidate | RETIRED from active CHITRA implementation by DEC-011 on 2026-12-26. No backend, downloader, active dependency or Android integration remains. Historical details are retained in the archived reassessment and original changelog. |
| Bodhan AI / AI4Bharat Indic-Speak | Historical comparison candidate | NOT SELECTED. Not an automatic replacement or fallback. |
| Piper / F5-TTS / XTTS and alternatives | Earlier research comparisons | NOT SELECTED. No runtime dependency or active integration. |

## Future candidate acceptance record
Before any model is added, record:
- exact model and source repository, commit/revision and publisher;
- Hindi text and pronunciation support;
- target-speaker reference-conditioning contract, if required for ASSET-007;
- model/code/dataset/voice licences, gated-access terms and redistribution limits separately;
- dependency/runtime closure, supported Python/device platforms and offline operation;
- artifact file list, exact sizes and SHA-256 values;
- model quality and owner listening acceptance plan;
- explicit owner approval and rollback strategy.

Model weights and local manifests must never be stored in normal Git history. Never infer speaker rights from a model licence.

## Dataset preparation status
The private voice dataset utility is model-independent and does not select, download or invoke a model. Preparing audio or a manifest does not approve a backend, conditioning, adaptation, fine-tuning or training. The active model selection remains **None**.

## Training status — 2026-12-26
No training job has run. The synthesis runtime remains **None**. DEC-019 selects a local VITS-from-random-initialization recipe for a Hindi-female neutral baseline only; the gated Rasa audio has not been imported and no checkpoint exists. The 34.29-second ASSET-007 pilot with unverified labels is not a sufficient scratch-training corpus. Do not infer readiness from scripts or metadata alone.
## In-house Hindi model direction — 2026-12-26

The owner has approved **designing a CHITRA-owned Hindi-only acoustic model and vocoder**. This is approval for the in-house engineering direction, not for a third-party model candidate. A VITS-from-scratch training recipe and data importer have since been added for a separate Rasa female-neutral baseline. There is still no trained checkpoint, deployable runtime adapter or generated sample. The proposed stages are a Hindi phone encoder, duration/prosody module, acoustic decoder and waveform vocoder; see docs/HINDI_ONLY_TTS_BLUEPRINT.md.

The actual architecture and training run remain blocked until the Hindi phone inventory/G2P is reviewed, the private corpus is sufficiently large and accurately transcribed, a session-aware held-out split exists, and ASSET-007 training-use permission/provenance is rechecked. IndicF5 stays RETIRED; no Indic-TTS, Indic-Speak, Piper, Android system TTS or multilingual fallback is integrated.


## DEC-019 training recipe

| Component | Purpose | Current state |
|---|---|---|
| VITS, random initialization | First Hindi-female neutral baseline | SELECTED FOR TRAINING; no checkpoint |
| AI4Bharat Rasa Hindi / female / neutral | Training corpus | GATED; owner acceptance and authenticated import pending |
| Coqui TTS 0.22.0 | Local training toolkit | Optional dependency; no runtime service |
| ASSET-007 | Owner's target speaker identity | Separate future adaptation; current 36.6-second reference is insufficient |

The Rasa speaker is not ASSET-007. Never conflate the baseline voice with the target identity.
## Inference façade note — 2026-12-26

The new `InferenceEngine` is model-neutral orchestration code only. It is **not** a selected model, checkpoint, runtime or synthesis backend and does not change the active model selection above (None). An injected provider must pass the separate owner approval, licence/provenance, ASSET-007 rights, full local artifact verification and offline-runtime gates before it can be used. Test doubles are confined to unit tests.

## External research candidate — DEC-018 (2026-12-26)

| Candidate | Scope | Current state |
|---|---|---|
| Maya 2 Native (`maya-research/maya2-native`) | Owner-approved public-source evaluation as a Hindi reference-conditioning comparison only | **EVALUATION ONLY; NOT SELECTED.** No weights, source, dependencies or adapter downloaded/imported. Not a fallback and not the CHITRA product model. |

Reviewed inference source revision: `MayaResearch/maya2-native` main at `c6b376868e268551d065c4206193e96257bef4a1`. Checkpoint release is listed as 1.0; its immutable Hugging Face revision and per-file hashes are not yet recorded. The model card declares Apache-2.0 for weights/code and lists Qwen3 (Apache-2.0), Mimi (CC-BY-4.0) and SpeechBrain ECAPA (Apache-2.0); full dependency/license and training-data provenance review remains open.

The external candidate screen does not change the active synthesis runtime (**None**), the owner-approved in-house Hindi-only VITS training direction, DEC-015's prohibition on importing third-party checkpoints, or CHITRA's Hindi-only input/voice contract. See [Maya 2 Native evaluation](../RESEARCH/MAYA2_NATIVE_EVALUATION_2026-12-26.md) and DEC-018. No acquisition or inference may begin before a separate written adoption decision.

## Local inference adapter status — DEC-020

| Component | State | Boundary |
|---|---|---|
| Coqui VITS adapter | Implemented as optional local provider | Hindi hi-IN, Devanagari character-input, ASSET-007 only |
| Local permission + SHA-256 artifact gates | Implemented; fake-pack contract tests | Owner evidence must still be supplied and reviewed |
| ASSET-007 checkpoint | Not supplied | No active real synthesis model |
| Real speech generation / naturalness / speaker similarity | Blocked / not tested | Requires a permitted local checkpoint and real-audio review |

The gated Rasa female-neutral baseline remains a separate speaker and must never be presented as ASSET-007.

## Local inference adapter status — 2026-12-26 (DEC-020)

| Component | State | Boundary |
|---|---|---|
| Coqui VITS local adapter | Implemented in prototype/python/chitra_tts/backends/coqui_vits.py | Lazy-loads Coqui TTS 0.22.0 using local files only; supports the ASSET-007 pack contract |
| ASSET-007 VITS checkpoint | Not present / blocked | Must be trained or adapted from permitted same-speaker material and kept outside public Git |
| Rasa Hindi-female-neutral VITS | Separate baseline only | Different speaker; not accepted or substituted as ASSET-007 |
| Local model metadata + SHA-256 manifest | Implemented | Verifies checkpoint, config, metadata and permission declaration before loading |
| Real voice generation | Blocked | Requires a valid local ASSET-007 checkpoint, verified permission evidence and installed compatible runtime |

## Hindi-only VITS training text preprocessing — 2026-12-26

| Component | State | Boundary |
|---|---|---|
| Hindi training text normalizer | Implemented in `prototype/python/chitra_tts/training_text.py` | Normalizes numeric notation into spoken Hindi and rejects Latin/other scripts |
| VITS character inventory | Devanagari-only | Hindi graphemes and approved punctuation; no Latin letters or ASCII digits |
| Rasa importer integration | Implemented; tests pending CI | Normalizes transcripts before metadata/manifest write; gated audio import remains unrun |

This is preprocessing code only. It does not change DEC-019 data-access, provenance, rights, experiment-approval or compute gates. No trained checkpoint or synthesis-ready model exists.
