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

## Rights and release boundary

Model code, weights, training dataset and target-speaker recording each have separate provenance/licence/permission requirements. The owner permission declaration is an attestation gate; the adapter cannot independently verify legal consent or biometric speaker identity. Keep private evidence and all model artifacts outside Git. Publish nothing until owner approval, quality, privacy, security and reproducibility gates pass.

## Hindi VITS transcript/data integrity extension — 2026-12-26

| Component | State | Boundary |
|---|---|---|
| Spoken-Hindi training text normalization | Implemented in `chitra_tts/training_text.py` | Importer expands numerals/dates/currency into Hindi words and rejects Latin/other scripts |
| Dataset preflight normalization check | Implemented in `chitra_tts/rasa_dataset.py` | Requires stored metadata to be idempotent under the same normalizer before model initialization |
| Duplicate Rasa source-row protection | Implemented in private importer | Repeated source audio/sample IDs are rejected; existing WAV files are not overwritten |

These changes are preprocessing and integrity gates only. Gated Rasa access/import, training, checkpoint creation and real speech generation remain incomplete.
