# CHITRA TTS Architecture

## Current implementation boundary

CHITRA contains dependency-free provider contracts, a fail-closed `VoiceKit`, local reference-audio utilities, WAV diagnostics and a Hindi text evaluation corpus. DEC-019 selects an optional local VITS-from-scratch training path for Hindi female neutral speech. **No trained checkpoint or active synthesis backend exists yet.** The former IndicF5 integration remains retired. No real CHITRA synthesis or Android inference is currently possible.

## Target processing path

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
Prosody planner (pause, emotion and intonation metadata)
   |
   v
TTS provider contract / VoiceKit
   |
   +------ verified local ASSET-007 reference + exact transcript
   |
   v
MODEL SELECTION GATE — currently BLOCKED (no approved backend)
   |
   v
Future owner-approved local model/runtime
   |
   v
PCM/WAV validation and diagnostics
   |
   v
Local playback or downstream application audio layer
~~~

The diagram describes a future target, not a working synthesis path. Contracts, reusable utilities and metadata-only prosody planning are implemented; no acoustic synthesis path is active.

## Layers

### Text frontend
Future work includes Unicode normalization, punctuation, sentence boundaries, numbers, dates, time, currency, abbreviations, Hindi G2P, pronunciation overrides and code-switch routing. Do not claim a feature merely because a future model tokenizer accepts characters.

### Prosody contract and planner

The backend-independent prosody layer carries validated loudness, emotion, pause-scale and optional sentence-emotion settings in `VoiceRequest`. It preserves the existing rate/pitch request fields. `VoiceKit.plan_prosody()` returns a deterministic text-segment plan with punctuation-based intonation hints, pause events and optional breath-placement markers. It does not generate audio or breathing sounds. A future approved backend must explicitly implement the controls it supports and must not silently ignore unsupported settings. Audible prosody, naturalness and emotional accuracy remain BLOCKED until real offline inference and human listening review.

### Voice asset boundary
Use a stable voice reference ID. Keep the original immutable; use verified working copies. Store only approved metadata and checksums publicly. Private audio and exact transcript stay in owner-controlled local storage. Speaker rights are independent of model and dataset licences. ASSET-007 is the sole target; no alternate speaker is permitted.

### Provider contract and model adapter
The dependency-free `VoiceBackend` protocol declares status, synthesis, stop and close behavior. `VoiceKit` validates identity, offline-only status, rights, input bounds and audio output. There are currently **zero active backend implementations**. A future adapter must declare model/source revision, input/output formats, supported languages, reference conditioning, local-only loading, cancellation/close support and structured errors. It must be added only after a separate owner-approved model decision.

### Runtime and diagnostics
The generic WAV diagnostics validate file format, sample rate, channels, finite sample values and signal properties. The generic Hindi evaluation runner accepts an injected backend and writes private local reports. CI runs it only with fake test backends; those tests do not perform speech synthesis or approve a model.

### Offline boundary
There is no model download or inference setup workflow in the current project. A future artifact acquisition must be explicit and separately approved. After artifacts are installed, inference must pass with network disabled. No hosted TTS endpoint, cloud inference, telemetry or fallback voice is permitted.

### Failure policy
Missing backend, model, reference, transcript, permission, licence acknowledgement, dependency or unsupported language must produce BLOCKED/UNAVAILABLE. Never switch to system TTS or another speaker to make the request appear successful. With no backend selected, generation remains unavailable.

### Security and provenance
For any future candidate, pin exact model and source revisions; record hashes and sizes; inspect model code and dependency closure. Model code, weights, training dataset and speaker reference require separate licences/provenance. Never package private voice material into Git or a public release.

### Android boundary
Do not choose ONNX, LiteRT, ExecuTorch or another runtime from documentation alone. First approve a model and prove complete export/operator compatibility, then measure target-device load time, first-audio latency, real-time factor, peak RAM, storage, thermal behavior, battery and airplane-mode cold start. Device feasibility is BLOCKED until measured on a physical target.

## CHITRA end-to-end model and Android architecture

