# Current architecture state — 2026-12-27 (`CHI-117`, base `main`: `cee48bf`)

- **Custom from-scratch path (`DEC-022` — [`prototype/python/chitra_tts/neural/`](../prototype/python/chitra_tts/neural/__init__.py)):**
  - Implemented components (all synthetic-tensor tested, random initialization only, zero pretrained weights): `CHI-095` (`text_encoder.py`), `CHI-096` (`posterior_encoder.py`, `alignment.py`, `vocoder.py`), `CHI-097` (`duration_predictor.py`), `CHI-098` (`discriminator.py`, `adversarial_losses.py`), `CHI-099` (`stochastic_duration.py`), and `CHI-106`/`CHI-109`/`CHI-111` (`acoustic_frontend.py`, `feature_normalization.py`, `acoustic_pipeline.py`).
  - Language/tokenization bridge: `CHI-107`/`CHI-108`/`CHI-110` (`token_ids.py`, `text_tokenizer.py`) — caller-configurable IDs; canonical Hindi token IDs remain unfrozen.
  - **Still pending:** `latent_flow.py` and `training_objectives.py` (reserved to C2), plus complete training loop, checkpoint/optimizer state saving, and end-to-end local inference graph.
- **Separate legacy baseline path (`DEC-019` / `DEC-020`):** Coqui `TTS==0.22.0` training scripts and local `ASSET-007` adapter are separate software infrastructure.
- **Verification update:** PR #130 (`CHI-115`) repaired the three corrupted `CHI-105` files and passed `notebook-contract` and `python-tests` on Python 3.10 and 3.12 (merged into `main`).
- **Model state:** no trained model, checkpoint, loaded runtime, or genuine WAV exists. Android (`Kotlin + Jetpack Compose`, `Liquid Glass`) remains planned only.

---

# Authoritative status — 2026-12-26

- Main CI run #153 passed editable package install, compile and 191 tests on Python 3.10 and 191 on Python 3.12. These are source/contract tests; no neural model weights are loaded in CI.
- Hindi-only Devanagari frontend, spoken-Hindi training normalizer, Rasa integrity importer, duplicate source/sample/audio guards, single-pass PreparedHindiRequest inference orchestration, local I/O, VITS baseline training script and local Coqui VITS adapter/model-pack/CLI source exist.
- The Coqui adapter is software only. There is no trained ASSET-007 checkpoint/model pack loaded and no genuine CHITRA Hindi WAV has been produced. The adapter rejects unsupported pitch, emotion, breathing and streaming.
- DEC-019's gated Rasa Hindi-female-neutral baseline has not been imported or trained; it is not ASSET-007.
- ASSET-007 R5 pilot: one session, 34.29 seconds of VAD speech; four phrase reviews are recorded, 101 word times are estimates/not-for-training, and permission is user-attested only.
- Owner PC: Windows 11, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM, 169.99 GiB free storage, no NVIDIA GPU/nvidia-smi and no PyTorch/CUDA in tools venv. Coqui 0.22 requires separate Python 3.10/3.11; native Windows install not verified.
- EthioDeploy is status/health only. It has no text/audio/model/synthesis route and always reports synthesis unavailable; owner authorization and live project creation remain pending.
- Android app/APK/POCO M6 5G inference remain not implemented.
- MARK 38 VAANI S2S and MARK 39 CHITRA TTS remain strictly separate.

---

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

## Hindi currency normalization edge case — 2026-12-26

For INR values with more than two fractional digits, the generic decimal formatter receives the unsigned numeric portion; the currency layer applies the negative marker once. All fractional digits remain spoken without rounding. Regression coverage includes negative extended-precision amounts. This logic is deterministic text preprocessing and does not imply an acoustic-model change.

## Hindi currency normalization edge case — 2026-12-26

For INR values with more than two fractional digits, the generic decimal formatter receives the unsigned numeric portion; the currency layer applies the negative marker exactly once. All fractional digits remain spoken without rounding. Regression coverage includes `₹-1.234` and `₹-0.005`. This is deterministic text preprocessing, not an acoustic-model change.
## CHI-081 — Negative INR precision sign handling (2026-12-26)

For negative INR values with more than two fractional digits, the generic decimal formatter receives the unsigned numeric portion and the INR layer applies the negative marker once. All fractional digits are preserved without rounding. Regression cases cover `₹-1.234` and `₹-0.005`.

Source/test fix merged via PR #72 at `66f3126f98bfef346f8310c0d40fbbf12894285f`. GitHub Actions run #161 passed editable package install, compile and 216/216 dependency-free tests on Python 3.10 and 216/216 on Python 3.12. This is text preprocessing only; no acoustic model changed.
