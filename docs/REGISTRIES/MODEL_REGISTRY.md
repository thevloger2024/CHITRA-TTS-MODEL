# Model Registry

## Active model selection
**None.** No model, checkpoint, runtime or synthesis backend is currently approved or active in CHITRA. Do not download or invoke a replacement model until a separate owner-approved model-selection decision is recorded.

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
No training job was started. The active model candidate remains **None**; IndicF5 remains retired and no replacement has been selected. A one-session, 34.29-second pilot with unverified labels is not a meaningful TTS training/fine-tuning corpus. Do not infer readiness from the presence of four WAV files.
## In-house Hindi model direction — 2026-12-26

The owner has approved **designing a CHITRA-owned Hindi-only acoustic model and vocoder**. This is approval for the in-house engineering direction, not for a third-party model candidate. It has no active checkpoint, weights, training script, runtime adapter or generated sample yet. The proposed stages are a Hindi phone encoder, duration/prosody module, acoustic decoder and waveform vocoder; see docs/HINDI_ONLY_TTS_BLUEPRINT.md.

The actual architecture and training run remain blocked until the Hindi phone inventory/G2P is reviewed, the private corpus is sufficiently large and accurately transcribed, a session-aware held-out split exists, and ASSET-007 training-use permission/provenance is rechecked. IndicF5 stays RETIRED; no Indic-TTS, Indic-Speak, Piper, Android system TTS or multilingual fallback is integrated.