### 1. Model boundary and provenance
No active model is selected. IndicF5 was the first historical proof-of-concept candidate and has been retired from active implementation. No replacement candidate is implied. Any future candidate must be approved separately before its source, code, weights or runtime are added.

A reference recording is not a trained model. Reference conditioning, speaker adaptation/fine-tuning and training from scratch are distinct processes. Never label an upstream checkpoint as CHITRA-trained.

### 2. Future processing architecture
~~~text
Hindi text input
   |
   v
Local input validation and Unicode normalization
   |
   v
Hindi frontend (planned)
   |
   +-------------------------------+
   |                               |
   v                               v
ASSET-007 voice gate           Approved local model gate
- owner-selected reference    - candidate decision approved
- immutable original          - source/revision pinned
- prepared working WAV        - local artifact verified
- exact crop transcript       - runtime/dependencies checked
- source/crop fingerprint    - licence and terms reviewed
- explicit permission
   |                               |
   +---------------+---------------+
                   |
                   v
          CHITRA TTS Orchestrator
                   |
                   v
          Approved local backend
                   |
                   v
       Validate non-empty finite audio
                   |
                   v
       PCM/WAV serialization and diagnostics
                   |
             +-----+-----+
             |           |
             v           v
        Local player  Private local WAV/history
                      + diagnostics report
~~~

This is a future contract, not evidence that the stages are implemented. Generate must remain blocked until all model and voice gates pass.

### 3. Native Android application layers

**Presentation — Jetpack Compose / Liquid Glass only**
- Focused speech-testing workspace: Hindi text editor, locked ASSET-007 identity, local readiness and compact diagnostics.
- Show a clear “No approved model selected” state. Disable Generate and hide any misleading model download action until a candidate is approved.
- Separate local reference preparation surfaces may be implemented without uploading private material.
- Liquid Glass is the only permitted visual style: translucent layered surfaces, restrained blur, soft highlights, fine borders, calm neutral palette, clear contrast and accessible touch targets.
- No futuristic, sci-fi, cyberpunk, neon, HUD, holographic, robot, particle, circuit or alternate flat/web theme.
- Keep UI state separate from inference state. Show explicit loading, ready, blocked, failed and completed states.

**Domain layer**
- PrepareReferenceUseCase: create a private working copy; preserve the original.
- CheckVoiceReadinessUseCase: check reference, exact transcript and permission when a future provider requires them.
- SynthesizeHindiUseCase: validate text and call only an approved local engine; return structured errors.
- EvaluateHindiCorpusUseCase: run the frozen 12-case corpus only after a backend is approved.
- AnalyzeAudioUseCase: inspect WAV/file diagnostics without claiming voice identity.

**TTS engine boundary**
- Define a Kotlin ChitraInferenceEngine contract with status, synthesize, optional cancel (only if genuinely supported) and close.
- Do not implement a model-specific engine until a new candidate is separately approved and complete local portability is proven.
- Evaluate ONNX Runtime Mobile, LiteRT or ExecuTorch only against the complete selected graph, tokenizer/frontend, reference conditioning and vocoder. These are not assumed-compatible runtimes.
- Never make a partial export, fake audio, Android system TTS fallback, hosted API call or alternate-speaker substitution.
- If no approved engine or complete runtime exists, return BLOCKED and keep Generate disabled.

**Model/artifact layer**
- No model pack, weights, downloader or model manager is currently active.
- Add a versioned local artifact/import path only after a future candidate decision defines exact source, revision, files, sizes, checksums and licences.
- No runtime model download or auto-update.
- Keep private voice audio, transcript, speaker embeddings, keys and generated private speech outside Git and public model packs.

**Voice-reference layer**
- ASSET-007 is the only target; no voice picker.
- Keep the original immutable. Prepare a separate mono 24 kHz PCM working clip using only approved trim/resample operations; no EQ, denoise, pitch shifting or timbre alteration.
- Require the exact transcript spoken in the selected crop whenever the future selected backend needs it.
- Bind the prepared clip and transcript to source/crop metadata and SHA-256; invalidate on any source/crop change.
- Require explicit permission and any candidate-specific terms acknowledgement; keep actual private evidence locally.
- Reference conditioning cannot guarantee an exact match. The owner must listen; mismatch is NOT ACCEPTED, never solved by switching voice.

