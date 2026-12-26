# CHITRA Decision Log

Append new decisions; do not silently rewrite old decisions.

## DEC-001 — Independent MARK project (2026-12-26)
CHITRA is MARK 38 and remains independent from MARK 37 JARVIS. Only TTS-specific research and the local TTS prototype are carried forward. JARVIS remains a potential downstream consumer, not the primary development repository. APPROVED.

## DEC-002 — Local/offline inference only (2026-12-26)
No hosted TTS API, cloud inference, cloud fallback or telemetry in the synthesis path. Model artifact acquisition may be a deliberate one-time setup step; inference must be verified with networking disabled. APPROVED.

## DEC-003 — IndicF5 as first proof-of-concept candidate (2026-12-26)
Evaluate the pinned AI4Bharat IndicF5 revision first because the upstream research documents Hindi support and reference-audio plus exact-transcript conditioning. This is not final model selection, a CHITRA-trained model or evidence of target-speaker similarity. APPROVED FOR EVALUATION ONLY.

## DEC-004 — Fail closed on identity and rights (2026-12-26)
The prototype must require local reference audio, exact transcript, explicit permission acknowledgement and reviewed model terms. No alternate speaker or system TTS fallback. Missing prerequisites return BLOCKED/UNAVAILABLE. APPROVED.

## DEC-005 — No private voice media in public Git (2026-12-26)
Private source audio, converted WAV, transcript, unlock keys, encrypted payload, speaker profile/embedding and generated private speech stay outside the public repository. APPROVED.

## DEC-006 — Incremental build sequence (2026-12-26)
Implement and verify one small milestone at a time. Do not start fine-tuning or training from scratch before the reference-conditioned baseline is measured and a data need is demonstrated. APPROVED.

## DEC-007 — Artifact publication gate (2026-12-26)
Do not publish CHITRA model weights/checkpoints to Hugging Face until quality tests, provenance, licensing, privacy/security review, reproducibility and owner release approval all pass. APPROVED.
