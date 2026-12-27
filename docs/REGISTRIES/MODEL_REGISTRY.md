# CHITRA Model and Runtime Registry

**Project:** MARK 39 — CHITRA TTS MODEL  
**Snapshot:** 2026-12-26

## Active product/model scope

- Input: Hindi (hi-IN), Devanagari only.
- First baseline recipe: VITS from random initialization, female-neutral Hindi, using gated Rasa data.
- Target voice: ASSET-007, a separate future target-speaker training/adaptation path.
- Inference software: optional local Coqui TTS 0.22.0 adapter exists for an ASSET-007 VITS pack.
- Active loaded model/checkpoint: **NONE**.
- Generated real CHITRA speech WAV: **NONE**.

## Current synthesis runtime
**No active model runtime.** A local Coqui VITS adapter now exists as software infrastructure, but no trained checkpoint is available. DEC-019 approves a first training recipe only: Hindi-female neutral VITS from random initialization. Dataset access and training have not yet completed; this is not a runtime model.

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

The owner has approved **designing a CHITRA-owned Hindi-only acoustic model and vocoder**. This is approval for the in-house engineering direction, not for a third-party model candidate. A VITS-from-scratch training recipe and data importer have since been added for a separate Rasa female-neutral baseline. There is still no trained checkpoint, loaded runtime or generated sample; the local adapter source exists but is not active until an ASSET-007 pack passes local permission and manifest checks. The proposed stages are a Hindi phone encoder, duration/prosody module, acoustic decoder and waveform vocoder; see docs/HINDI_ONLY_TTS_BLUEPRINT.md.

The actual architecture and training run remain blocked until the Hindi phone inventory/G2P is reviewed, the private corpus is sufficiently large and accurately transcribed, a session-aware held-out split exists, and ASSET-007 training-use permission/provenance is rechecked. IndicF5 stays RETIRED; no Indic-TTS, Indic-Speak, Piper, Android system TTS or multilingual fallback is integrated.
**Project:** MARK 39 — CHITRA TTS MODEL  
**Snapshot:** 2026-12-26

## Active product/model scope

- Input: Hindi (hi-IN), Devanagari only.
- First baseline recipe: VITS from random initialization, female-neutral Hindi, using gated Rasa data.
- Target voice: ASSET-007, a separate future target-speaker training/adaptation path.
- Inference software: optional local Coqui TTS 0.22.0 adapter exists for an ASSET-007 VITS pack.
- Active loaded model/checkpoint: **NONE**.
- Generated real CHITRA speech WAV: **NONE**.

## Registry

| Component | Purpose | Current state |
|---|---|---|
| Hindi-only frontend/G2P | Normalize Hindi and supply diagnostic pronunciation metadata | IMPLEMENTED / TESTED; broader phonetics review remains |
| VITS training recipe | First Rasa female-neutral baseline from random initialization | SELECTED; script exists; gated data import and training not run |
| AI4Bharat Rasa Hindi female-neutral corpus | Baseline training data | GATED; owner acceptance/authentication/import pending |
| Rasa baseline checkpoint | A distinct female-neutral baseline speaker | NOT CREATED |
| ASSET-007 private training/adaptation corpus | Target-speaker model | BLOCKED; R5 pilot insufficient, word times estimated, rights review incomplete |
| ASSET-007 VITS checkpoint/model pack | Target-speaker inference artifact | NOT PRESENT |
| Coqui TTS 0.22.0 adapter | Local ASSET-007 VITS loader and waveform output | IMPLEMENTED; contract tests use fake synthesizer only |
| Model-pack creator and CLI | Local metadata/hash manifest and Hindi WAV command | IMPLEMENTED; requires existing permitted checkpoint and runtime |
| Coqui/PyTorch runtime on owner PC | Actual local inference | NOT INSTALLED/VERIFIED |
| Android inference runtime | Later offline deployment | NOT SELECTED / NOT BUILT |

## Separate speakers and training paths

Rasa is the first Hindi-female-neutral baseline speaker. It is not ASSET-007. Do not relabel a Rasa checkpoint as ASSET-007 or use it as an automatic substitute.

ASSET-007 requires its own sufficient, permission-cleared recordings, exact word-level labels and separate adaptation/training evidence. No ASSET-007 checkpoint exists.

## Retired/research-only candidates

- AI4Bharat IndicF5: RETIRED from active implementation by DEC-011. Do not restore its downloader/runtime/GUI.
- Maya 2 Native: documentation research only under DEC-018; no acquisition or integration.
- Indic-Speak, Piper, F5-TTS, XTTS and other alternatives: not selected, not fallback providers.
- Android system TTS and hosted TTS: prohibited as fallback.


## Separate speakers and training paths

