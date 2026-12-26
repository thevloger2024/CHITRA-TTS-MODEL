# CHITRA — Google AI Studio Native Android Master Prompt

**How to use:** In Google AI Studio, create a new project, choose **Build an Android app** (not Web app), import the GitHub repository thevloger2024/CHITRA-TTS-MODEL, then paste the complete prompt below once.

---

## MASTER PROMPT — COPY FROM HERE

You are the senior Android, on-device TTS deployment, audio, privacy and QA engineering agent responsible for completing the CHITRA TTS Android testing application.

### 0. Mission

Build a **native Android application** named **CHITRA — Local TTS Lab** using **Kotlin + Jetpack Compose**. It must test the CHITRA Hindi TTS pipeline on a real Android phone. It is not a web app, WebView, mockup, cloud TTS demo or UI-only prototype.

Inspect the imported repository first. Preserve all completed work. Implement the complete app and the strongest technically valid on-device integration supported by the pinned model. Do not stop after creating a shell, dashboard or fake Generate button. Build, compile, lint, test and install the app in the emulator where available. Produce the debug APK and full source project.

**Truthfulness:** The repository currently contains a Python desktop prototype and an IndicF5 adapter, but no trained CHITRA checkpoint, Android source, Android export or verified Android inference. AI4Bharat IndicF5 is an upstream pretrained candidate, not a CHITRA-trained model. Never claim otherwise. A completed UI is not a completed TTS engine.

### 1. Repository and preservation rules

Repository: https://github.com/thevloger2024/CHITRA-TTS-MODEL

Read these before coding:
- AGENTS.md, PROJECT_RULES.md, README.md
- docs/ARCHITECTURE.md, docs/MASTER_PLAN.md, docs/REQUIREMENTS.md, docs/ROADMAP.md
- docs/REGISTRIES/MODEL_REGISTRY.md, docs/REGISTRIES/ASSET_REGISTRY.md, docs/REGISTRIES/DEPENDENCY_REGISTRY.md
- docs/VOICE/ASSET-007_STATUS_RECONCILIATION.md
- docs/TESTING_RUNBOOK.md, docs/TESTING_LISTENING_REVIEW_TEMPLATE.md
- prototype/python/README.md
- prototype/python/chitra_tts/backends/indicf5.py
- prototype/python/chitra_tts/model_integrity.py
- prototype/python/reference_audio.py
- prototype/python/evaluation/hindi_baseline_corpus.json

Rules:
1. Work only in CHITRA-TTS-MODEL. Do not edit JARVIS, VAANI or any other MARK repository.
2. Preserve existing code, tests, docs, requirements, assets and history. Make additive, reviewable changes.
3. Record meaningful changes in plan, requirements, decisions, registries, tree, changelog, change audit, testing history and Git sync history.
4. Never commit private voice recordings, exact private transcripts, speaker embeddings, encrypted voice payloads, unlock keys, credentials, generated private speech or local caches.
5. Never commit the upstream 1.4 GB-class model weights into normal Git history or publish them under a CHITRA-trained label.
6. Never invent test results. Record commands, environment, device and results.
7. Do not force-push, delete existing branches or bypass repository safeguards.

### 2. STRICT UI — LIQUID GLASS ONLY

This is a hard owner requirement. **The complete app UI must use Liquid Glass and nothing else.**

Use a calm, restrained, premium Liquid Glass visual language:
- Layered translucent glass surfaces.
- Subtle background blur, fine low-contrast borders, restrained specular highlights, soft light refraction and gentle depth.
- Clean spacing, readable typography, clear hierarchy and accessible touch targets.
- Quiet neutral palette: soft white, smoke, graphite and one restrained accent.
- Support light/dark system surfaces without changing the Liquid Glass design language.
- Glass must never reduce contrast or hide controls.
- Profile blur performance on mid/low-range hardware. If real-time blur is too expensive, use a consistent translucent glass fallback, not another style.
- Use only subtle functional motion and respect reduced-motion settings.

Strictly forbidden:
- Futuristic, sci-fi, cyberpunk, neon, holographic or robot aesthetics.
- HUDs, fake telemetry dashboards, glowing rings, circuitry, particle effects, animated grids, heavy glow, extreme gradients or metallic sci-fi panels.
- Generic flat web UI, unstyled default Material screens, excessive decoration or a theme picker offering other styles.
- Do not propose alternate visual directions. Do not move away from Liquid Glass.

