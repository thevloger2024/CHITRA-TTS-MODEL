# ASSET-007 Reference and Permission Status Reconciliation

Date: 2026-12-26  
Purpose: Carry the voice identity and permission constraints into MARK 38 without overstating evidence.

## Source records reviewed
1. MARK 37 JARVIS, docs/VOICE/MAIN_ASSISTANT_VOICE_MODULE.md — records that the owner attested on 2026-12-25 that the recorded speaker explicitly permitted the intended voice use; it explicitly says this is an owner attestation, not independent identity verification.
2. MARK 37 JARVIS, voice-kit/README.md — repeats that the owner attestation exists and says first inference, exact transcript, similarity review and device playback remain pending.
3. MARK 37 JARVIS, voice-kit/ASSET-007-VOICE-REFERENCE.md — an older status note says permission has not yet been confirmed.

## Reconciliation
The consolidated module and current Voice Kit README record a later owner attestation; the older reference-status file was not updated to match. CHITRA preserves this inconsistency as provenance rather than silently editing the historical source record. This repository does not independently verify the speaker's identity or consent.

## Runtime policy
- The IndicF5 adapter defaults speaker_permission_verified to false.
- The local demo requires an explicit permission acknowledgement flag and model-terms acknowledgement.
- The acknowledgement flag is not independent evidence of identity or a substitute for the actual permission record.
- Before real use, adaptation, training, export or publication, re-check the permitted use scope with the owner-controlled source record and keep a private evidence record outside public Git.
- If any required permission or transcript is missing or uncertain, do not run voice-conditioning or training; report BLOCKED.
- Do not upload private reference media, transcript, derived embeddings, unlock key or private generated output to this repository or Hugging Face.

ASSET-007 remains a speaker reference, not a trained CHITRA TTS model.