The new `InferenceEngine` is model-neutral orchestration code only; it is not a model, checkpoint or runtime. The local Coqui VITS adapter is approved software infrastructure under DEC-020, but cannot become an active runtime until an ASSET-007 checkpoint passes owner-permission, provenance, full local artifact verification and offline-runtime gates. Test doubles are confined to unit tests.
Rasa is the first Hindi-female-neutral baseline speaker. It is not ASSET-007. Do not relabel a Rasa checkpoint as ASSET-007 or use it as an automatic substitute.

ASSET-007 requires its own sufficient, permission-cleared recordings, exact word-level labels and separate adaptation/training evidence. No ASSET-007 checkpoint exists.

## Retired/research-only candidates

- AI4Bharat IndicF5: RETIRED from active implementation by DEC-011. Do not restore its downloader/runtime/GUI.
- Maya 2 Native: documentation research only under DEC-018; no acquisition or integration.
- Indic-Speak, Piper, F5-TTS, XTTS and other alternatives: not selected, not fallback providers.
- Android system TTS and hosted TTS: prohibited as fallback.

## Rights and release boundary

Model code, weights, training dataset and target-speaker recording each have separate provenance/licence/permission requirements. The owner permission declaration is an attestation gate; the adapter cannot independently verify legal consent or biometric speaker identity. Keep private evidence and all model artifacts outside Git. Publish nothing until owner approval, quality, privacy, security and reproducibility gates pass.

## EthioDeploy status surface — no model selection

DEC-021 adds a status-only deployment process. It does not load or select a TTS model, does not move ASSET-007 assets off-device, and must report `synthesis_available=false`. The active real-synthesis model/checkpoint status is unchanged: no verified ASSET-007 checkpoint is available; speech generation remains local/offline and blocked pending the required private model pack and runtime evidence.
## Rasa spoken-Hindi corpus integrity — 2026-12-26

| Component | State | Boundary |
|---|---|---|
| Coqui VITS local adapter | Implemented in prototype/python/chitra_tts/backends/coqui_vits.py | Lazy-loads Coqui TTS 0.22.0 using local files only; supports the ASSET-007 pack contract |
| ASSET-007 VITS checkpoint | Not present / blocked | Must be trained or adapted from permitted same-speaker material and kept outside public Git |
| Rasa Hindi-female-neutral VITS | Separate baseline only | Different speaker; not accepted or substituted as ASSET-007 |
| Local model metadata + SHA-256 manifest | Implemented | Verifies checkpoint, config, metadata and permission declaration before loading |
| Real voice generation | Blocked | Requires a valid local ASSET-007 checkpoint, verified permission evidence and installed compatible runtime |


## EthioDeploy status surface — no model selection

DEC-021 adds a status-only deployment process. It does not load or select a TTS model, does not move ASSET-007 assets off-device, and must report `synthesis_available=false`. The active real-synthesis model/checkpoint status is unchanged: no verified ASSET-007 checkpoint is available; speech generation remains local/offline and blocked pending the required private model pack and runtime evidence.
## Hindi-only VITS training text preprocessing — 2026-12-26

| Component | State | Boundary |
|---|---|---|
| Hindi training text normalizer | Implemented in `prototype/python/chitra_tts/training_text.py` | Normalizes numeric notation into spoken Hindi and rejects Latin/other scripts |
| VITS character inventory | Devanagari-only | Hindi graphemes and approved punctuation; no Latin letters or ASCII digits |
| Rasa importer integration | Implemented; tests pending CI | Normalizes transcripts before metadata/manifest write; gated audio import remains unrun |

This is preprocessing code only. It does not change DEC-019 data-access, provenance, rights, experiment-approval or compute gates. No trained checkpoint or synthesis-ready model exists.
| Spoken-Hindi transcript gate | Implemented in `chitra_tts/rasa_dataset.py` | Re-applies importer normalizer; raw numerals and non-idempotent text are rejected before training |
| Duplicate source-audio protection | Implemented in private Rasa importer | Tracks source split/filename and sample ID; prevents duplicate source samples and WAV overwrite |

These are dataset preparation/integrity safeguards only. Gated Rasa import, VITS training, checkpoint creation and real speech generation remain blocked/not performed.

## Rasa exact-audio deduplication — 2026-12-26

| Component | State | Boundary |
|---|---|---|
| Exact WAV-content SHA-256 deduplication | IMPLEMENTED / TESTED | Importer rejects byte-identical audio; independent preflight validator rejects duplicates across rows/paths/splits, including held-out test |

This is exact-byte identity only; near-duplicate audio similarity and speaker identity are not established. Rasa import and VITS training remain gated/not run; no checkpoint or real generated audio exists.