**Audio and storage layer**
- Use app-private storage for reference working copy, outputs and diagnostics.
- Validate actual output format before saving. Do not hardcode a model's sample rate before selection.
- Provide local play/pause/stop/replay/delete and explicit export/share actions only for genuine generated audio.
- Release model/audio resources across lifecycle changes and report cancellation limitations honestly.

### 4. Offline and security architecture
- Any future installed-app synthesis must work without network.
- No Gemini API, hosted TTS, Cloud Run, Firebase, remote inference, telemetry, analytics, login, ads or runtime model downloads.
- Audit AndroidManifest.xml, merged manifests and dependency graph. Remove INTERNET permission for the baseline app.
- Verify cold start, model load and synthesis in airplane mode and OS-level network denial; capture evidence of no DNS/socket/HTTP requests.
- Use system file-picker grants and app-private storage; no unnecessary broad storage permission.
- Fail closed for missing backend, model, reference, transcript, permission, licence acknowledgement, dependency or unsupported language.

### 5. Mandatory Liquid Glass design contract
Liquid Glass is the sole approved UI:
- Calm, restrained glass surfaces; layered translucency; subtle background blur; soft specular edge highlights; thin low-contrast borders; gentle depth and light refraction.
- Quiet neutral palette (soft white, smoke, graphite, one restrained accent), readable typography and accessible controls.
- Glass frames controls without obscuring them. Motion is subtle and respects reduced-motion settings.
- When blur is too expensive, use a visually consistent translucent fallback, not a different design system.

Strictly forbidden: futuristic/cyberpunk/sci-fi styling, neon glow, holograms, HUDs, fake telemetry, robot imagery, circuitry, particle effects, animated grids, extreme gradients, metallic sci-fi panels, excessive animation or alternate themes. Liquid Glass only.

### 6. Android runtime acceptance gate
No runtime is approved. Before Android completion, a future candidate must:
1. Pass the written owner-approval and licence/provenance gate.
2. Run the complete selected model graph and preserve any required reference conditioning.
3. Produce output that passes the desktop baseline and listening review.
4. Load from local storage without network access.
5. Synthesize on a physical phone in airplane mode.
6. Pass cold start, repeated generation, memory, thermal, latency and playback checks.
7. Receive the owner's ASSET-007 identity review.

Primary first device: POCO M6 5G. Record actual Android version, available RAM/storage and chipset from the phone; do not invent specifications. Broader Android compatibility remains unclaimed until tested.

### 7. Release packaging boundary
- Keep source and docs in Git. Do not commit model weights or private voice assets.
- If a future model pack is needed, provide versioned checksum-verified offline import; APK must not download it automatically.
- Build a debug APK only after real build/static checks. If the APK exceeds GitHub's ordinary single-file limit, use a Release asset or Actions artifact rather than forcing it into Git.
- No public release until licence, provenance, privacy, security, offline and owner-acceptance gates pass.

## Private voice dataset preparation boundary

A separate local-only data-preparation utility accepts VAD segment manifests and uses user-installed FFmpeg to convert each clip to mono 24 kHz signed PCM-16 WAV. It writes a local JSONL manifest, SHA-256 hashes, a blank transcript template and metadata. Only human-checked transcript entries explicitly marked `verified: true` are included as text. It does not call ASR, synthesize, create embeddings, adapt or train a model.

The first intake contains four coarse VAD windows (34.29 seconds total). VAD boundaries are not sentence boundaries; exact text and language remain pending. No split is assigned because a single short recording session cannot support leakage-safe train/validation/test evaluation. The data folder is ignored by Git; public commits contain generic code/tests/docs only. See `docs/VOICE/PRIVATE_DATASET_PREPARATION.md`.

Dataset preparation is not a TTS backend or model-selection decision. Training readiness remains false until exact transcripts are human-verified, a sufficiently varied permission-cleared corpus exists, leakage-safe session splits are defined, speaker rights are reviewed for the proposed use, and a separately approved local model candidate is selected.
## Language frontend foundation (2026-12-26)

