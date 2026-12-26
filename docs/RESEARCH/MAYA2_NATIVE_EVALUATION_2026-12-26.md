# Maya 2 Native — CHITRA research-only candidate evaluation

Snapshot: 2026-12-26  
Project: MARK 39 — CHITRA TTS MODEL  
Decision: DEC-018 — owner-approved evaluation only

## Executive finding

Maya 2 Native is a technically relevant Hindi TTS research candidate because it documents Hindi speech generation and zero-shot reference-voice conditioning using reference audio plus its exact transcript. It is **not approved as CHITRA's model, runtime, fallback or replacement**. The owner approved only a documentation/source evaluation. CHITRA's Hindi-only product contract and the separately approved in-house Hindi-female VITS-from-random-initialization direction remain unchanged.

**Current result: CONDITIONAL RESEARCH CANDIDATE; integration/acquisition BLOCKED.** The biggest gates are the target PC's Linux/CUDA compatibility, a fresh ASSET-007 permission/provenance check, immutable checkpoint revision and checksum capture, full dependency/license review, and an actual private local listening test. The published model card also discloses that dataset identities and full training configuration are not public.

No model weights were downloaded. No dependencies were installed. No Maya source was copied into CHITRA. No ASSET-007 recording, transcript, embedding or generated audio was accessed or uploaded. No inference was run.

## Identity and provenance