## Conversation and research provenance archive — 2026-12-26
- `docs/CHAT_HISTORY/2026-12-26-TTS-CHAT-ARCHIVE.md` indexes available conversation summaries, execution evidence and historical planning files.
- This archive does not add or select a model. DEC-011/012, DEC-018, DEC-019 and DEC-020 remain the controlling current decisions; no active replacement model or real synthesis runtime is implied.

## INR normalizer correctness follow-up — 2026-12-26

The Hindi text frontend preserves all digits in extended-precision INR values and emits one negative marker for negative amounts. CHI-080 is a frontend correctness fix only; it does not select, train, load or change any acoustic model. Active synthesis remains blocked pending the permitted ASSET-007 checkpoint and local runtime.

## CHI-080 completion note — 2026-12-26

The negative INR precision correction is merged to main through PR #72 (`66f3126f98bfef346f8310c0d40fbbf12894285f`). CI run #161 passed 216 dependency-free tests on Python 3.10 and 216 on Python 3.12. This update adds no model, checkpoint, runtime binary, private audio or new source path.

## CHI-081 Hindi INR normalization correction — 2026-12-26

This is a text-frontend correctness fix only. It does not select, train, load or change any acoustic model. Active synthesis remains blocked pending the permitted ASSET-007 checkpoint and compatible local runtime.
## CHI-081 negative INR precision completion — 2026-12-26

The INR formatter correction is merged via PR #72 (`66f3126`). GitHub Actions run #161 passed 216 dependency-free tests on Python 3.10 and 216 on Python 3.12. Text frontend fix only; model selection, weights and acoustic runtime are unchanged.


## Owner-approved custom architecture direction — DEC-022 (2026-12-27)

- First architecture direction: **CHITRA-owned VITS-inspired joint latent/acoustic model with a separately testable CHITRA waveform generator/vocoder**.
- Approval authorizes incremental CHITRA-authored neural source with random initialization; it does not authorize upstream TTS source, pretrained weights, dataset access/import, training, publication or release.
- CHI-095 first component: configurable text encoder and conditional Gaussian prior; prototype defaults remain configurable, and Hindi token IDs remain unfrozen pending separate tokenizer/G2P review.
- Component state: **IMPLEMENTED / TESTED on isolated branch; neural CI run #2 passed 19/19 on Python 3.11/3.12, and base run #242 passed 272/272 on Python 3.10/3.12** (CHI-095). No posterior encoder, monotonic alignment, duration model, latent flow, custom vocoder, complete training loop or assembled inference graph is claimed yet.
- Active trained model/checkpoint: **NONE**. Loaded synthesis runtime: **NONE**. Genuine CHITRA-generated WAV: **NONE**.
- Rasa baseline speaker is separate from ASSET-007. The existing target-speaker pilot remains blocked and must not be used for training/adaptation.

## Updated registry status — 2026-12-27 (`CHI-117`, base `main`: `cee48bf`)

| Component | Status | Boundary |
|---|---|---|
| `CHI-095` Text encoder + Gaussian prior | Merged on `main` (`TESTED`, synthetic) | Component only; final Hindi token IDs unfrozen |
| `CHI-096` Posterior encoder + monotonic alignment + `ChitraWaveformGenerator` | Merged on `main` (`TESTED`, synthetic) | CPU DP prototype; not a production kernel |
| `CHI-097` Deterministic duration predictor | Merged on `main` (`TESTED`, synthetic) | C2 `latent_flow` / `training_objectives` paths remain reserved |
| `CHI-098` Multi-scale waveform discriminator + losses | Merged on `main` (`TESTED`, synthetic) | No real-audio training run |
| `CHI-099` Stochastic duration baseline | Merged on `main` (`TESTED`, synthetic) | Diagonal Gaussian; not flow-based |
| `CHI-106` / `CHI-109` / `CHI-111` Log-mel acoustic pipeline | Merged on `main` (`TESTED`, synthetic) | No data-based statistics fitting |
| `CHI-107` / `CHI-108` / `CHI-110` Configurable Hindi vocabulary & tokenizer | Merged on `main` (`TESTED`, synthetic) | Caller-supplied IDs; canonical IDs unfrozen |
| `CHI-105` Kaggle synthetic CUDA preflight | Repaired & merged (PR #130 / `CHI-115`) | Static CI green on Python 3.10/3.12; live Kaggle run pending |
| `CHI-113` Acoustic feasibility docs | Merged (PR #128) | Research/design docs only |
| Latent flow, joint training loop, checkpoint saving, inference graph | Pending / blocked | Not yet integrated |
| Trained model / checkpoint / loaded runtime / genuine WAV | **NONE** | Dataset, GPU, and owner authorization pending |

