# ASSET-007 Reference and Permission Status Reconciliation

Date: 2026-12-26  
Project: MARK 39 — CHITRA TTS MODEL

## Source records reviewed
1. MARK 37 JARVIS, docs/VOICE/MAIN_ASSISTANT_VOICE_MODULE.md — records that the owner attested on 2026-12-25 that the recorded speaker explicitly permitted the intended voice use; it explicitly says this is an owner attestation, not independent identity verification.
2. MARK 37 JARVIS, voice-kit/README.md — repeats that the owner attestation exists and says first inference, exact transcript, similarity review and device playback remain pending.
3. MARK 37 JARVIS, voice-kit/ASSET-007-VOICE-REFERENCE.md — an older status note says permission has not yet been confirmed.

## Reconciliation
The consolidated module and current Voice Kit README record a later owner attestation; the older reference-status file was not updated to match. CHITRA preserves this inconsistency as provenance rather than silently editing the historical source record. This repository does not independently verify the speaker's identity or consent.

## Current local inference adapter status — 2026-12-26

- CHITRA contains an optional local-only Coqui TTS 0.22.0 VITS adapter in main.
- The adapter is software infrastructure, not a trained model. It accepts only a local ASSET-007 `hi-IN` Devanagari VITS pack with an owner permission declaration and a SHA-256 artifact manifest.
- The loader does not download weights, call a hosted TTS service, use an alternate speaker or substitute the Rasa baseline.
- The adapter's contract tests use a fake synthesizer; the real Coqui runtime and a trained ASSET-007 checkpoint have not been loaded.
- No real CHITRA speech sample has been generated; speaker similarity, naturalness and held-out speech quality have not been tested.
- The previous IndicF5 implementation remains retired under DEC-011.
- ASSET-007 remains a speaker reference, not a trained CHITRA TTS model.
- The private R5 pilot contains four phrase-reviewed VAD windows totaling 34.29 seconds from one session. The 101 word timestamps are estimates, not forced alignment. The pilot is not sufficient or ready for model training.
- Further work requires multi-session same-speaker Hindi recordings, exact transcript/word-level QA, held-out session data, and separate explicit training/adaptation rights evidence.
- The adapter currently supports rate scaling, pause planning and loudness gain. Pitch shifting, non-neutral emotion, breath synthesis and streaming remain unsupported.
- Do not upload private reference media, exact transcripts, derived embeddings, unlock keys, permission documents or private generated output to Git or public model repositories.

## Verification

GitHub Actions run #147: Python 3.10 — 184/184 PASS; Python 3.12 — 184/184 PASS. Package metadata install, compile and dependency-free unit tests all succeeded.

This is CI evidence for package/install/source/test contracts; it is not evidence that a real model has been trained, loaded or produced speech.