A reusable, dependency-free language frontend now sits before the provider boundary as an optional preparation component. It returns normalized text and IPA metadata separately. It must not rewrite the TTS request automatically or pass IPA to a future model unless that model explicitly documents and passes tests for phoneme input. The current frontend implements basic Hindi/English normalization, script-based mixed-token routing and partial G2P; see LANGUAGE_FRONTEND.md for exact support and limitations. No TTS backend is currently approved, so synthesis remains unavailable.
## Hindi-only input integration update — 2026-12-26

The active CHITRA text boundary accepts only Devanagari Hindi (hi-IN). The previous English, Hinglish, Romanized-Hindi and automatic language-routing paths are retired from the active request contract. Numeric digits and a limited symbol set are expanded into Hindi words. The existing optional language frontend is now strict Hindi-only.

Every VoiceKit.synthesize(VoiceRequest) call runs HindiOnlyFrontend first. VoiceKit then passes a PreparedHindiRequest containing normalized Devanagari text, word-level Hindi phoneme strings, rate, pitch, locale and output format to the provider contract. The phoneme sequence is now part of the model boundary, but its accuracy remains partial and needs a larger reviewed lexicon and medial-schwa work.

The owner-approved future model path is a CHITRA-owned monolingual Hindi phone encoder, duration/prosody module, acoustic decoder and Hindi vocoder. This remains a design direction only: no neural model, vocoder, checkpoint, training loop or synthesis backend has been implemented. Training remains blocked by insufficient verified data and speaker-rights prerequisites. See docs/HINDI_ONLY_TTS_BLUEPRINT.md.


## Language frontend v2 — implementation boundary

The active optional Python frontend now includes Hindi lexical G2P regressions, conservative Romanized-Hindi transliteration, starter English and Marathi/Bengali/Tamil packs, locale-sensitive normalization guards and explicit unsupported-token reporting. These are partial text/IPA components only. They do not create audio and must not be represented as complete multilingual pronunciation or TTS support. IPA remains separate from the provider contract. Native-speaker review and held-out language-specific corpora remain required.

## Training infrastructure boundary

The candidate-neutral host preflight is read-only. It reports host facts but never installs dependencies, downloads models, accesses private voice data, or launches training. Optional training tools remain separate from the base dependency-free package. Model-specific PyTorch/CUDA pins, training loops and checkpoints remain blocked until a separately approved candidate and permission-cleared corpus exist.


## Hindi-female dataset and training path (DEC-019)

The offline training preparation path is separate from the runtime VoiceKit boundary:

1. Authenticated acquisition of the pinned AI4Bharat Rasa Hindi dataset revision (CC-BY-4.0), after the owner accepts the Hugging Face access conditions.
2. Filter Hindi + female + neutral rows only; resample to mono 22.05 kHz PCM-16; keep exact text and source metadata.
3. Use an official training split with deterministic validation carved from train; preserve the official test split separately.
4. Check transcript characters against the Hindi Devanagari inventory; never silently drop unsupported graphemes.
5. Train VITS locally from random initialization with Coqui TTS 0.22.0. No checkpoint or hosted inference is silently loaded.
6. Evaluate the test split and human-reviewed pronunciation before enabling any inference backend.

Rasa uses a different studio female speaker from ASSET-007. It produces a Hindi-female baseline, not an owner voice clone. Target-speaker adaptation is separate and requires a larger, accurately transcribed ASSET-007 corpus. Audio, manifests, tokens and weights remain private and outside Git.
## Active language scope correction — Hindi only (2026-12-26)

The current active language frontend is Hindi (India, hi-IN) with Devanagari input only. Previous v2 Romanized-Hindi, Hinglish, English, Marathi, Bengali and Tamil starter paths are historical/deferred, not active support. Their partial pronunciation coverage could produce unreliable readings, so they are not exposed in the current registry. Latin-script words embedded in Devanagari Hindi text are reported as unsupported instead of guessed. Devanagari is also used by languages such as Marathi, so script detection alone cannot prove that every Devanagari input is Hindi. The IPA output remains diagnostic metadata and is not fed into VoiceKit. No active TTS backend exists.
## Model-neutral inference orchestration contract (2026-12-26)

