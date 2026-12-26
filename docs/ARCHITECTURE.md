# CHITRA TTS Architecture

## Processing path
~~~text
Text request
   |
   v
Unicode / text normalization
   |
   v
Language and pronunciation frontend
   |
   v
TTS provider contract
   |
   +------ verified local voice reference + exact transcript
   |
   v
Pinned local model/runtime (initial candidate: IndicF5)
   |
   v
PCM/WAV validation and diagnostics
   |
   v
Local playback or downstream application audio layer
~~~

This is a target pipeline. Only the Python provider contract and IndicF5 adapter prototype have been carried forward as source. The complete text frontend, actual inference validation, Android runtime and release pipeline remain pending.

## Layers

### Text frontend
Unicode normalization, punctuation, sentence boundaries, numbers, dates, time, currency, abbreviations, Hindi G2P, pronunciation overrides and code-switch routing. Do not claim a feature merely because the model tokenizer accepts characters.

### Voice asset boundary
Use a stable voice reference ID. Keep the original immutable; use verified working copies. Store only approved metadata and checksums publicly. Private audio and exact transcript stay in owner-controlled local storage. Speaker rights are independent of model and dataset licences.

### Model adapter
Each adapter declares model revision, input/output formats, supported language, reference conditioning, local-only loading, stop/close support and structured errors. For IndicF5, reference WAV plus its exact spoken transcript are required. The current adapter is Hindi-only and uses local_files_only.

### Runtime and diagnostics
Load model files from a pinned local directory. Validate audio bytes, sample rate, channels, finite samples, non-empty output and size limits. The calling application owns playback; the provider owns synthesis and cancellation. Current IndicF5 inference is synchronous and does not expose a cancellation handle.

### Offline boundary
Model download and installation are separate, explicit setup steps. After artifacts are installed, inference must pass with network disabled. No hosted TTS endpoint, cloud inference, telemetry or fallback voice is permitted.

### Failure policy
Missing model, reference, transcript, permission, licence acknowledgement, dependency or unsupported language produces BLOCKED/UNAVAILABLE. Never switch to system TTS or another speaker to make the request appear successful.

### Security and provenance
Pin exact model and source revisions; record hashes and sizes; inspect remote model code and dependency closure. Model code, weights, training dataset and speaker reference require separate licences/provenance. Never package private voice material into Git or a public release.

### Android boundary
Do not choose ONNX or another runtime from documentation alone. First prove export compatibility and operator support, then measure target-device load time, first-audio latency, real-time factor, peak RAM, storage, thermal behavior, battery and airplane-mode cold start. Device feasibility is BLOCKED until measured on a physical target.

## CHITRA end-to-end model and Android application architecture

### 1. Model boundary and provenance
The first implementation candidate is upstream AI4Bharat IndicF5, not a CHITRA-trained checkpoint:
- Model: ai4bharat/IndicF5.
- Pinned revision: fb652a96e508091045890dae5bb99fe511facbcf.
- Pinned source commit recorded by the prototype: 13f7c4d627cc10111aea8fe9c0039462cacacdc7.
- Main weight file: 1,402,789,408 bytes (about 1.31 GiB). The current prototype expects config.json, model.py and model.safetensors plus the runtime dependency closure.
- Inference input contract: target text + local reference-audio prompt + exact text spoken in that prompt.
- Hindi is the initial CHITRA acceptance target.
- Code, weights, dependencies, training-dataset rights and speaker rights are separate gates.

A reference recording is not a trained model. A reference-conditioned result is not proof of fine-tuning or custom training. Never label upstream IndicF5 weights as CHITRA-trained.

### 2. Processing architecture
~~~text
Hindi text input
   |
   v
Local input validation and Unicode normalization
   |
   v
Hindi frontend (punctuation, segmentation, tested number/date expansion,
pronunciation lexicon/G2P when implemented)
   |
   +-------------------------------+
   |                               |
   v                               v
ASSET-007 voice gate           Local model gate
- owner-selected reference    - exact pinned revision
- immutable original          - required model files
- prepared 24 kHz mono WAV    - SHA-256 manifest
- exact crop transcript       - local runtime available
- source/crop fingerprint     - model terms acknowledged
- explicit permission
   |                               |
   +---------------+---------------+
                   |
                   v
          CHITRA TTS Orchestrator
                   |
                   v
       Complete IndicF5 candidate adapter
                   |
                   v
       Validate non-empty finite audio samples
                   |
                   v
       PCM_16 WAV serialization (24 kHz mono target)
                   |
             +-----+-----+
             |           |
             v           v
        Local player  Private local WAV/history
                      + diagnostics report
~~~

This diagram is the required system contract, not evidence that every stage is implemented. The current Python backend is a desktop prototype; Android inference does not yet exist.

### 3. Native Android application layers

**Presentation — Jetpack Compose / Liquid Glass only**
- Focused speech-testing workspace: Hindi text editor, locked ASSET-007 identity, local model/reference readiness, Generate, playback and compact diagnostics.
- Separate simple local setup surfaces for importing/verifying the model pack and selecting/preparing private reference audio.
- Liquid Glass is the only permitted visual style: translucent layered surfaces, restrained blur, soft highlights, fine borders, calm neutral palette, clear contrast and accessible touch targets.
- No futuristic, sci-fi, cyberpunk, neon, HUD, holographic, robot, particle, circuit or alternate flat/web theme.
- Keep UI state separate from inference state. Show explicit loading, ready, blocked, failed and completed states.

