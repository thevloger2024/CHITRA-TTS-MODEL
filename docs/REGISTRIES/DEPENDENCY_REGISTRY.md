# Dependency and Toolchain Registry

## Active dependencies and tools

| Component | Constraint / purpose | Approval state |
|---|---|---|
| Python | >=3.10 for dependency-free contracts, utilities and tests | Active; CI matrix runs Python 3.10 and 3.12 |
| Python standard library | dataclasses, typing, hashlib, json, pathlib, wave, array, tempfile, unittest | Active; no model runtime required |
| FFmpeg | Optional local reference-audio conversion to mono 24 kHz PCM WAV | Utility only; user-managed local install |
| FFprobe | Optional local reference-source metadata/duration checks | Utility only; user-managed local install |
| GitHub Actions | Python compile + dependency-free unit-test matrix | Active; current removal batch requires CI verification |

## Retired candidate-specific dependencies

The previous IndicF5 integration used a model-specific stack including Transformers, NumPy, PyTorch, torchaudio, SoundFile and Hugging Face Hub CLI. That setup/download workflow and its code were removed from active CHITRA source by DEC-011. These packages are not active CHITRA dependencies and must not be added back as incidental requirements.

No network model fetcher, Gemini API, hosted TTS, Firebase, analytics or cloud-inference dependency is permitted in the app runtime.

## Android dependencies — planned, not selected

| Component | Intended purpose | Approval state |
|---|---|---|
| Kotlin + Android Gradle Plugin | Native Android source/build | PLANNED; pin compatible stable versions during implementation |
| Jetpack Compose | Native UI with mandatory Liquid Glass presentation | PLANNED |
| ONNX Runtime Mobile | Candidate local inference runtime only if a future complete model exports correctly | NOT SELECTED |
| LiteRT | Alternative local inference runtime candidate | NOT SELECTED |
| ExecuTorch | Alternative local inference runtime candidate | NOT SELECTED |
| Android AudioTrack / Media3 | Local playback and lifecycle-safe audio | PLANNED; choose the smallest suitable component |
| Android Storage Access Framework | Explicit local reference import/export | PLANNED |

Do not add all candidate Android runtimes by default. Select one only after a future model is approved and complete graph compatibility is demonstrated.

## Private dataset preparation utility
- FFmpeg remains optional and user-managed; the private dataset helper uses it only for local conversion of VAD clips to mono 24 kHz PCM-16.
- The helper uses Python standard-library modules (hashlib, json, pathlib, subprocess, tempfile, wave and shutil). It adds no hosted service, ASR or model runtime dependency.
## Language frontend dependencies added 2026-12-26

| Component | Snapshot / constraint | Purpose | Approval state |
|---|---|---|---|
| Python standard library: unicodedata, re, dataclasses, typing | No added package; Python 3.10+ | Unicode NFC, script routing, locale-aware text expansion, sentence segmentation and lightweight frontend contracts | IMPLEMENTED in prototype; CI verification pending |
| CHITRA language frontend | prototype/python/chitra_tts/language | Hindi Devanagari starter G2P, explicit English IPA lexicon, custom local lexicon registration | IMPLEMENTED as partial M5; native-language review and broader coverage pending |

No cloud language API, hosted pronunciation endpoint, online dictionary or runtime download is permitted or required.
## Hindi-only frontend and model boundary

- The Hindi-only text/G2P frontend uses Python standard-library modules only; no new runtime package was added.
- Indic NLP Library documentation was consulted as a functional reference for normalization/tokenization/syllabification; its code/resources are not imported.
- No PyTorch, torchaudio, vocoder, acoustic model or training dependency has been added in this milestone. Those dependencies require an approved in-house architecture, a sufficient permission-cleared dataset and a reproducible hardware plan.
- The backend contract receives normalized Hindi text and Hindi phoneme words in PreparedHindiRequest. IPA/G2P remains partial and must be reviewed before the token inventory is frozen.
