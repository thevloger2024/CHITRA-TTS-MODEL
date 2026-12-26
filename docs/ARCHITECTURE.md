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
