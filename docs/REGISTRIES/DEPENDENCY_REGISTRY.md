# Dependency and Toolchain Registry

## Active dependencies and tools

| Component | Constraint / purpose | Approval state |
|---|---|---|
| Python | >=3.10 for dependency-free contracts, utilities and tests | Active; CI matrix runs Python 3.10 and 3.12 |
| Python standard library | dataclasses, typing, hashlib, json, pathlib, wave, array, tempfile, unittest | Active; no model runtime required |
| FFmpeg | Optional local reference-audio conversion to mono 24 kHz PCM WAV | Utility only; user-managed local install |
| FFprobe | Optional local reference-source metadata/duration checks | Utility only; user-managed local install |
| GitHub Actions | Editable package installation, Python compile + dependency-free unit-test matrix | Active; current source run #163 passed Python 3.10 and 3.12, 216 tests each |
| GitHub Actions | Editable package installation, Python compile + dependency-free unit-test matrix | Active; current main run #163 passed Python 3.10 and 3.12, 216 tests each |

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
## Hindi-only language frontend — 2026-12-26

| Component | Runtime dependency | Scope | State |
|---|---|---|---|
| Hindi frontend | Python standard library only | Devanagari normalization, Hindi number/date/time/currency wording, punctuation and diagnostic IPA | IMPLEMENTED in source; fresh CI pending |
| Hindi G2P | Python standard library only | Curated word lexicon, conservative grapheme fallback and explicit warnings | PARTIAL; native-speaker review and held-out evaluation pending |

No cloud language API, hosted pronunciation endpoint, online dictionary or runtime download is permitted or required.
## Hindi-only frontend and model boundary

- The Hindi-only text/G2P frontend uses Python standard-library modules only; no new runtime package was added.
- Indic NLP Library documentation was consulted as a functional reference for normalization/tokenization/syllabification; its code/resources are not imported.
- No PyTorch/TorchAudio/CUDA build has been pinned for the owner's machine. Coqui TTS 0.22.0 and compatible local PyTorch/TorchAudio are optional training-only dependencies for DEC-019; installation waits for actual host/driver inspection and gated corpus access.
- The backend contract receives normalized Hindi text and Hindi phoneme words in PreparedHindiRequest. IPA/G2P remains partial and must be reviewed before the token inventory is frozen.


## Additional language frontend dependencies
- Romanized-Hindi transliteration, locale routing and starter G2P packs use Python standard-library code only.
- No online transliteration, pronunciation, ASR or TTS endpoint is called.
- The language packs are partial frontend code; they do not imply model-level language support.

## Candidate-neutral training utility profile
- `prototype/python/requirements-training-tools.txt` is an optional, separate environment for local audio/data tools (NumPy, SciPy, SoundFile, librosa, PyYAML, TensorBoard, tqdm and psutil).
The active language registry exposes only hi-IN. Romanized Hindi, Hinglish, English, Marathi, Bengali and Tamil are deferred because their previous starter implementations did not meet the pronunciation-quality bar for the current Hindi-only milestone. No external transliteration/G2P API, package, runtime model or model download is used.

## Candidate-neutral training utility profile
- `prototype/python/requirements-training-tools.txt` is a minimal optional profile for NumPy, SoundFile, PyYAML, tqdm and psutil.
- `prototype/python/requirements-training-audio.txt` holds optional SciPy/librosa signal-analysis tools.
- `prototype/python/requirements-training-monitoring.txt` holds optional TensorBoard metrics.
- The base package dependencies remain empty.
- PyTorch, TorchAudio, Transformers and CUDA builds are intentionally not pinned or installed until the approved training recipe is matched to the real host and a separate deployable inference backend is approved.


## Optional Hindi-female training dependencies (DEC-019)

| Package | Purpose | Use / constraint |
|---|---|---|
| datasets 3.x + huggingface_hub | Authenticated retrieval of gated Rasa source files | Import-time only; owner accepts terms and supplies local HF_TOKEN |
| NumPy, SciPy, SoundFile | Audio conversion, resampling, WAV writing | Local dataset preparation |
| Coqui TTS 0.22.0 | VITS trainer/model implementation | Optional training-only dependency; Python 3.10/3.11 |
| PyTorch + torchaudio | Tensor training/audio backend | Install a build matching the local CUDA/CPU machine |
| VITS model weights/checkpoints | Trained model artifacts | Generated locally; never commit to Git |