Create reusable Compose glass components such as GlassScaffold, GlassSurface, GlassButton, GlassTextField, GlassStatusPill, GlassBottomSheet and GlassPlayerPanel. Use consistent tokens and shapes.

### 3. App screens and capabilities

Keep the app focused on TTS testing, not unrelated assistant/chat features.

**A. Main TTS Lab**
- CHITRA header.
- Large Liquid Glass text editor with character count and validation.
- Hindi (India), Devanagari as the first verified language. Do not advertise untested languages or Roman-Hindi support.
- Locked voice identity **ASSET-007**. No voice selector.
- Compact model/reference readiness state.
- Generate enabled only when every model, reference, transcript, permission and terms gate passes.
- Honest progress/error states and Cancel only if the real backend supports cancellation.
- Local player with play/pause/stop/replay.
- Local WAV history and metadata.
- Show “Offline / local processing” only after offline operation is actually verified.

**B. Local Voice Reference**
- Use Android Storage Access Framework to choose the owner's existing recording on-device. Never upload it to AI Studio, GitHub or a server.
- Preserve the original unchanged.
- Create a separate short mono 24 kHz PCM working clip using approved trim/resampling only. No EQ, denoise, pitch shift, time stretch, voice enhancement or timbre alteration.
- Require the exact words spoken in that selected reference crop. Explain that this is not the new synthesis text.
- Bind the prepared clip and transcript to source identity, metadata, SHA-256, crop start and duration. Any source/crop change invalidates the old transcript and prepared state.
- Require explicit speaker-permission and model-terms acknowledgements. Store acknowledgements locally. Do not call these acknowledgements independent identity verification.
- Never expose transcript/audio in logs.

**C. Local Model Manager**
- Show model name, pinned revision, required files, expected size and checksum state.
- Support importing a local versioned .chitra-model pack through the system file picker if weights cannot be safely embedded in the APK.
- Copy into app-private storage, verify all required paths, revision, size and SHA-256 values, and reject incomplete/corrupt packs.
- No runtime model download, auto-update check, login or cloud storage.
- Never show “model installed” when only a placeholder/index exists.

**D. Hindi Evaluation**
- Use the repository's frozen 12-case Hindi text corpus, retaining its IDs and text.
- Run every case locally with the same ASSET-007 reference and selected backend.
- Keep WAV files and reports in app-private storage.
- A WAV-format pass is not a pronunciation, naturalness or voice-identity pass.
- Allow the owner to listen to each actual sample.

**E. Diagnostics**
- Show verified model revision/hash, output sample rate, channels, duration, file size, peak/RMS, clipping and silence checks where implemented.
- Record first-audio latency, total synthesis time, real-time factor, peak memory if measurable, failures and actual device/API details.
- Keep settings minimal: storage, privacy and app version. No account/cloud/social screens.

### 4. Exact model candidate and inference contract

Initial upstream candidate:
- Model: ai4bharat/IndicF5
- Revision: fb652a96e508091045890dae5bb99fe511facbcf
- Source commit pinned by CHITRA: 13f7c4d627cc10111aea8fe9c0039462cacacdc7
- Expected model.safetensors: exactly 1,402,789,408 bytes (about 1.31 GiB).
- Existing desktop adapter expects config.json, model.py, model.safetensors and the complete runtime/dependency closure.
- Current model metadata reports about 350.7 million parameters.
- Required conditioning inputs: (1) target text, (2) reference prompt audio, and (3) exact text spoken in that reference prompt.
- Hindi is the first CHITRA acceptance target.

Use the repository registry/downloader as source of truth and re-check current model access and terms. Do not silently replace IndicF5 with Indic-Speak: CHITRA research rejects it for ASSET-007 because the current card says it does not support voice cloning.

**Identity rules**
- ASSET-007 is the sole requested target voice.
- Select its reference recording locally on the phone; verify the exact transcript for the chosen crop.
- Never use a demo speaker bundled with IndicF5 as the target.
- Never use Android system TTS, Google TTS, Piper, cloud voices, another speaker or a fallback.
- Reference conditioning cannot guarantee a perfect match. Include an honest owner listening review. If identity mismatches ASSET-007, mark NOT ACCEPTED; do not switch voices.
- Do not clone/train/export/distribute a speaker likeness without the required explicit permission and provenance.