| Field | Finding |
|---|---|
| Public model name | Maya 2 Native |
| Hugging Face model ID | `maya-research/maya2-native` |
| Inference source | [MayaResearch/maya2-native](https://github.com/MayaResearch/maya2-native) |
| Source branch revision reviewed | `c6b376868e268551d065c4206193e96257bef4a1` |
| Checkpoint release | 1.0; model card states 2026-10-25 |
| Model package / loader | `maya3` / `Maya3TTS.from_pretrained` |
| Model weights | About 5.06 GB on the Hub; approximately 5.0 GB BF16 |
| Output | 24 kHz, mono speech |
| Languages in upstream model | 12 including Hindi; CHITRA would expose Hindi (hi-IN) only |
| Current CHITRA status | Evaluation-only; not selected, not downloaded, not integrated |

The reviewed inference-source branch SHA is recorded for research reproducibility. The Hugging Face model-weight repository revision has **not** yet been resolved to an immutable commit SHA in this record. Do not acquire weights until that revision, exact files, file sizes and SHA-256 hashes are captured.

## Fit against CHITRA's hard requirements

### Hindi and ASSET-007 reference path

The upstream Python interface documents reference voice registration with:
- a clean reference audio clip (the engine guide recommends 3–10 seconds);
- the exact words spoken in that same clip;
- its language code (Hindi is `hi`);
- the default `icl_spk` mode, which uses the reference audio as an in-context prompt and an ECAPA speaker embedding.

This is a meaningful technical match to CHITRA's reference-audio + exact-transcript concept. It does **not** prove the model will preserve ASSET-007. The model card says cloned similarity is approximate, can be degraded by noise, multiple speakers, short references or inaccurate transcripts, and does not publish a dedicated zero-shot cloning score.

CHITRA must continue to use only ASSET-007. Any future test would require a separately verified local working crop, the exact transcript of that crop, and a fresh permission/provenance review for the precise voice-conditioning use. The original reference remains immutable and all private media/outputs remain outside Git.

### Local/offline runtime

Upstream documentation describes:
- Linux;
- Python 3.10–3.12;
- NVIDIA GPU with a CUDA 12.8-capable driver;
- 8 GB or more VRAM as the installation minimum, with 12 GB or more recommended for practical headroom;
- PyTorch 2.8.0 / CUDA 12.8 and a model-specific dependency stack.

The engine documentation reports, for one seat, about 7.7 GB steady GPU memory and 9.2 GB peak during load, before approximately 0.5 GB of CUDA context. The documented weight size is not the total runtime memory requirement. The owner's actual GPU, VRAM, OS, driver, free disk and target PC have not been inspected. Windows-native support and Android execution are not established by the reviewed install instructions; do not assume either works. A Linux/WSL2 route, if considered, needs its own GPU and offline test.

The first model load resolves the checkpoint and other components such as Mimi and ECAPA from their own repositories. The engine documents `HF_HUB_OFFLINE=1` for use after the complete artifacts have been placed in local caches. CHITRA must instead acquire every approved artifact deliberately, pin it, hash it and prove cold-start inference with networking disabled. No hidden runtime download or hosted inference is allowed. If this candidate proceeds, CHITRA should call the local Python API directly; it must not depend on a hosted Maya service or a remote HTTP/WebSocket endpoint.

### License and data provenance

The model card and source repository declare Apache-2.0 for the model weights and inference code. The card identifies upstream components with separate terms:
- Qwen3-1.7B-Base — Apache-2.0;
- Kyutai Mimi — CC-BY-4.0;
- SpeechBrain ECAPA-TDNN — Apache-2.0.

Their notices and attribution must be preserved. A full installed dependency license inventory has not been completed.

The release notes describe a mixture of licensed and synthetic speech plus text-only adaptation data, but do not disclose dataset identities, total training hours, detailed per-language composition or the full training configuration. This limits independent data-provenance review. The model's Apache-2.0 label is not a blanket clearance for hidden training data, ASSET-007 speaker rights, private use or redistribution. A formal provenance/legal review remains a gate before adoption or publication.

## Natural Voice feature compatibility

This is a source-documentation screen, not an audible-quality test.

| CHITRA feature | Upstream documented support | Evaluation judgement |
|---|---|---|
| Human-like speaking | Published Hindi leaderboard/automated scores and sample audio; no human naturalness study in the card | UNVERIFIED; must blind-listen to Hindi and ASSET-007 outputs |
| Natural pauses | Long text is split into roughly 20-second pieces with a 150 ms gap between pieces | PARTIAL only; no documented punctuation-level pause control or breath-aware timing |
| Breathing patterns | No dedicated breathing/inhalation control documented | NOT SUPPORTED as a native feature |
| Pitch control | No per-request pitch control in the documented Python generation interface | NOT DOCUMENTED |
| Speed control | No per-request speech-rate control in the documented Python generation interface | NOT DOCUMENTED |
| Loudness control | No per-request gain/loudness control in the documented Python generation interface | NOT DOCUMENTED; post-processing would be separate and untested |
| Emotional expressions | `[laughs]`, `[sighs]`, `[whispers]`, `[sad]` and `[excited]` tags are described as best-effort and not a release focus | PARTIAL / LOW CONFIDENCE |
| Sentence-based modulation | No native per-sentence prosody profile API is documented | NOT DOCUMENTED; splitting into separate requests would require an experiment and seam review |

The Python generation interface documents sampling controls such as seed, temperature, top-k, top-p and repetition penalty; these are not substitutes for pitch, rate or loudness controls. The existing CHITRA prosody planner is metadata-only and does not make Maya consume those controls. No adapter may silently ignore unsupported settings.

## Fit with CHITRA's existing product decision

CHITRA's product is Hindi (hi-IN), Devanagari-only, and the owner previously approved an in-house Hindi-only acoustic-model/vocoder direction plus a separate Hindi-female VITS training recipe. Maya is multilingual and uses third-party pretrained weights/source. This research screen does not overturn those decisions. It may only serve as an external comparison point if the owner later explicitly authorizes a bounded comparison without changing the product contract.

A Maya evaluation must not:
- restore IndicF5 or substitute Piper, Indic-Speak, Android system TTS or another voice;
- replace the CHITRA-owned VITS training path;
- add multilingual inputs or expose any language other than Hindi in CHITRA;
- import Maya code, weights or dependencies into active CHITRA source before separate approval;
- use any built-in Maya persona in place of ASSET-007;
- upload ASSET-007 audio, transcript, embedding or generated speech;
- call a hosted TTS API or remote inference endpoint.

## Gates before any artifact acquisition or inference

1. **Hardware:** inventory the owner's actual OS, CPU, RAM, NVIDIA GPU model/VRAM, driver/CUDA compatibility and free SSD space. The documented engine is Linux/CUDA-specific; verify rather than assume Windows or WSL2 compatibility.
2. **Rights:** reconcile the existing ASSET-007 permission/provenance records and explicitly confirm the proposed local reference-conditioning/evaluation use. Do not infer permission from the model licence.
3. **Reference:** select a private, clean 3–10 second working crop and verify its exact transcript and crop/source fingerprint. Do not modify the original.
4. **Pinning:** resolve immutable model-weight and source revisions; capture every model/component artifact path, byte size, SHA-256 and licence.
5. **Dependencies:** produce a complete dependency and notice inventory; isolate the environment from the existing dependency-free CHITRA package.
6. **Offline proof:** stage all required artifacts deliberately, block network access, cold-load, and verify every file hash before inference. No automatic download is acceptable.
7. **Hindi quality:** run the frozen Hindi corpus and a separately approved local ASSET-007 sample; record valid WAV diagnostics, pronunciation/intelligibility and human listening scores separately.
8. **Natural Voice:** test each claimed control independently. Reject unsupported pitch/rate/breathing claims; inspect pause seams, emotional tags and loudness processing on real audio.
9. **Decision:** record a separate owner-approved adoption decision only after evidence. Until then, the active synthesis runtime remains None and Generate remains unavailable.

## Evidence reviewed

- [Model card and release details](https://huggingface.co/maya-research/maya2-native)
- [Inference source repository](https://github.com/MayaResearch/maya2-native)
- [Upstream engine documentation](https://github.com/MayaResearch/maya2-native/blob/main/docs/ENGINE.md)
- [Upstream voice-cloning example](https://github.com/MayaResearch/maya2-native/blob/main/examples/clone_voice.py)
- [CHITRA ASSET-007 status reconciliation](../VOICE/ASSET-007_STATUS_RECONCILIATION.md)
- [CHITRA Hindi-only TTS blueprint](../HINDI_ONLY_TTS_BLUEPRINT.md)

## Verification boundary

This document records public-source research and a compatibility assessment only. No source code, dependencies, checkpoint, model weight, voice sample, private transcript or audio artifact was added. No code test, model inference, hardware probe, offline network-denial test, speaker-similarity test or human listening review was run.
