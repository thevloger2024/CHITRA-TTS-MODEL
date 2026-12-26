# MARK 38 — CHITRA TTS MODEL Master Plan

Snapshot: 2026-12-26  
Status: research, prototype and Windows test harness foundation; no new model trained

## 1. Mission
Build a maintainable Hindi-first TTS engine that can run locally without hosted inference, has measurable speech quality, preserves the selected speaker identity only with required permission, and can later be evaluated for offline Android deployment. CHITRA is an independent model-engineering project; JARVIS may consume a verified release later, but JARVIS is not the development workspace for this repository.

## 2. Scope
In scope: research, model/runtime comparison, local text normalization, pronunciation/G2P, voice-reference handling, provider interfaces, local prototype, audio diagnostics, reproducible benchmarks, offline runtime evaluation, model provenance, tests and eventual approved model artifacts.

Out of scope for the initial baseline: hosted TTS, cloud inference, online speech-generation services, silent system-TTS fallback, unreviewed speaker cloning, private voice media in Git, Android app features unrelated to speech synthesis, and claims of a custom-trained model before one exists.

## 3. Development sequence

### M0 — Repository and evidence baseline
Preserve the source JARVIS TTS research pack and its origin. Create project rules, requirements, architecture, registries, logs and CI. Import only TTS-specific Python contracts and IndicF5 adapter prototype.
Exit: file tree and provenance are complete; no private media or model weights are present.

### M1 — Reproduce portable contract tests
Compile the CHITRA Python package. Run unit tests for the voice contract, fail-closed rights gates and WAV helpers. Keep test doubles labelled as test doubles, not a synthesizer.
Exit: CI passes on the supported Python test matrix; tests do not require model weights.

### M2 — Prepare a controlled local IndicF5 environment

Candidate reassessment (2026-12-26): keep IndicF5 as the first ASSET-007 reference-conditioning candidate. The current Indic-Speak card says it does not support voice cloning, so it is not a valid replacement for the target-speaker objective. See `RESEARCH/CURRENT_MODEL_REASSESSMENT_2026-12-26.md` and DEC-008.


Current harness status (2026-12-26): root-level PowerShell setup/start entrypoints, Python 3.10 x64/tool/disk preflight, local dependency freeze, exact weight-size check, local SHA-256 model manifest and verify-before-load path are implemented. The GUI can open before reference/model setup. The prepared reference transcript is now cryptographically bound to the selected source/crop fingerprint. Owner-PC installer, gated model download, exact transcript, and real inference remain unverified.

Review the current official model card, source revision, licence, model code and dependencies. Install the isolated Python environment without changing unrelated Python installations. Obtain pinned model artifacts only after reviewing access conditions; verify files and hashes.
Exit: local runtime and model artifacts are available with provenance; no inference claimed yet.

### M3 — First offline Hindi inference

Current state: BLOCKED. This work runtime has no local IndicF5 weights and no working Hugging Face DNS/network route. The exact transcript of the selected ASSET-007 prompt is not available in the repo; it must be verified from the private recording rather than invented. The Windows path now detects a changed source recording/crop and refuses to reuse a stale transcript. No actual synthesis has been run.

Verify authorized local reference audio, exact reference transcript and permission. Run the pinned candidate strictly from local files with network disabled. Keep inputs and output private; record command, environment, runtime, result and error.
Exit: repeatable, valid Hindi WAV generation in airplane/offline mode. This proves candidate inference only, not voice similarity or release quality.

### M4 — Voice identity and speech-quality review
Run a predeclared Hindi test corpus, blind listening and supporting objective diagnostics. Evaluate speaker identity separately from intelligibility and naturalness. Reject the candidate if the permitted target identity or quality thresholds are not met.
Exit: reviewed comparison report with fixed criteria.

### M5 — Hindi text front end
Implement Unicode normalization, number/date/time expansion, punctuation segmentation, pronunciation dictionary and G2P. Build regression tests for conjuncts, schwa deletion, nukta, nasalization and mixed Hindi-English text.
Exit: frozen Hindi pronunciation corpus passes.

### M6 — Robustness and prosody
Measure duration, pauses, pitch/energy where exposed by the model, chunk continuity, cancellation, memory and thermal behavior. Add only controls that the chosen model actually supports.
Exit: robustness and quality error budgets pass.

### M7 — Runtime/mobile feasibility
Profile target hardware and Android version before selecting ONNX or another runtime. Check exact operators, ABI, packaging, memory, latency, thermal and offline startup. Quantize only after measuring quality changes.
Exit: real target-device offline tests pass. Desktop tests do not satisfy this gate.

### M8 — Optional speaker adaptation or custom training
Consider only when the pretrained baseline demonstrably fails agreed thresholds. Obtain sufficient permission-cleared, transcribed and correctly split data. Preserve train/validation/held-out sets, checkpoint provenance and rollback.
Exit: held-out tests show improvement without identity drift or reduced intelligibility. Training is never assumed or automatic.

### M9 — Release and downstream integration
Complete licences, privacy/security checks, provenance, reproducibility, benchmarks and rollback. Publish approved model artifacts to Hugging Face only after every release gate passes. Integrate into JARVIS only through its documented provider boundary and a separate reviewed change.
Exit: owner-approved versioned model release and reproducible downstream integration.

## 4. State and reporting
Every feature uses PLANNED, IMPLEMENTED, TESTED, VERIFIED or BLOCKED. Distinguish source porting from actual inference. Record exact evidence; never convert missing data into a success claim.

## 5. Complete native Android application and offline model implementation plan

The Android tester is a delivery surface for the model, not a substitute for the model. See docs/ARCHITECTURE.md for the full layer diagram, data contract, voice/model boundaries, privacy and Liquid Glass design system. The one-shot Google AI Studio instruction is docs/GOOGLE_AI_STUDIO_MASTER_PROMPT.md.

### Android app work package
1. Build a native Kotlin + Jetpack Compose Android app in CHITRA. No web wrapper or WebView.
2. Implement Liquid Glass-only testing UI: Hindi text input, locked ASSET-007 identity, local model/reference readiness, generation/playback, local output history and diagnostics.
3. Add private reference selection/preparation, exact-crop transcript binding, permission/terms gates and source fingerprint invalidation.
4. Add a versioned local model-pack import/bundling path with exact revision, file, size and SHA-256 verification. No runtime network download.
5. Port the complete IndicF5 graph only after export/runtime investigation. ONNX Runtime Mobile, LiteRT and ExecuTorch remain candidates until the complete graph, conditioning, tokenizer and decoder/vocoder are proven.
6. Reproduce the desktop baseline for the same input/reference pair; preserve ASSET-007 conditioning and never substitute a voice.
7. Build, lint and test the APK, then verify real offline inference on the physical target phone. A UI build alone does not pass the model gate.

### Model completion definition
CHITRA is not complete merely because the app builds. Completion requires repeatable local Hindi WAV generation from the pinned candidate, offline cold-start and synthesis, owner ASSET-007 listening/identity review, Hindi frontend and quality acceptance, reliability/performance evidence, and documented artifact provenance. A custom CHITRA-trained checkpoint is a separate optional milestone and cannot be claimed without actual training and held-out evaluation evidence.

### Google AI Studio handoff
Use Google AI Studio Build mode, select Build an Android app, import thevloger2024/CHITRA-TTS-MODEL, then paste the single prompt in docs/GOOGLE_AI_STUDIO_MASTER_PROMPT.md. AI Studio is only the code-generation/build environment; app inference must remain local and offline. Do not upload private ASSET-007 audio or transcript to AI Studio/GitHub; select it from local phone storage inside the app.