A dependency-free orchestration layer has been added at `prototype/python/chitra_tts/inference.py`. It sits above the existing fail-closed `VoiceKit` contract and accepts only an explicitly injected provider.

- **Text input:** `InferenceRequest` carries text, supported locale tag, rate, pitch, output format, delivery mode and a request ID. Both complete and streaming paths validate the same text/control constraints.
- **Complete audio:** `generate()` returns one PCM-16 WAV only after reopening it with the standard-library WAV reader and checking compression, frame count, sample rate and channel metadata. It reports synthesis duration, audio duration and real-time factor.
- **Streaming audio:** `stream()` is an optional, pull-based interface over ordered raw PCM-16LE chunks. It checks sequence numbers, chunk size, frame alignment and stable format. The first chunk's elapsed time is the first-audio latency measurement. Pull-based iteration provides backpressure; a consumer must stop playback if an exception is raised.
- **Low-latency policy:** streaming is explicit opt-in. It never silently falls back to full-WAV synthesis. Audio already played cannot be recalled if a later chunk fails.
- **Local execution gate:** provider runtime attestation must state a pinned model ID/revision, runtime, device, loaded state, verified artifact manifest SHA-256 and no network requirement. The adapter must actually hash/check every required file before reporting `artifacts_verified=true`; the contract validates the attestation fields but does not hash model files itself.
- **Lifecycle:** optional provider `load()` / `unload()` hooks manage only the injected local model. No download, provider selection, cloud endpoint, system-TTS path or alternate speaker is added.

**State boundary:** the orchestration contracts and deterministic test doubles are IMPLEMENTED in source; verification is pending CI. There is still no approved provider, model checkpoint or real speech output in CHITRA. The interface does not unblock M2 model selection or M3 offline inference.


## Inference engine CI verification update (2026-12-26)

The model-neutral inference contract and its deterministic tests passed GitHub Actions run #59 on Python 3.10 and 3.12. Both compile and dependency-free test steps succeeded. This moves the orchestration source contract to TESTED. It does not test or verify a real synthesis backend, model-file hashing, real-time performance, ASSET-007 voice identity, device execution or Android playback; those gates remain blocked.

## Local VITS backend adapter — DEC-020

The optional Coqui TTS 0.22.0 adapter is an explicitly injected local provider. Before loading it validates the ASSET-007 identity, Hindi Devanagari character-input configuration, owner permission declaration and local artifact manifest. Model files are checksum-verified and no hosted API, model hub, downloader or alternate-speaker fallback is used.

The adapter source and fake-synthesizer contract tests do not constitute a trained model or real synthesis verification. It rejects pitch shifting, non-neutral emotion and breathing audio until those features are implemented and tested acoustically. Real inference remains blocked pending a permitted ASSET-007 checkpoint and compatible local runtime.

## Local Hindi VITS execution layer — 2026-12-26

The inference path now has an explicit local Coqui VITS adapter behind InferenceEngine. It validates local model metadata, a separate permission declaration and the SHA-256 manifest before loading. The model pack must be Hindi hi-IN, Devanagari character-input, single-speaker ASSET-007 and pinned to Coqui TTS 0.22.0. The current Hindi IPA/G2P output is diagnostic metadata; the initial character-input VITS recipe does not consume it as model input. Real inference remains unavailable until a permitted ASSET-007 checkpoint is installed locally.


## EthioDeploy public status surface — DEC-021

A repository-root `main.py` may run the standard-library status service in `deployment/ethiodeploy/status_service.py`. Its public surface is limited to GET/HEAD health and non-sensitive project status. It has no synthesis, streaming, text, transcript, audio, upload, database or model-loading route. Write methods are rejected and application access logging is disabled. The status response must always say `synthesis_available=false`. This is a control/status surface only; it is not an inference runtime and does not receive user speech content. The acoustic model, voice pack and all speech generation remain local/offline on an owner-controlled machine. See DEC-021.
