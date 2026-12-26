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

## Language frontend dependencies added 2026-12-26

| Component | Snapshot / constraint | Purpose | Approval state |
|---|---|---|---|
| Python standard library: unicodedata, re, dataclasses, typing | No added package; Python 3.10+ | Unicode NFC, script routing, locale-aware text expansion, sentence segmentation and lightweight frontend contracts | IMPLEMENTED in prototype; CI verification pending |
| CHITRA language frontend | prototype/python/chitra_tts/language | Hindi Devanagari starter G2P, explicit English IPA lexicon, custom local lexicon registration | IMPLEMENTED as partial M5; native-language review and broader coverage pending |

No cloud language API, hosted pronunciation endpoint, online dictionary or runtime download is permitted or required.

## Candidate-neutral training preparation — 2026-12-26

| Component | Constraint / purpose | Approval state |
|---|---|---|
| requirements-training-tools.txt | Minimal NumPy, SoundFile, PyYAML, tqdm and psutil profile | OPTIONAL PREPARATION PROFILE; isolated venv |
| requirements-training-audio.txt | SciPy and librosa for additional signal/audio analysis | OPTIONAL; separate install so compiled wheels do not block base setup |
| requirements-training-monitoring.txt | TensorBoard for local experiment metrics | OPTIONAL; separate install |
| PyTorch | Tensor/autograd and model training | NOT PINNED; select a compatible build only after model approval and hardware inspection |
| TorchAudio | Optional audio operations if required by the selected backend | NOT PINNED; choose the matching supported release/build with PyTorch |
| CUDA runtime / NVIDIA driver | GPU compute path | NOT VERIFIED on owner host; choose through the official PyTorch platform selector after GPU/driver inventory |
| training_preflight.py | Read-only host/GPU/CUDA inventory | IMPLEMENTED; 62 tests pass on Python 3.10/3.12; owner host still unverified |

Keep the main CHITRA prototype dependency-free. The optional profile contains no model downloader, Transformers stack, hosted inference client, cloud dataset SDK or runtime model fetcher. Freeze exact versions only when the approved model's dependency closure is known.
