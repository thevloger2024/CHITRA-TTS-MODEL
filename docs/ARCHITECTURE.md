# CHITRA TTS Architecture

**Project:** MARK 39 — CHITRA TTS MODEL  
**Product contract:** Devanagari Hindi (hi-IN) only; local/offline inference only.

## Current implementation boundary

CHITRA has a tested Hindi text frontend, diagnostic IPA/G2P, fail-closed VoiceKit, model-neutral inference orchestration, prosody metadata, WAV diagnostics, private dataset preparation, a Rasa corpus integrity gate, a VITS training entrypoint, and an optional local Coqui TTS 0.22.0 VITS adapter/CLI for a separate ASSET-007 model pack.

**No trained checkpoint, target-speaker model pack, or genuine CHITRA-generated WAV exists.** The local adapter is code; its contract tests use fake synthesizers and test-only checkpoint bytes. The Rasa VITS trainer is for a separate female-neutral baseline speaker and has not run.

## Intended local inference path

~~~text
Hindi Devanagari text
        |
        v
Hindi-only validation and normalization
        |
        v
Diagnostic Hindi G2P / IPA metadata
        |
        v
Prosody plan (rate, loudness, pause, intonation metadata)
        |
        v
VoiceKit + InferenceEngine
        |
        +---- require ASSET-007 permission declaration
        |
        +---- verify local model metadata + artifact SHA-256 manifest
        |
        v
Optional local Coqui VITS adapter (TTS 0.22.0)
        |
        v
PCM-16 mono WAV validation
        |
        v
Exclusive-create local WAV output
~~~

This path is operational only after the owner supplies a permitted ASSET-007 model pack and installs a compatible local runtime. No hosted API, model downloader, system-voice fallback or alternate speaker is used.

## Separate training paths

### Rasa female-neutral baseline

- DEC-019 selects VITS from random initialization using the gated AI4Bharat Rasa Hindi female-neutral subset.
- The importer and integrity validator exist; owner acceptance/authentication and complete local import are pending.
- The training script validates source revision, licence/filter metadata, complete import state, train/validation/test splits, held-out test isolation, Hindi-only transcripts, safe paths, WAV format and SHA-256 before loading the training stack.
- No Rasa training has run and no Rasa checkpoint exists.
- The Rasa studio voice is not ASSET-007.

### ASSET-007 target-speaker model

- The adapter accepts only a separate Hindi hi-IN Devanagari-character-input VITS pack whose metadata declares ASSET-007.
- A target-speaker training/adaptation workflow, sufficient multi-session recordings, exact word-level alignment, and training-specific rights review remain blocked.
- Never package or relabel the Rasa baseline as ASSET-007.

## Layers

### Hindi text frontend

- Strict Devanagari Hindi input; English, Hinglish, Romanized Hindi and other languages are rejected/deferred.
- Unicode normalization and supported numeric/date/time/currency/punctuation expansion.
- Curated Hindi lexicon plus conservative grapheme-to-IPA fallback.
- IPA is diagnostic metadata only; the selected VITS character-input recipe uses Devanagari graphemes, not phoneme conditioning.
- Native-speaker phonetics and held-out pronunciation review remain open.

### Prosody planner and current adapter behavior

The planner carries rate, pitch, loudness, emotion/style, punctuation pauses, intonation and optional breath-placement metadata. The Coqui adapter currently:
- applies rate through VITS duration scaling;
- adds planned pause intervals as digital silence;
- applies loudness gain;
- rejects pitch changes, non-neutral emotion and breathing markers;
- does not implement streaming.

Metadata tests do not prove audible naturalness or breath/emotion quality. Unsupported controls must remain explicit errors, not silent no-ops.

### Provider and artifact gates

The optional Coqui adapter:
- accepts only the ASSET-007 identity and Devanagari hi-IN character-input VITS configuration;
- checks the owner-supplied permission declaration before model loading;
- verifies model metadata and each listed file's size and SHA-256;
- requires the manifest model ID/revision to match model metadata;
- lazily imports Coqui only after pack preflight;
- accepts explicit CPU or CUDA; CUDA requests fail if CUDA is unavailable, with no CPU fallback.

The permission flags and evidence-hash format are mechanically checked. They do **not** independently verify the underlying permission evidence, legal rights or voice identity. Keep the evidence private and require human/owner review.

### Runtime, output and cancellation

- Complete output is mono PCM-16 WAV at the sample rate declared by the local VITS config.
- Existing output paths are not overwritten by the synthesis CLI.
- The current Coqui call is synchronous; the adapter does not claim in-flight cancellation or streaming support.
- WAV/metrics contract tests use fake providers. Actual inference latency and real-time factor have not been measured.

### Offline and failure policy

No runtime model download or network inference path exists. The adapter declares that inference does not require a network connection, but OS-level network denial/airplane-mode cold-start testing has not been performed with a real checkpoint.

Missing model, corrupt hashes, unsupported language/control, invalid permission declaration, missing Coqui runtime or speaker mismatch must return unavailable/error. Never switch to Android system TTS, a Rasa speaker or another voice to make synthesis appear successful.

## Security and provenance

Keep recordings, exact transcripts, permission evidence, tokens, embeddings, model weights/checkpoints and generated private speech outside Git. Pin model revision, configuration and runtime; preserve the local manifest and private training metadata. Model/data/code licences and speaker permission are separate gates. Do not release model weights without privacy, provenance, quality and owner review.

## Native Android direction

