# ASSET-007 Reference and Permission Status Reconciliation

Date: 2026-12-26  
Project: MARK 39 — CHITRA TTS MODEL

## Source records reviewed
1. MARK 37 JARVIS, docs/VOICE/MAIN_ASSISTANT_VOICE_MODULE.md — records that the owner attested on 2026-12-25 that the recorded speaker explicitly permitted the intended voice use; it explicitly says this is an owner attestation, not independent identity verification.
2. MARK 37 JARVIS, voice-kit/README.md — repeats that the owner attestation exists and says first inference, exact transcript, similarity review and device playback remain pending.
3. MARK 37 JARVIS, voice-kit/ASSET-007-VOICE-REFERENCE.md — an older status note says permission has not yet been confirmed.

## Reconciliation
The consolidated module and current Voice Kit README record a later owner attestation; the older reference-status file was not updated to match. CHITRA preserves this inconsistency as provenance rather than silently editing the historical source record. This repository does not independently verify the speaker's identity or consent.

## Current runtime status
- No active CHITRA synthesis backend or model candidate is selected.
- The previous IndicF5 adapter and related runtime workflow were removed from active source by DEC-011.
- ASSET-007 remains a speaker reference, not a trained CHITRA TTS model.
- A reference-audio preparation utility may be used locally; this does not perform voice conditioning, synthesis, adaptation or training.
- Any future model requires a separate owner-approved candidate decision and re-check of the permitted use scope before any voice-conditioning or training.
- If permission or transcript evidence is missing or uncertain, do not run voice-conditioning or training; report BLOCKED.
- Do not upload private reference media, transcript, derived embeddings, unlock key or private generated output to this repository or Hugging Face.
