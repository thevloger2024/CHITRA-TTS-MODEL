# CHITRA Project Rules

1. Project identity is MARK 39 — CHITRA TTS MODEL. Keep it an independent repository.
2. The project is Hindi-first and local-first. Network access may be used only for reviewed one-time source/model artifact acquisition; synthesis itself must be verified with network access disabled.
3. No hosted TTS provider, cloud inference, online speech-generation service, silent system-TTS fallback, telemetry or hidden inference request.
4. IndicF5 is the first proof-of-concept candidate only. It is not a final architecture decision or a CHITRA-trained model.
5. ASSET-007 is the initial target speaker-reference identity inherited from JARVIS. Never substitute another voice. If prerequisites are missing, return BLOCKED/UNAVAILABLE and keep text output usable.
6. Keep original reference media, exact private transcript, private derived embeddings, generated speech, encryption payloads and unlock keys outside this public Git repository.
7. Speaker permission, model licence, code licence, dataset licence and redistribution rights are separate gates.
8. Do not fine-tune, train from scratch, export or publish a speaker likeness until explicit permission, provenance and release rights are evidenced.
9. Model weights and runtime binaries are not stored in Git. Record pinned source revision, checksum, size and licence in the registries.
10. Do not claim real speech generation, quality, speaker similarity, Android support or production readiness until tested and recorded.
11. Preserve completed work and append history; never silently rewrite decisions or logs.
12. Update docs, registries, tree, changelog, audit and testing history with each meaningful change.
13. Do not touch MARK 37 JARVIS or any other MARK project while implementing CHITRA.
14. Publish approved model artifacts to Hugging Face only after all acceptance, privacy, provenance, licence and owner-release gates pass.

15. The CHITRA Android tester must use native Kotlin + Jetpack Compose and the owner's mandatory Liquid Glass-only visual style. No futuristic/cyberpunk/HUD/neon redesigns.
16. Google AI Studio may generate/build source, but the delivered app must have no cloud speech path, Gemini runtime dependency, network inference, telemetry or online fallback.
17. ASSET-007 is the sole target voice. Never substitute Android system TTS, another prompt speaker or any alternate voice when prerequisites are unavailable.
18. An APK is deliverable only after a real build, install and test. Never commit placeholders or claim a model is embedded when it is not.
19. Keep the 1.4 GB-class upstream model artifact and all private reference audio/transcripts/outputs out of normal Git history; use a verified local model pack or external release artifact when needed.