**Domain layer**
- PrepareReferenceUseCase: create a private working copy; preserve the original.
- VerifyModelPackUseCase: validate revision, required files, sizes and SHA-256 manifest.
- CheckVoiceReadinessUseCase: check model, reference, exact transcript, permission and terms.
- SynthesizeHindiUseCase: validate text, call the local engine and return structured audio/errors.
- EvaluateHindiCorpusUseCase: run the frozen 12-case corpus locally.
- AnalyzeAudioUseCase: inspect WAV/file diagnostics without claiming voice identity.

**TTS engine boundary**
- Define a Kotlin ChitraInferenceEngine contract with status, synthesize, optional cancel (only if genuinely supported) and close.
- Implement IndicF5AndroidEngine only after a complete export/runtime path is proven.
- Evaluate ONNX Runtime Mobile, LiteRT or ExecuTorch only against the complete graph, tokenizer/frontend, reference conditioning and vocoder. These are candidates, not assumed-compatible runtimes.
- Never make a partial export, fake audio, Android system TTS fallback, hosted API call or alternate speaker substitution.
- If the complete graph cannot run, return BLOCKED and keep Generate disabled.

**Model/artifact layer**
- Bundle weights only when APK/AAB and device-storage constraints are verified. Otherwise provide a versioned .chitra-model offline import using Android Storage Access Framework.
- Copy into app-private storage and verify exact revision, files, sizes and SHA-256 before loading.
- No runtime model download or auto-update.
- Keep private voice audio, transcript, speaker embeddings, keys and generated private speech outside Git and model packs.

**Voice-reference layer**
- ASSET-007 is the only target; no voice picker.
- Keep the original immutable. Prepare a separate mono 24 kHz PCM working clip using only approved trim/resample operations; no EQ, denoise, pitch shifting or timbre alteration.
- Require the exact transcript spoken in the selected crop.
- Bind prepared clip and transcript to source/crop metadata and SHA-256; invalidate on any source/crop change.
- Require explicit permission and model-terms acknowledgements; keep actual private evidence locally.
- Reference conditioning cannot guarantee an exact match. The owner must listen; mismatch is NOT ACCEPTED, never solved by switching voice.

**Audio and storage layer**
- Use app-private storage for reference working copy, model pack, outputs, manifests and diagnostics.
- Target PCM/WAV contract from the current prototype is 24 kHz, mono, PCM_16; validate actual output before saving.
- Provide local play/pause/stop/replay/delete and explicit export/share actions.
- Release model/audio resources across lifecycle changes and report cancellation limitations honestly.

### 4. Offline and security architecture
- Installed app synthesis must work without network.
- No Gemini API, hosted TTS, Cloud Run, Firebase, remote inference, telemetry, analytics, login, ads or runtime model downloads.
- Audit AndroidManifest.xml, merged manifests and dependency graph. Remove INTERNET permission for the baseline app.
- Verify cold start, model load and synthesis in airplane mode and OS-level network denial; capture evidence of no DNS/socket/HTTP requests.
- Use system file-picker grants and app-private storage; no unnecessary broad storage permission.
- Fail closed for missing model, corrupt hash, missing reference/transcript, missing permission, unaccepted terms, unsupported language or unavailable runtime.

### 5. Mandatory Liquid Glass design contract
Liquid Glass is the sole approved UI:
- Calm, restrained, premium glass surfaces; layered translucency; subtle background blur; soft specular edge highlights; thin low-contrast borders; gentle depth and light refraction.
- Quiet neutral palette (soft white, smoke, graphite, one restrained accent), readable typography and accessible controls.
- Glass frames controls without obscuring them. Motion is subtle and respects reduced-motion settings.
- When blur is too expensive, use a visually consistent translucent fallback, not a different design system.

Strictly forbidden: futuristic/cyberpunk/sci-fi styling, neon glow, holograms, HUDs, fake telemetry, robot imagery, circuitry, particle effects, animated grids, extreme gradients, metallic sci-fi panels, excessive animation or alternate themes. Liquid Glass only.

### 6. Android runtime acceptance gate
IndicF5 is currently a Python/Transformers prototype with custom model code and a large weight file. Before Android completion, prove:
1. Every required model component exports and loads with the pinned revision.
2. Reference audio + exact transcript conditioning is preserved.
3. Output checks pass against desktop baseline within documented tolerances.
4. Model/runtime are stored locally; no network is needed.
5. The exact app synthesizes on a physical phone in airplane mode.
6. Cold start, repeated generation, memory, thermal, latency and playback pass.
7. Owner listening confirms ASSET-007 identity.

Primary first device: POCO M6 5G. Record actual Android version, available RAM/storage and chipset from the phone; do not invent specifications. Broader Android compatibility remains unclaimed until tested.

### 7. Release packaging boundary
- Keep source and docs in Git. Do not commit upstream 1.4 GB weights or private voice assets.
- Build a debug APK only after real build/static checks. If the APK exceeds GitHub's ordinary single-file limit, use a Release asset or Actions artifact rather than forcing it into Git.
- If a separate .chitra-model pack is needed, provide checksum-verified offline import; APK must not download it automatically.
- No public release until licence, provenance, privacy, security, offline and owner-acceptance gates pass.
