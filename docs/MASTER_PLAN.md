# MARK 39 — CHITRA TTS MODEL Master Plan

**Snapshot:** 2026-12-26  
**Product:** Hindi (hi-IN), Devanagari only, local/offline synthesis.  
**Source commit audited:** `43355f65ac7599f9344353ea2009ab2893e6c93c`  
**Source CI:** run #119 — Python 3.10 168/168 PASS; Python 3.12 168/168 PASS.

## Mission and current truth

Build a genuine Hindi TTS model and private local inference path without hosted speech APIs or fallback voices. Preserve ASSET-007 identity and source rights. Do not claim completion from contracts, fake backends, metadata, or test WAVs.

Current facts:
- Hindi-only text frontend, diagnostic G2P, VoiceKit/inference contracts, prosody metadata, WAV diagnostics, private VAD helper, Rasa integrity gate, VITS training entrypoint and local Coqui VITS adapter/CLI are in source.
- DEC-019 selects VITS from random initialization for a Hindi-female-neutral **Rasa baseline**. Its gated data have not been imported; training has not run; no baseline checkpoint exists.
- DEC-020 provides optional local Coqui TTS 0.22.0 adapter software for a **separate ASSET-007 checkpoint**. The adapter, private model-pack helper and synthesis CLI exist; no target checkpoint or model pack is present.
- No genuine CHITRA WAV has been generated. Current adapter tests inject a fake synthesizer and test-only checkpoint bytes.
- ASSET-007's private R5 pilot has four phrase-level reviews but 101 estimated word times, one session and only 34.29 seconds of VAD speech. It is not training-ready.
- The owner's latest preflight reports Windows 11, Python 3.12.10 tools venv, 12 logical CPU cores, 31.59 GiB RAM, 169.99 GiB free storage, no NVIDIA GPU/`nvidia-smi`, no PyTorch in the current venv and no CUDA.
- Coqui TTS 0.22.0 requires a separate Python 3.10/3.11 environment; native Windows installation remains unverified and CPU training unbenchmarked.

## Non-negotiable rules

1. No hosted TTS API, cloud inference or silent Android/system-voice fallback.
2. Do not download or add unapproved model weights/source/dependencies. No automatic model acquisition.
3. Never present the Rasa female-neutral baseline as ASSET-007.
4. Owner permission flags and evidence hashes are software gates only; they do not independently prove consent, legal rights or biometric identity.
5. Keep recordings, exact transcripts, embeddings, permission evidence, tokens, checkpoints and generated private speech outside Git.
6. Hindi-only product means Devanagari hi-IN. English, Hinglish and Romanized Hindi remain deferred.
7. Only claim features supported by the selected model; the current VITS adapter rejects pitch, non-neutral emotion, breathing audio and streaming.
8. Preserve completed source/history; maintain current requirements, registries, tree, changelog, audit and testing evidence.
9. MARK 38 VAANI S2S and MARK 39 CHITRA TTS must never share code, data, weights, dependencies, private media or runtime services.

## Milestones and gates

### M0 — Repository and evidence foundation
State: IMPLEMENTED / TESTED. Maintain provenance, requirements, project rules, private-asset exclusions, branch/test history and repository separation.

### M1 — Hindi frontend and provider contracts
State: TESTED / PARTIAL. Maintain the dependency-free Hindi normalizer, G2P, fail-closed VoiceKit, inference contracts, WAV diagnostics, prosody metadata and fake-provider tests. Exit requires native-speaker G2P review and held-out pronunciation coverage.

### M1.5 — ASSET-007 private intake
State: PARTIAL. Keep the R5 source private. Complete human word-level alignment/forced alignment, record additional clean sessions, verify exact transcripts and review training/adaptation-specific permission. The present pilot cannot be split session-safely or used for training.

### M2 — Rasa Hindi-female-neutral baseline data
State: BLOCKED. Owner accepts gated AI4Bharat Rasa terms in their own Hugging Face account and authenticates locally. Import the pinned revision, reject partial imports and verify manifest, source hashes, transcript, license and train/validation/test isolation.

### M3 — VITS baseline training
State: RECIPE/SCRIPT IMPLEMENTED; NOT RUN. Install-test isolated Python 3.10/3.11 Coqui TTS 0.22.0 + matching PyTorch/TorchAudio. Keep Python 3.12 tools venv unchanged. Confirm hardware/runtime compatibility, rights and explicit experiment authorization before training. Save logs/checkpoints privately. Rasa output is a baseline speaker only.

### M4 — ASSET-007 target-speaker training/adaptation
State: BLOCKED. Define and implement a separate target-speaker adaptation/training workflow only after rights-cleared multi-session ASSET-007 recordings and exact labels exist. Preserve held-out sessions and evaluate identity separately from intelligibility/naturalness.

### M5 — Local inference and model pack
State: ADAPTER SOFTWARE IMPLEMENTED; REAL PACK BLOCKED. The Coqui adapter loads only a local ASSET-007 hi-IN Devanagari VITS pack with permission declaration and SHA-256 manifest. Create metadata/manifest only after a genuine authorized checkpoint exists. Validate metadata/manifest revision match, hashes, sample rate and runtime version before load.

### M6 — Real speech and offline acceptance
State: BLOCKED. Run real Coqui inference locally, generate non-empty PCM-16 WAV, verify network-disabled cold start, run Hindi corpus tests and owner listening. Current fake synthesizer tests are not evidence of real speech.

### M7 — Natural voice controls
State: PARTIAL. Rate scaling, pause insertion and loudness gain are implemented in the adapter. Pitch shift, emotion conditioning, breath synthesis and streaming are currently rejected/unsupported. Add only after model support and objective/listening validation.

### M8 — Native Android tester
State: BLOCKED / PLANNED. Native Kotlin + Jetpack Compose; Liquid Glass only. Start after desktop model/inference passes. Prove complete graph portability, artifact integrity, airplane-mode cold start, memory/latency/thermal performance and physical POCO M6 5G playback. No fake audio.

### M9 — Security and model release
State: PLANNED. Verify code/model/data licences, speaker rights, privacy, provenance, reproducibility, model hashes, human quality, rollback and owner approval before any artifact release or JARVIS integration.

## Testing and acceptance policy

Main CI run #119 passed 168 dependency-free tests on Python 3.10 and 168 on Python 3.12. These tests verify source contracts, fake-synthesizer behavior, model-pack/path/hash gates and synthetic fixture handling. They do not install Coqui/PyTorch, import Rasa data, run VITS training, create a target checkpoint, verify speaker identity, or generate real speech.

The project is complete only when real Hindi audio is generated offline from a permitted target checkpoint, passes held-out and human review, and clears speaker/data/privacy/release checks.

## EthioDeploy status-only control surface — DEC-021

EthioDeploy is used only for a small health/status process, not the TTS backend. The repository-root `main.py` starts a Python-standard-library server on `0.0.0.0:$PORT`; it exposes only `/healthz` and `/v1/status`, rejects write methods, and never accepts text/audio or model artifacts. The status response permanently reports synthesis unavailable. This gives the owner a deployable service-health endpoint without changing CHITRA's local/offline inference rule. The owner must connect the GitHub account and create the EthioDeploy project; deployment is not yet claimed.