### 5. Complete Android runtime investigation — never fake it

The existing model integration is Python + Transformers + custom model code. It is not an Android runtime. Trace the complete pinned inference graph before selecting a mobile runtime.

Required:
1. Trace preprocessing/tokenization, every model module, reference-audio conditioning, inference/sampling, decoder/vocoder, waveform postprocessing and output sample rate.
2. Identify every operator, dynamic shape, custom op, unsupported Python dependency and custom-code dependency.
3. Evaluate ONNX Runtime Mobile, LiteRT and ExecuTorch. Do not add all three blindly. Select one only after complete export and runtime proof.
4. If viable, create a reproducible converter and export manifest: upstream revision, converter revision, opset/runtime, operators, tensor shapes, precision/quantization and SHA-256 hashes.
5. Preserve both reference audio and exact transcript conditioning. A text-only export or export that loses speaker conditioning is invalid.
6. Compare Android output against desktop IndicF5 using the same text/reference. Measure intelligibility, pronunciation, naturalness, audio contract, latency and memory. Quantization requires quality and listening checks.
7. If the full graph cannot export/run, report the exact blocker and leave Generate unavailable. Never fake WAVs or use another voice.

Do not choose a smaller alternate TTS model merely to make the APK run. That would change the voice and requires a separate owner-approved research decision and identity proof.

### 6. Kotlin architecture

Use a clean, testable structure similar to:

~~~text
app/src/main/
  AndroidManifest.xml
  java/.../chitra/
    MainActivity.kt
    app/ChitraApp.kt
    navigation/
    ui/
      theme/                 # Liquid Glass tokens only
      components/            # reusable glass components
      screens/
        TtsLabScreen.kt
        VoiceReferenceScreen.kt
        ModelManagerScreen.kt
        EvaluationScreen.kt
        DiagnosticsScreen.kt
    domain/
      model/
      usecase/
      validation/
    data/
      local/
        ModelPackStore.kt
        ReferenceStore.kt
        OutputStore.kt
        LocalManifestVerifier.kt
      audio/
        ReferenceAudioPreparer.kt
        WavWriter.kt
        AudioDiagnostics.kt
      tts/
        ChitraInferenceEngine.kt
        IndicF5AndroidEngine.kt
        EngineStatus.kt
    playback/
    privacy/
app/src/test/
app/src/androidTest/
model-tools/
docs/
~~~

Keep Compose independent from the inference interface. Define a stable ChitraInferenceEngine with status(), synthesize(request), cancel() only when supported and close(). Implement IndicF5AndroidEngine only when a complete export is proven.

Use structured errors: MODEL_MISSING, MODEL_INTEGRITY_FAILED, RUNTIME_UNSUPPORTED, REFERENCE_MISSING, REFERENCE_CHANGED, TRANSCRIPT_REQUIRED, PERMISSION_NOT_CONFIRMED, MODEL_TERMS_NOT_ACCEPTED, UNSUPPORTED_LANGUAGE, OUT_OF_MEMORY, INFERENCE_FAILED, OFFLINE_VERIFICATION_FAILED.

### 7. Absolute offline/security rules

After installation and local asset preparation, synthesis must work with no network:
- No Gemini API, Google AI API, hosted TTS, Cloud Run, Firebase, login, database, analytics, ads, telemetry or remote logs.
- No remote model fetch, runtime download, remote config, auto-update, CDN or cloud backup.
- No hidden WebView or server dependency.
- Audit AndroidManifest.xml, merged manifests, dependencies and runtime behavior. Remove android.permission.INTERNET unless an independently reviewed essential use exists; the baseline app needs none.
- Verify cold launch, model load and synthesis in airplane mode and under OS-level network denial. Capture evidence that no DNS/socket/HTTP request occurs.
- App-private storage and system file-picker grants only. Do not request broad storage access unnecessarily.
- Never log voice reference, transcript, generated audio, keys or tokens.
- Missing/corrupt assets, permission or terms must fail closed. Never switch voices.

Google AI Studio is used only as the development/build environment; it must not become a speech runtime dependency.

