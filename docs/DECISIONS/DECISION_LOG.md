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


## DEC-008 — Do not select Indic-Speak for ASSET-007 (2026-12-26)
The current Bodhan AI / AI4Bharat Indic-Speak model card states that the model does not support voice cloning and uses its own library voices. This does not satisfy CHITRA's required ASSET-007 reference-voice path. Keep IndicF5 as the first candidate for a local reference-conditioning evaluation because its current card documents reference audio plus the exact reference transcript and explicit speaker permission. Neither candidate is approved for release; this decision does not claim that IndicF5 inference or voice similarity has passed. APPROVED FOR CANDIDATE SELECTION.

## DEC-009 — Native Android tester and mandatory Liquid Glass UI (2026-12-26)
The owner requires a native Android tester built with Kotlin and Jetpack Compose. Liquid Glass is the only acceptable UI direction; no futuristic, cyberpunk, neon, HUD, holographic, sci-fi or alternate visual theme is permitted. The app is a local/offline TTS client only. Google AI Studio is permitted as a code-generation/build tool, not a runtime speech service. ASSET-007 remains the sole voice target; no system-TTS or alternate-speaker fallback is allowed. A built UI is not a completed model; actual on-device inference, offline and voice-review gates remain mandatory. APPROVED.


## DEC-009 — Correct canonical project number to MARK 39 (2026-12-26)
CHITRA's canonical identity is **MARK 39 — CHITRA TTS MODEL**. **MARK 38 is VAANI S2S MODEL** in the separate repository `thevloger2024/VAANI-S2S-MODEL`. The initial CHITRA bootstrap documents incorrectly reused MARK 38; this decision corrects the current identity only. CHITRA's scope, code, research provenance, model/data policies, voice-safety gates and roadmap are unchanged. DEC-001 is retained as historical evidence of the original mistaken entry; DEC-009 supersedes its MARK number. **Status: APPROVED by owner instruction.**
