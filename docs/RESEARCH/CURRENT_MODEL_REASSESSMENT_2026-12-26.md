> **ARCHIVED — NOT CURRENT IMPLEMENTATION GUIDANCE.** This is a historical snapshot of the candidate review performed on 2026-12-26. By owner decision DEC-011, IndicF5 was retired from active CHITRA use; DEC-012 confirms that no replacement model is selected. Do not follow the historical “keep/evaluate/download” recommendations below. The file is retained only for research provenance and audit history.

# CHITRA Model Candidate Reassessment — 2026-12-26

## Purpose

Re-check the active Hindi-first candidate against current official Hugging Face model cards before investing in another runtime or changing CHITRA's speaker-identity requirement.

This is a documentation/research decision only. No private audio was uploaded, no model weights were downloaded in this session, and no TTS inference was run.

## Evidence captured

### AI4Bharat IndicF5

- Official repository: https://huggingface.co/ai4bharat/IndicF5
- Model revision observed: `fb652a96e508091045890dae5bb99fe511facbcf`
- Languages shown in current metadata include Hindi (11 Indian languages in total).
- Current model card requires three inference inputs: target text, a reference prompt audio, and the exact text spoken in that reference prompt.
- Model card states that voice cloning is allowed only where the speaker has given explicit permission.
- Hub metadata observed `gated=auto`; local download/access acceptance must be verified on the owner's intended machine/account.
- Current Hub card metadata reports `license=mit`. This is a model-card field, not a blanket grant for source code, dependencies, training datasets, private reference voice, or generated private speech.
- `model.safetensors` is 1,402,789,408 bytes (about 1.31 GiB); Hub metadata reports 350,681,834 F32 parameters.
- The existing CHITRA adapter pins the upstream source commit `13f7c4d627cc10111aea8fe9c0039462cacacdc7` and forces local-only model loading.

**Assessment:** Keep IndicF5 as the first ASSET-007 reference-conditioning candidate because it exposes the specific input contract required by this project. It remains **EVALUATE ONLY**. Its output quality, speaker similarity, offline inference, dependency closure, and release permissions are not yet verified.

### Bodhan AI / AI4Bharat Indic-Speak

- Official repository: https://huggingface.co/bodhan-ai/indic-speak
- Current card lists 22 Indian languages plus English, with production and preview language tiers.
- The current model card explicitly says it does **not** support voice cloning; it uses its own library voices recorded by contracted artists.
- Current card describes a 3.78B-parameter BF16 model and a decoder stack including SNAC and Vocos.
- The card uses the Indic Open Model License v1.0 and says the Llama 3.2 base model, SNAC quantizer and Vocos decoder terms must also be checked.
- IndicF5's current card recommends Indic-Speak for broader/better general TTS capabilities, but that recommendation does not override CHITRA's ASSET-007 identity requirement.

**Assessment:** Do **not** substitute Indic-Speak for the ASSET-007 path. It may be useful only for a future, separately approved generic Hindi benchmark, but CHITRA must not silently fall back to a different voice.

## Decision

Retain the pinned IndicF5 candidate for the first local test. Do not change the active backend or add Indic-Speak as a fallback. Revisit the candidate only after a real, offline ASSET-007 sample has been produced and evaluated against the same frozen Hindi test set.

## Remaining gates before a real sample

1. Install the pinned Python 3.10 environment on the intended Windows machine without replacing other Python installations.
2. Confirm the model's access conditions on that machine and download the pinned files once. Record file hashes and the resolved dependency versions.
3. Verify the local ASSET-007 reference clip and the exact words spoken in that specific clip. Do not invent or use the new output paragraph as the reference transcript.
4. Re-check the speaker permission/provenance evidence. Existing JARVIS source records contain a newer owner attestation and an older contradictory status note; CHITRA preserves that discrepancy and does not claim independent verification.
5. Run the first inference with local-only flags and OS networking disabled; keep the generated WAV private.
6. Review pronunciation/intelligibility, naturalness and speaker identity as separate criteria. File-level diagnostics cannot establish voice similarity.
7. Only after the baseline passes should the project consider adaptation, more training data, mobile export, or model publication.

## Environment blocker observed in this work session

- The available analysis container has CPU-only PyTorch and no CUDA device.
- Its network DNS could not resolve Hugging Face, and the IndicF5 weights are not present in the local runtime/cache.
- This is a limitation of this work session's runtime, not a claim about the owner's ASUS laptop.
- No paid Hugging Face compute job or remote TTS inference was started.

## Release boundary

A pretrained upstream checkpoint used for reference-conditioned inference is not automatically a CHITRA-trained model. Do not upload IndicF5 weights under a CHITRA name, do not publish any private ASSET-007 media/transcript/embedding/output, and do not create a public release repository until the M3–M9 gates and owner release approval are complete.