- Native Kotlin + Jetpack Compose.
- Liquid Glass only; no sci-fi/HUD/cyberpunk alternate theme.
- No Android source, APK, emulator or physical-device runtime exists yet.
- Start only after desktop training and real inference are accepted.
- No fake Generate path, hosted API, internet permission for speech inference, model auto-download or system-TTS fallback.
- The first physical target is POCO M6 5G; capture actual device OS/chipset/RAM/storage, then measure load time, first-audio latency, RTF, memory, thermal/battery behavior and airplane-mode cold start.

## Separate training paths

### Rasa female-neutral baseline

- DEC-019 selects VITS from random initialization using the gated AI4Bharat Rasa Hindi female-neutral subset.
- The importer and integrity validator exist; owner acceptance/authentication and complete local import are pending.
- The training script validates source revision, licence/filter metadata, complete import state, train/validation/test splits, held-out test isolation, Hindi-only transcripts, safe paths, WAV format and SHA-256 before loading the training stack.
- No Rasa training has run and no Rasa checkpoint exists.
- The Rasa studio voice is not ASSET-007.

### ASSET-007 target-speaker model

- The adapter accepts only a separate Hindi hi-IN Devanagari-character-input VITS pack whose metadata declares ASSET-007.
- A target-speaker training/adaptation workflow, sufficient multi-session recordings, exact word-level alignment, and training-specific rights review remain blocked.
- Never package or relabel the Rasa baseline as ASSET-007.

## Layers

### Hindi text frontend

- Strict Devanagari Hindi input; English, Hinglish, Romanized Hindi and other languages are rejected/deferred.
- Unicode normalization and supported numeric/date/time/currency/punctuation expansion.
- Curated Hindi lexicon plus conservative grapheme-to-IPA fallback.
- IPA is diagnostic metadata only; the selected VITS character-input recipe uses Devanagari graphemes, not phoneme conditioning.
- Native-speaker phonetics and held-out pronunciation review remain open.

### Prosody planner and current adapter behavior

The planner carries rate, pitch, loudness, emotion/style, punctuation pauses, intonation and optional breath-placement metadata. The Coqui adapter currently:
- applies rate through VITS duration scaling;
- adds planned pause intervals as digital silence;
- applies loudness gain;
- rejects pitch changes, non-neutral emotion and breathing markers;
- does not implement streaming.

Metadata tests do not prove audible naturalness or breath/emotion quality. Unsupported controls must remain explicit errors, not silent no-ops.

### Provider and artifact gates

The optional Coqui adapter:
- accepts only the ASSET-007 identity and Devanagari hi-IN character-input VITS configuration;
- checks the owner-supplied permission declaration before model loading;
- verifies model metadata and each listed file's size and SHA-256;
- requires the manifest model ID/revision to match model metadata;
- lazily imports Coqui only after pack preflight;
- accepts explicit CPU or CUDA; CUDA requests fail if CUDA is unavailable, with no CPU fallback.

The permission flags and evidence-hash format are mechanically checked. They do **not** independently verify the underlying permission evidence, legal rights or voice identity. Keep the evidence private and require human/owner review.

### Runtime, output and cancellation

- Complete output is mono PCM-16 WAV at the sample rate declared by the local VITS config.
- Existing output paths are not overwritten by the synthesis CLI.
- The current Coqui call is synchronous; the adapter does not claim in-flight cancellation or streaming support.
- WAV/metrics contract tests use fake providers. Actual inference latency and real-time factor have not been measured.

### Offline and failure policy

No runtime model download or network inference path exists. The adapter declares that inference does not require a network connection, but OS-level network denial/airplane-mode cold-start testing has not been performed with a real checkpoint.

Missing model, corrupt hashes, unsupported language/control, invalid permission declaration, missing Coqui runtime or speaker mismatch must return unavailable/error. Never switch to Android system TTS, a Rasa speaker or another voice to make synthesis appear successful.

## Security and provenance

Keep recordings, exact transcripts, permission evidence, tokens, embeddings, model weights/checkpoints and generated private speech outside Git. Pin model revision, configuration and runtime; preserve the local manifest and private training metadata. Model/data/code licences and speaker permission are separate gates. Do not release model weights without privacy, provenance, quality and owner review.

## Native Android direction

The inference path now has an explicit local Coqui VITS adapter behind InferenceEngine. It validates local model metadata, a separate permission declaration and the SHA-256 manifest before loading. The model pack must be Hindi hi-IN, Devanagari character-input, single-speaker ASSET-007 and pinned to Coqui TTS 0.22.0. The current Hindi IPA/G2P output is diagnostic metadata; the initial character-input VITS recipe does not consume it as model input. Real inference remains unavailable until a permitted ASSET-007 checkpoint is installed locally.


## EthioDeploy public status surface — DEC-021

A repository-root `main.py` may run the standard-library status service in `deployment/ethiodeploy/status_service.py`. Its public surface is limited to GET/HEAD health and non-sensitive project status. It has no synthesis, streaming, text, transcript, audio, upload, database or model-loading route. Write methods are rejected and application access logging is disabled. The status response must always say `synthesis_available=false`. This is a control/status surface only; it is not an inference runtime and does not receive user speech content. The acoustic model, voice pack and all speech generation remain local/offline on an owner-controlled machine. See DEC-021.
- Native Kotlin + Jetpack Compose.
- Liquid Glass only; no sci-fi/HUD/cyberpunk alternate theme.
- No Android source, APK, emulator or physical-device runtime exists yet.
- Start only after desktop training and real inference are accepted.
- No fake Generate path, hosted API, internet permission for speech inference, model auto-download or system-TTS fallback.
- The first physical target is POCO M6 5G; capture actual device OS/chipset/RAM/storage, then measure load time, first-audio latency, RTF, memory, thermal/battery behavior and airplane-mode cold start.