These packages do not add a hosted inference path or change VoiceKit. The actual dataset import and training execution remain pending.
## Inference orchestration dependencies added 2026-12-26

The provider-neutral inference layer uses only the existing Python standard library: `io`, `math`, `re`, `time`, `uuid`, `wave`, `dataclasses`, `enum` and `typing`. No new package, model runtime, download client, hosted API or network dependency was added. A future approved model adapter must be proposed and reviewed separately; do not pin PyTorch/CUDA or add model packages before M2 approval.

## Optional local VITS inference dependency — DEC-020

| Package | Role | Boundary |
|---|---|---|
| Coqui TTS | `TTS==0.22.0` local VITS loader/inference API | Isolated optional runtime profile; not installed by base tests |
| PyTorch / TorchAudio | CPU/CUDA tensor and audio runtime | Owner-managed local installation matched to the host; no automatic installation |
| ASSET-007 checkpoint | Target-speaker VITS weights | Must be trained/adapted locally with verified permission; never committed to Git |

No dependency adds a hosted API, model-hub download, telemetry or online fallback.

## Optional local VITS runtime dependency — 2026-12-26

| Component | Version / role | State |
|---|---|---|
| requirements-training-tools.txt | Minimal NumPy, SoundFile, PyYAML, tqdm and psutil profile | OPTIONAL PREPARATION PROFILE; isolated venv |
| requirements-training-audio.txt | SciPy and librosa for additional signal/audio analysis | OPTIONAL; separate install so compiled wheels do not block base setup |
| requirements-training-monitoring.txt | TensorBoard for local experiment metrics | OPTIONAL; separate install |
| PyTorch | Tensor/autograd and model training | NOT PINNED; select a compatible build only after model approval and hardware inspection |
| TorchAudio | Optional audio operations if required by the selected backend | NOT PINNED; choose the matching supported release/build with PyTorch |
| CUDA runtime / NVIDIA driver | GPU compute path | NOT VERIFIED on owner host; choose through the official PyTorch platform selector after GPU/driver inventory |
| training_preflight.py | Read-only host/GPU/CUDA inventory | IMPLEMENTED; 62 tests pass on Python 3.10/3.12; owner host still unverified |
| Coqui TTS | TTS==0.22.0; local VITS checkpoint loader and waveform output | Optional isolated runtime profile; base tests do not install/import it |
| PyTorch / TorchAudio | Matching CPU or CUDA runtime | Owner-managed local installation; exact compatible versions must be recorded on the target host |

The adapter imports Coqui lazily after local bundle checks. It does not call a model hub, downloader, hosted TTS API or network fallback. Model weights are never stored in Git.


## Current main CI and runtime boundary — 2026-12-26

Latest source CI run #163 passed editable package installation, compile and 216 dependency-free tests on Python 3.10 and 216 on Python 3.12. The job does not install Coqui TTS, PyTorch or TorchAudio model-runtime dependencies.
Current main CI run #163 passed editable package installation, compile and 216 dependency-free tests on Python 3.10 and 216 on Python 3.12. The job does not install Coqui TTS, PyTorch or TorchAudio model-runtime dependencies.
Current main CI run #163 passed 216 dependency-free tests on Python 3.10 and 216 on Python 3.12. The two matrix jobs completed successfully. The job does not install Coqui TTS, PyTorch or TorchAudio model-runtime dependencies.

The Coqui VITS adapter and Hindi CLI are source implementations for a local ASSET-007 checkpoint; no target checkpoint is supplied or loaded. Rasa baseline import/training is still gated. EthioDeploy is status-only and is not a hosted TTS runtime.

 
## Current runtime and CI boundary — 2026-12-26
 
Source run #163 passed editable package installation, compile and 216 dependency-free tests on Python 3.10 and 216 on Python 3.12. The job does not install Coqui TTS/PyTorch/TorchAudio model-runtime dependencies.
Main run #163 passed editable package installation, compile and 216 dependency-free tests on Python 3.10 and 216 on Python 3.12. The job does not install Coqui TTS/PyTorch/TorchAudio model-runtime dependencies.
Main run #163 passed 216 dependency-free tests on Python 3.10 and 216 on Python 3.12. The job does not install Coqui TTS/PyTorch/TorchAudio model-runtime dependencies.
 
