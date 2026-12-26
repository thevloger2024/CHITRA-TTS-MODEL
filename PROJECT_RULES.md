# CHITRA Project Rules

1. Project identity is MARK 39 — CHITRA TTS MODEL. Keep it an independent repository.
2. The project is Hindi-first and local-first. Model research may use public documentation; inference must remain local/offline.
3. No hosted TTS provider, cloud inference, online speech-generation service, silent system-TTS fallback, telemetry or hidden inference request.
4. There is no trained/approved model pack or active synthesis runtime. The DEC-020 Coqui VITS adapter is runtime software only; it must fail closed until a complete local ASSET-007 checkpoint, permission evidence, checksums and compatible runtime are supplied.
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
20. No Generate button may produce output unless a checksum-verified, permission-cleared local ASSET-007 model pack is loaded; never use fake, silent, system-TTS or alternate-speaker output.
21. **Strict MARK 38 separation:** MARK 38 — VAANI S2S is a separate Speech-to-Speech project and repository: https://github.com/thevloger2024/VAANI-S2S-MODEL. Never treat VAANI and CHITRA as the same model, product, codebase, or development stream.
22. **No cross-project mixing:** Do not copy, merge, combine, or silently reuse source code, datasets, transcripts, recordings, model weights, checkpoints, embeddings, configurations, dependencies, runtime services, build artifacts, documentation, issue history, or development logs between MARK 39 CHITRA and MARK 38 VAANI.
23. **Repository and runtime boundary:** CHITRA work belongs in this repository only. Do not modify VAANI during CHITRA tasks or make CHITRA depend on VAANI as a runtime service. Any future cross-repository action or integration requires a separate, explicit, written owner-approved instruction and architecture decision that preserves both projects' independent identities and release gates.
24. **Conflict resolution:** If any instruction, file, or automation appears to mix MARK 38 and MARK 39, stop that cross-project change and follow the strict separation rules above. Ask for a specific owner-approved exception before proceeding.

25. **Hindi-only product contract:** MARK 39 CHITRA accepts Devanagari Hindi only (hi-IN). Do not add English, Hinglish, Romanized Hindi, another language pack, multilingual routing or another voice. Numeric digits and documented symbols may be normalized into spoken Hindi. Borrowed words are accepted only when written in Devanagari and represented in the Hindi lexicon/G2P. The in-house Hindi model direction does not authorize importing third-party model weights/code or starting training before dataset and speaker-rights gates pass.
26. DEC-019 authorizes a Hindi-only female VITS-from-scratch training recipe using the gated Rasa Hindi female neutral subset. This authorizes the recipe and private data importer only. The owner must accept Hugging Face access conditions. A trained checkpoint, completed import, active runtime or ASSET-007 match must never be claimed without evidence. Rasa's speaker is not ASSET-007. Preserve local/offline inference and all existing licence/privacy gates.


27. **Local Hindi VITS backend boundary (DEC-020):** The optional Coqui TTS 0.22.0 adapter may load only an explicitly supplied local, checksum-verified, Devanagari character-input VITS pack for hi-IN and ASSET-007. A separate local permission declaration must attest the applicable training and inference rights. The Rasa baseline voice is not ASSET-007 and must never be substituted. No hosted inference, model download, system TTS, silent output or alternate voice fallback is permitted. Adapter implementation is not a trained model or proof of generation readiness.

28. **Rasa baseline isolation:** a local evaluation WAV from the Rasa female-neutral baseline must be labelled "Rasa baseline (not ASSET-007)". It must use a separate local-only evaluator and must never be routed through the ASSET-007 production adapter, VoiceKit default provider or JARVIS. No baseline output may be represented as the owner's target voice.
