# CHITRA Decision Log

Append new decisions; do not silently rewrite old decisions. Earlier records are retained even when superseded.

## DEC-001 — Initial independent MARK project identity (2026-12-26)
The bootstrap initially called CHITRA MARK 38. This was a historical numbering mistake; the canonical identity is corrected by DEC-010. The original record is retained to preserve history. SUPERSEDED.

## DEC-002 — Local/offline inference only (2026-12-26)
No hosted TTS API, cloud inference, cloud fallback or telemetry in the synthesis path. Any future model artifact acquisition must be deliberate; inference must be verified with networking disabled. APPROVED.

## DEC-003 — IndicF5 as first proof-of-concept candidate (2026-12-26)
Evaluate the pinned AI4Bharat IndicF5 revision first because the upstream research documented Hindi support and reference-audio plus exact-transcript conditioning. This was evaluation-only, not final model selection, a CHITRA-trained model or evidence of target-speaker similarity. SUPERSEDED by DEC-011.

## DEC-004 — Fail closed on identity and rights (2026-12-26)
Any future prototype must require local reference audio, exact transcript, explicit permission evidence and reviewed candidate terms. No alternate speaker or system TTS fallback. Missing prerequisites return BLOCKED/UNAVAILABLE. APPROVED.

## DEC-005 — No private voice media in public Git (2026-12-26)
Private source audio, converted WAV, transcript, unlock keys, encrypted payload, speaker profile/embedding and generated private speech stay outside the public repository. APPROVED.

## DEC-006 — Incremental build sequence (2026-12-26)
Implement and verify one small milestone at a time. Do not start fine-tuning or training from scratch before a permission-cleared baseline is measured and a data need is demonstrated. APPROVED.

## DEC-007 — Artifact publication gate (2026-12-26)
Do not publish CHITRA model weights/checkpoints until quality tests, provenance, licensing, privacy/security review, reproducibility and owner release approval all pass. APPROVED.

## DEC-008 — Do not select Indic-Speak for ASSET-007 (2026-12-26)
The historical assessment found that the then-current Indic-Speak card did not support the required reference-speaker path. This was a candidate comparison, not an active integration decision. Retain it as historical research only. SUPERSEDED as a current candidate decision by DEC-011.

## DEC-009 — Native Android tester and mandatory Liquid Glass UI (2026-12-26)
The owner requires a native Android tester built with Kotlin and Jetpack Compose. Liquid Glass is the only acceptable UI direction; no futuristic, cyberpunk, neon, HUD, holographic, sci-fi or alternate visual theme is permitted. The app is a local/offline TTS client only. Google AI Studio is permitted as a code-generation/build tool, not a runtime speech service. ASSET-007 remains the sole voice target; no system-TTS or alternate-speaker fallback is allowed. A built UI is not a completed model; actual on-device inference, offline and voice-review gates remain mandatory. APPROVED.

## DEC-010 — Correct canonical project number to MARK 39 (2026-12-26)
CHITRA's canonical identity is **MARK 39 — CHITRA TTS MODEL**. **MARK 38 is VAANI S2S MODEL** in the separate repository `thevloger2024/VAANI-S2S-MODEL`. The initial CHITRA bootstrap documents incorrectly reused MARK 38; this decision corrects the current identity only. CHITRA remains isolated from both JARVIS and VAANI. APPROVED by owner instruction.

## DEC-011 — Retire IndicF5 from active CHITRA implementation (2026-12-26)
At the owner's request, IndicF5 is removed from active CHITRA code and workflows. The model-specific backend, pinned model-integrity helper, model setup/download scripts, model-bound demo, Windows synthesis GUI and candidate-specific tests are removed. The Android handoff no longer integrates or instructs use of this candidate. Historical research, source provenance and prior decision records remain clearly labelled as archival. No model weights were present in the repository tree, and this decision does not claim any inference was run. APPROVED by owner instruction.

## DEC-012 — No automatic replacement model (2026-12-26)
Do not replace IndicF5 with Indic-Speak, Piper, Android system TTS, a hosted provider or another model by default. The model-selection milestone remains BLOCKED until a separate written owner-approved decision records the new candidate's Hindi suitability, reference-speaker path, complete local/offline inference, source/code/data/model licences, speaker rights, artifact size, runtime dependencies and device feasibility. APPROVED.

## DEC-013 — Keep v1 language frontend dependency-free and model-agnostic (2026-12-26)

Implement text normalization and pronunciation metadata as an optional local Python component, with no hosted service, runtime download or mandatory third-party package. Return normalized grapheme text separately from IPA. Do not feed phones into a future model until its accepted input contract is explicitly verified. Use conservative script routing; use a limited reviewed English lexicon and report unknown words rather than guessing. Do not label Romanized Hindi or any additional language as supported until a locale-specific implementation and tests exist. APPROVED as the incremental M5 foundation.

## DEC-014 — Expand the language frontend with conservative local Indic packs (2026-12-26)

Extend the existing frontend with a common-word Hindi pronunciation lexicon, explicit Romanized-Hindi conversion, and starter Marathi, Bengali and Tamil G2P packs, using only Python standard-library code. Do not implement universal medial-schwa deletion; use lexical exceptions plus a conservative fallback and report uncertainty. Preserve unsupported or ambiguous Roman tokens instead of silently correcting them. Additional Indic packs must not reuse Hindi/English number verbalization until locale-specific rules are implemented. IPA remains diagnostic metadata and must not be sent to a backend without an approved input contract. APPROVED as the next incremental language milestone.


## DEC-015 — Keep CHITRA's active language scope Hindi-only (2026-12-26)

The active CHITRA language frontend must expose Hindi (India, hi-IN) only, using Devanagari input. Remove/deactivate Romanized-Hindi, Hinglish, English, Marathi, Bengali and Tamil packs from the active runtime registry. Their previous implementations had incomplete pronunciation coverage or approximate transliteration and could give unreliable readings. Do not include them merely to increase the language count. Latin-script tokens embedded in Hindi text must be explicitly reported as unsupported, never silently guessed. Reconsider an additional language only after the Hindi baseline has native-speaker review and a separate owner-approved quality gate. This decision supersedes DEC-014's broader pack expansion for active scope; historical implementation/test records remain append-only. APPROVED by owner instruction.