The Coqui VITS adapter is source software for a future ASSET-007 checkpoint; no target checkpoint is supplied or loaded. Rasa baseline import/training remains gated. EthioDeploy is health/status only and is not a hosted TTS service.

## CHI-080 Hindi currency formatter correction — 2026-12-26

The negative-INR precision fix uses the existing Python standard library only. No package, runtime, model downloader, network client or hosted inference dependency was added. Base-package and offline boundaries are unchanged.

## Hindi number/currency normalization — PR #63

The Hindi frontend adds no runtime dependency for INR rupees/paise, precision-preserving decimal digits, standalone leading-zero identifiers and zero-padded date/time normalization. The behavior is covered by the dependency-free regression suite; native-speaker linguistic review remains a quality gate.


## CHI-080 INR normalizer correction — PR #72

The negative high-precision INR correction uses the existing Python standard library only. It passes the unsigned decimal portion to the generic formatter and applies the negative marker once at the currency boundary. PR CI #161 and post-merge main CI #163 passed the 216-test Python 3.10/3.12 matrix. No package, model runtime, downloader or hosted service was added.
## CHI-081 Hindi INR sign correction — 2026-12-26

The fix reuses the existing Python standard library normalization path. No new package, runtime, downloader, network client, hosted inference dependency or model component was added.
## CHI-081 dependency review — 2026-12-26

The INR correction uses existing Python code only. No package, runtime, model downloader, network client or hosted inference dependency was added. Base-package and offline boundaries remain unchanged.


## CHI-081 INR precision correction — PR #72

The negative high-precision INR correction uses the existing Python standard library only. PR CI #161 and post-merge source CI #163 passed the 216-test Python 3.10/3.12 matrix. PR #75 completed the audit trail. No package, model runtime, downloader or hosted service was added.

## CHI-083/084 — resumable training, Rasa baseline evaluator and log privacy — 2026-12-26

- No new Python package was added for resume; it uses the existing Coqui Trainer `TrainerArgs.continue_path`.
- The pinned TTS 0.22.0 metadata allows `trainer>=0.0.32`; the minimum tagged Trainer source exposes `continue_path`. This is an API/source compatibility check only, not proof that the owner has a working local runtime or that optimizer restore has been executed.
- The baseline CLI uses the existing TTS 0.22.0 Synthesizer API, but tests inject a fake Synthesizer; no real Coqui inference is verified.
- The CLI captures Synthesizer stdout/stderr so private evaluation text and third-party diagnostics are not written to terminal logs.
- The original `TTS==0.22.0` package remains a legacy pin. `coqui-tts` is a separate distribution; migration requires a separate environment and explicit tokenizer/VITS/Trainer/Synthesizer/runtime checks. No package swap was made.


## DEC-022 / CHI-095 — optional neural component test profile

| Component | Constraint / purpose | Approval state |
|---|---|---|
| PyTorch | `torch==2.16.0`, CPU wheel, used by the isolated neural component CI on Python 3.11 and 3.12 | TESTED in CHI-095 neural CI run #2 on Python 3.11/3.12; optional only, not added to base package dependencies or approved as the final production/Android runtime |
| TorchAudio | Not used by CHI-095 | Not added |
| Coqui TTS / upstream VITS code | CHI-095 implements its own text encoder; no upstream TTS implementation is used | Not added to the custom architecture |

PyTorch 2.16 was released on 2026-12-17 (official release: https://pytorch.org/blog/pytorch-2-16-release-blog/). PyTorch announced removal of Python 3.10 wheels beginning with 2.15; therefore the separate neural CI uses Python 3.11/3.12 while the existing dependency-free contract suite retains its existing Python matrix (notice: https://dev-discuss.pytorch.org/t/notice-python-3-10-support-is-being-removed-from-pytorch-2-15-2-14-is-the-last-release-to-ship-3-10-wheels/3440).

The neural dependency file is opt-in and CI-only for now. Do not install it into the base contract environment or infer local GPU/training readiness from CI.
