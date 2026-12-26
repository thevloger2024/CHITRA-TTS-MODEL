# CHITRA Project Rules

1. Project identity is MARK 39 — CHITRA TTS MODEL. Keep it an independent repository.
2. The project is Hindi-first and local-first. Model research may use public documentation; inference must be local/offline if a future backend is approved.
3. No hosted TTS provider, cloud inference, online speech-generation service, silent system-TTS fallback, telemetry or hidden inference request.
4. There is currently no active TTS model candidate, no synthesis backend and no model download workflow.
5. IndicF5 is retired from active CHITRA use by owner decision dated 2026-12-26. Do not restore its adapter, downloads, dependency chain or Android implementation.
6. Do not silently replace IndicF5 with Indic-Speak, Piper, Android system TTS or another model/voice. A future candidate requires a separate written owner-approved decision.
7. ASSET-007 remains the sole target speaker-reference identity. Never substitute another voice. When a future provider is not ready, return BLOCKED/UNAVAILABLE.
8. Keep original reference media, exact private transcript, private derived embeddings, generated speech, encryption payloads and unlock keys outside this public Git repository.
9. Speaker permission, model licence, code licence, dataset licence, access terms and redistribution rights are separate gates for every future candidate.
10. Do not fine-tune, train from scratch, export or publish a speaker likeness until explicit permission, provenance and release rights are evidenced.
11. Model weights and runtime binaries are not stored in Git. A future model must have approved source, revision, checksum, size and licence recorded before artifact acquisition.
12. Do not claim real speech generation, quality, speaker similarity, Android support or production readiness until tested and recorded.
13. Preserve completed work and append history; never silently rewrite decisions or logs.
14. Update docs, registries, tree, changelog, audit, testing and Git sync logs with each meaningful change.
15. Do not touch MARK 37 JARVIS, MARK 38 VAANI or any other MARK project while implementing CHITRA.
16. Publish approved model artifacts to Hugging Face only after all acceptance, privacy, provenance, licence and owner-release gates pass.
17. The CHITRA Android tester must use native Kotlin + Jetpack Compose and the owner's mandatory Liquid Glass-only visual style.
18. Google AI Studio may generate/build source, but the delivered app must have no cloud speech path, Gemini runtime dependency, network inference, telemetry or online fallback.
19. An APK is deliverable only after a real build, install and test. Never commit placeholders or claim a model is embedded when it is not.
20. No Generate button may produce fake, silent, system-TTS or alternate-speaker output while a valid approved backend is absent.