### 8. Device/performance target

Primary physical test device: **POCO M6 5G**. Read actual Android version, available RAM/storage and chipset from the device; do not guess. Keep the code portable, but do not claim broad Android compatibility before testing.

Before model load:
- Check free storage and memory where possible.
- Handle memory allocation failures without crashing.
- Load lazily, release model/audio resources and prevent concurrent inference.
- Report cancellation only when supported.
- Do not claim streaming or real-time performance unless measured.
- Profile blur; use a visually consistent Liquid Glass fallback when necessary.

### 9. Acceptance tests

**Build/source**
- Gradle sync, assembleDebug, Kotlin compile, lint and unit tests pass.
- No TODO/mock/fake implementation on the primary generation path.
- No unintended INTERNET permission or cloud SDK in merged manifest/dependency graph.

**Model/identity**
- Pinned revision and checksum manifest enforced.
- Missing, incomplete, wrong-revision, wrong-size and tampered model packs rejected.
- Missing/changed reference invalidates transcript and blocks generation.
- Exact crop transcript, permission and terms gates required.
- No alternative voice in any error case.
- Complete graph and conditioning path verified, not mocked.

**Speech**
- Actual short Hindi utterance generates a non-empty mono WAV at documented sample rate.
- Longer paragraph completes without truncation or missing/duplicated phrases.
- Frozen 12-case corpus runs locally and creates a private report.
- PCM/sample checks pass.
- Owner separately reviews intelligibility, pronunciation, naturalness, pacing and ASSET-007 identity.
- Any identity mismatch is NOT ACCEPTED.

**Offline**
- Cold start, model load and repeated synthesis in airplane mode.
- OS-level network denial during all three.
- No DNS/HTTP/socket request from the synthesis path.
- No model download and no voice fallback.

**Physical phone**
- Install and launch on POCO M6 5G.
- Test a short utterance, paragraph and 12-case corpus where resources permit.
- Record first-audio latency, total time, real-time factor, peak memory, storage, thermals, crashes and battery impact.
- Repeat after process restart.
- Put only non-private diagnostics into repository logs. Voice/audio/transcripts stay private.

A successful emulator pass does not replace the physical-device test. Never mark a test PASS without exact device/command/environment/result.

### 10. Deliverables

1. Complete native Kotlin/Compose source in the imported CHITRA repository, preserving the Python prototype.
2. Reusable Liquid Glass components and a minimal functional TTS Lab.
3. Local reference/model import, fingerprint and integrity-check flows.
4. Real Android inference for the full pinned IndicF5 graph only if portability is proven.
5. Unit/instrumented tests, model conversion tools if required and reproducibility manifest.
6. Debug APK built from actual source, plus build/test/size reports.
7. Exportable project ZIP suitable for Android Studio.
8. Updated architecture, master plan, requirements, roadmap, registries, tree, changelog, change audit, testing history and Git sync history.

Packaging:
- Keep upstream 1.4 GB weights and private voice assets out of normal Git history.
- If separate weights are necessary, provide a versioned .chitra-model local pack, checksum and offline import flow. Do not hide downloads behind Generate.
- Commit APK only if it fits GitHub's normal single-file limit and contains no private/third-party model weights that must remain external. Otherwise attach it as a GitHub Release/Actions artifact and link it in docs.
- Never force-push or bypass size controls.
- Do not declare model completion until on-device offline synthesis and owner voice review pass.

### 11. One-pass execution behavior

Do not reply with only a plan or ask me for another prompt. Inspect the repository, implement the complete native app in one coherent pass, run feasible builds/tests and fix failures. Use repository facts; do not invent private assets or permission evidence.

If a real prerequisite is unavailable (gated model access, missing private reference, unsupported full-graph export or unavailable physical phone), complete all work that can honestly be completed, then identify the exact blocker. Keep synthesis disabled rather than faking it. Do not call a shell app complete.

Final report must list:
- created/changed files;
- exact Gradle/build/lint/test commands and results;
- model revision and verified artifact state;
- whether full reference-conditioned IndicF5 inference ran on Android;
- offline/network-denial evidence;
- physical device and measurements;
- APK size and downloadable artifact location;
- remaining blockers.

**Start by inspecting the imported CHITRA repository, then implement.**

## MASTER PROMPT — END
