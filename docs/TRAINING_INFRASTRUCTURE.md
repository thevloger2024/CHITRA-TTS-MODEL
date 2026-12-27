# CHITRA Training Infrastructure — MARK 39

Snapshot: 2026-12-26

## Verified owner-PC state

The owner's latest local preflight reported:

| Item | Result |
|---|---|
| OS | Windows 11 |
| Python in `.venv-training` | 3.12.10 |
| CPU | Intel, 12 logical cores |
| RAM | 31.59 GiB total; 15.79 GiB available |
| Free workspace storage | 169.99 GiB |
| NVIDIA GPU / `nvidia-smi` | Not detected |
| PyTorch in `.venv-training` | Not installed |
| CUDA visible to PyTorch | No |
- Host preflight utility: IMPLEMENTED; read-only inventory of Python, CPU, RAM, workspace storage, NVIDIA GPU and PyTorch/CUDA visibility.
- Optional candidate-neutral audio/data utilities: DOCUMENTED in prototype/python/requirements-training-tools.txt; not installed into the base package.
- Hindi-female VITS-from-scratch recipe: IMPLEMENTED as `prototype/python/scripts/train_hindi_female_vits.py` using the pinned Coqui TTS 0.22.0 toolkit; no training run has started.
- VITS training runtime: NOT INSTALLED in the owner's `.venv-training`; the current Python 3.12.10 environment is for contracts and preparation tools, not this pinned trainer.
- NVIDIA/CUDA: BLOCKED on the latest owner-PC probe (`nvidia-smi` absent; PyTorch absent; CUDA unavailable).
- CPU-only training: the trainer exposes an explicit `--allow-cpu` option, but CPU training speed has not been benchmarked and data/rights/run gates remain open.
- No dataset, private recording, transcript, checkpoint or model weight is included.
- PyTorch/CUDA training runtime: BLOCKED pending the owner's actual host inventory and a compatible isolated training environment.
- Hindi-female-neutral VITS training recipe, gated Rasa importer and dataset-integrity validator: IMPLEMENTED as scripts; the corpus has not been imported and the trainer has not been run.
- Actual GPU availability on the owner's computer: NOT VERIFIED by this repository change.
- No training dataset, private recording, checkpoint or model weight is included in public Git. Private R5 ASSET-007 audio remains in owner-controlled storage.

This is infrastructure preparation plus a selected training recipe. A green host preflight does not mean the gated corpus is imported or CHITRA is ready to train.

Python contract readiness is PASS. PyTorch runtime and CUDA training are BLOCKED in the current environment. The owner's local run compiled the source and passed 133 tests before the latest Rasa-dataset integrity work was added to main; re-run the tests after pulling the latest head.

## Current implementation state

- Host preflight: IMPLEMENTED; read-only inventory only.
- Candidate-neutral tools: optional `requirements-training-tools.txt` profile.
- Hindi-female VITS training entrypoint: IMPLEMENTED using random initialization and the pinned `TTS==0.22.0` trainer dependency.
- Gated Rasa importer: IMPLEMENTED; imports the pinned Hindi-female neutral baseline only after local Hugging Face access is granted.
- Rasa dataset validator: IMPLEMENTED; validates pinned provenance/scope, safe paths, audio format, SHA-256, transcripts, metadata, and split consistency before the trainer imports heavy model packages.
- Training runtime in the owner's current venv: NOT INSTALLED.
- Training execution: NOT RUN; no checkpoint exists.
- Local inference adapter: IMPLEMENTED in software for an explicitly approved ASSET-007 model pack; no permitted checkpoint is currently available or loaded, and no genuine CHITRA WAV has been generated.

A working host-preflight utility and passing code tests do not mean the dataset is ready, a model is trained, or speech generation is available.

## Python environment separation

The active CHITRA contract tests support Python 3.10+. Keep the user's current Python 3.12 `.venv-training` for contract tests and preparation tools.

The existing CHITRA contracts and tests support Python 3.10+. The new training environment must be isolated from the default dependency-free prototype environment. Use Python 3.10 or 3.11 for the current VITS recipe because it pins `TTS==0.22.0` (the upstream package declares Python >=3.9 and <3.12). Keep the Python 3.12 `.venv-training` environment for contract tests and candidate-neutral preparation utilities. Do not upgrade or replace that environment to install VITS dependencies.
The selected legacy training pin `TTS==0.22.0` declares Python `>=3.9,<3.12` (see [PyPI package metadata](https://pypi.org/project/TTS/0.22.0/)). Therefore create a separate Python 3.10 or 3.11 environment named `.venv-vits`. The VITS entrypoint now rejects unsupported Python versions before loading training dependencies. Native Windows installation of the pinned legacy Coqui TTS 0.22.0 stack has not been verified by CHITRA CI; upstream documentation describes Ubuntu testing and package classifiers list POSIX/Linux. Treat install compatibility as an open gate. Perform an isolated install-only smoke test before importing data. WSL2 Ubuntu may be evaluated separately if native Windows installation fails.

PowerShell, from `prototype/python`:

~~~powershell
cd prototype/python
py -3.12 -m venv .venv-training
.\.venv-training\Scripts\Activate.ps1
python -m pip install --upgrade pip
.\.venv-training\Scripts\python.exe -m pip install -r requirements-training-tools.txt
~~~

The minimal requirements file contains NumPy, SoundFile, PyYAML, tqdm and psutil. It intentionally excludes SciPy/librosa and TensorBoard, so the basic data-preparation environment does not depend on those larger optional packages.

Install optional signal-processing tools only when needed:
~~~powershell
.\.venv-training\Scripts\python.exe -m pip install -r requirements-training-audio.txt
~~~

Install optional local metrics/dashboard tooling only when needed:
~~~powershell
.\.venv-training\Scripts\python.exe -m pip install -r requirements-training-monitoring.txt
py -0p
py -3.11 -m venv .venv-vits
.\.venv-vits\Scripts\python.exe -m pip install --upgrade pip
~~~

Do not delete or repurpose `.venv-training`. Install the model-specific dependencies only in `.venv-vits`.

### Diagnosing "No matching distribution found"

SciPy 1.11.2 publishes a Windows x86-64 CPython 3.12 wheel, so Python 3.12 alone does not explain an empty SciPy candidate list. Check whether the configured index/mirror exposes SciPy and whether PyPI can be reached:
~~~powershell
.\.venv-training\Scripts\python.exe -m pip index versions scipy --index-url https://pypi.org/simple
~~~

If this explicit PyPI query lists compatible versions, an approved optional audio install can use `--index-url https://pypi.org/simple`. If it cannot connect, inspect the network/proxy/TLS path with `-vv`; do not disable certificate verification and do not paste package-index credentials into logs or chat. See the official PyPI troubleshooting guide for verbose pip diagnostics.

## PyTorch and CUDA installation
## PyTorch / CPU / CUDA

Use the [official PyTorch installer selector](https://pytorch.org/get-started/locally/) and install matching PyTorch/TorchAudio builds. Do not guess a wheel.

- The latest owner-PC probe did not report NVIDIA hardware or an NVIDIA driver. Do not install a CUDA build based on an assumption.
- A CPU-only PyTorch build may be tested in `.venv-vits`, but it does not make the CUDA readiness gate pass.
- CPU VITS training speed and stability on this PC have not been benchmarked. The trainer's `--allow-cpu` flag is an explicit escape hatch, not evidence that a full run is practical.
- First check data/rights and environment compatibility. Only then consider a one-epoch, batch-size-one CPU smoke run; it is a pipeline test, not a production-quality model.
- CUDA remains blocked until an actual compatible NVIDIA GPU, driver and matching PyTorch/TorchAudio CUDA build are available and visible to `torch.cuda.is_available()`.

## Gated baseline dataset

The selected baseline is AI4Bharat Rasa Hindi female neutral speech, pinned to revision `632f55c7ac590219d41cd7adffce5b440e4604f5`, declared CC-BY-4.0. Its Hugging Face access is gated. The owner must accept the access terms in their own account and set a local `HF_TOKEN`; never send the token through chat or commit it.

The importer and validator keep the Rasa studio speaker distinct from ASSET-007. A Rasa baseline is not the owner's voice. The existing ASSET-007 intake is short, from one session, and transcript drafts remain unverified; it is insufficient for adaptation. Training-use rights must be explicitly reviewed for the precise intended use.

## Mandatory order before training

Do not guess a CUDA wheel from the GPU name alone. First record the GPU and driver with nvidia-smi, then select the operating system, package manager, Python and compute platform in the official PyTorch installer. On the latest owner-PC probe, no NVIDIA GPU/driver was reported and PyTorch is absent, so a CUDA build is not appropriate. A CPU PyTorch/TorchAudio build can be evaluated in the separate Python 3.10/3.11 VITS environment, but it will not satisfy CUDA readiness and has not been performance-tested.
1. Accept Rasa dataset terms and authenticate locally.
2. Complete the pinned import; reject partial imports.
3. Verify transcript correctness, Hindi-only text, WAV format, source provenance and license attribution.
4. Run dataset validation and retain the private import summary/manifest hashes.
5. Confirm all three splits are nonempty and the official test split is excluded from training.
6. Confirm speaker/data rights, hardware plan, package compatibility and a private experiment configuration.
7. Create/install the isolated Python 3.10/3.11 `.venv-vits`.
8. Obtain explicit run authorization, then start the training script.
9. Record code revision, dependencies, device, seed, config, dataset manifest hash and checkpoint hashes privately.

The trainer verifies the local dataset before importing Coqui/Torch. It does not bypass access gates and does not use the current private ASSET-007 pilot as training data.

## Privacy and offline rules

Keep original recordings, local working WAVs, exact transcripts, tokens, embeddings, manifests containing private identity, model checkpoints and generated voice samples out of public Git. No hosted TTS API or silent system-voice fallback is allowed. Dataset acquisition from its gated research repository is distinct from hosted speech inference; the model itself must ultimately run locally/offline.

## Explicitly not complete

No real training run, checkpoint or model-generated Hindi WAV has been produced. The local VITS adapter source exists and its fake-provider contract tests pass, but no real Coqui model has been loaded. ASSET-007 identity, audible naturalness, Android build and device inference remain untested.
The strict command must return exit code 2 when PyTorch cannot see CUDA. A GPU listed by nvidia-smi but not by torch usually indicates a driver/wheel/environment mismatch; it is not a training pass.

## Optional library roles

| Package | Intended role | State |
|---|---|---|
| PyTorch | Tensor/autograd/model training and inference | Not installed/pinned by this change; candidate-specific selection required |
| TorchAudio | Audio transforms/datasets only where the selected backend requires it | Not installed/pinned by this change; must match the chosen PyTorch release |
| NumPy | Numeric arrays and local signal data | Minimal training-tools profile |\n| SciPy | Scientific/signal-processing utilities | Optional training-audio profile |
| NumPy | Numeric arrays and local signal data | Minimal training-tools profile |
| SciPy | Scientific/signal-processing utilities | Optional training-audio profile |
| SoundFile | Local audio read/write | Minimal training-tools profile |
| librosa | Higher-level audio feature preparation | Optional training-audio profile |
| PyYAML | Human-readable experiment configuration | Minimal training-tools profile |
| TensorBoard | Local training metrics and experiment curves | Optional training-monitoring profile |
| tqdm | Progress reporting | Minimal training-tools profile |
| psutil | Cross-platform RAM fallback for preflight | Minimal training-tools profile |

No Transformers, model hub downloader, hosted inference SDK, remote dataset service, cloud TTS API, telemetry or automatic model download is added. Model-specific libraries must be justified and reviewed after M2 approval.

## Data, storage and privacy gates

1. Do not start speaker training or adaptation until explicit speaker permission, provenance and candidate-specific terms are verified.
2. Keep source recordings, exact transcripts, derived features/embeddings, split manifests tied to private identity, generated samples and checkpoints in owner-controlled local storage.
3. Use reproducible train/validation/test splits. Keep held-out evaluation recordings out of training and preprocessing-statistic fitting.
4. Hash and record the approved local dataset manifest without publishing the private media or transcript.
5. Record environment lock, GPU/driver, torch/torchaudio versions, random seeds, configuration, code revision and checkpoint hashes in private experiment records.
6. Do not publish weights or speaker likeness until all rights, quality, privacy, reproducibility and owner-release gates pass.

## Acceptance checklist

- [x] Read-only host preflight and parser unit tests added.
- [x] Minimal training-tools profile separated from optional audio-analysis and monitoring packages.
- [ ] Run preflight on the owner's actual training computer and attach the resulting non-sensitive hardware summary.
- [x] Select the Hindi-female VITS-from-random-initialization training recipe (DEC-019); this does not select an inference backend or approve a training run.
- [ ] Accept the gated Rasa dataset terms, authenticate locally and complete a full pinned import.
- [ ] Confirm training-specific source-speaker rights, exact dataset provenance and human-reviewed data acceptance.
- [ ] Use Python 3.10/3.11 and install a matched PyTorch/TorchAudio CPU or CUDA build in a new isolated `.venv-vits`.
- [ ] Benchmark a short CPU smoke run if CPU-only is being considered; do not infer practical training feasibility from PyTorch import success.
- [ ] If using CUDA, confirm `torch.cuda.is_available()` and GPU VRAM on the actual target workstation.
- [ ] Freeze candidate-specific dependency versions and reproducibility config.
- [ ] Obtain explicit run approval and only then execute the complete training pipeline.

A host probe cannot verify the remaining owner, model, data or runtime gates.


## Owner-PC probe (2026-12-26)

The owner's local preflight reported Windows 11, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM (15.79 GiB available), 169.99 GiB free workspace storage, no `nvidia-smi`, and no PyTorch in `.venv-training`. Python contract readiness is PASS; PyTorch runtime and CUDA training are BLOCKED. These figures are a host inventory only and do not establish dataset, rights, model, training, or release readiness.
- [x] Select the first training recipe: Hindi-female-neutral VITS from random initialization (DEC-019). This is not a deployable inference backend.
- [ ] Separately approve/verify a deployable inference runtime and complete offline model graph.
- [ ] Confirm speaker/data permissions and prepare a separately permission-cleared, transcript-verified dataset.
- [ ] Install a compatible PyTorch/CUDA environment in the isolated venv and record exact versions.
- [ ] Confirm torch.cuda.is_available() and GPU VRAM on the target machine.
- [ ] Freeze the candidate-specific dependency lock and reproducibility config.
- [ ] Only then implement and run the approved training/evaluation pipeline.

A host probe cannot verify the remaining owner, data, rights, dependency or runtime gates. The owner's actual training PC has not been inspected.


## Updated source/software status — 2026-12-26

The local Coqui VITS adapter and Hindi WAV CLI are now part of main. The adapter is not a trained checkpoint; it requires a separately prepared and permission-cleared ASSET-007 VITS pack. No actual Coqui model load, real speech generation or CPU training benchmark has been performed on the owner PC.

GitHub Actions run #147: Python 3.10 — 184/184 PASS; Python 3.12 — 184/184 PASS. Package metadata install, compile and dependency-free unit tests all succeeded.


## Authoritative owner-PC and CI status — 2026-12-26

Recorded preflight: Windows 11; Python 3.12.10 tools venv; Intel CPU, 12 logical cores; 31.59 GiB RAM; 15.79 GiB available RAM; 169.99 GiB free storage; no NVIDIA GPU/nvidia-smi; no PyTorch/CUDA in tools venv.

Coqui TTS 0.22.0 requires Python 3.10 or 3.11. A separate .venv-vits is not install-tested on native Windows. CPU training is unbenchmarked; do not assume performance or install CUDA without compatible NVIDIA hardware/driver.

Main CI run #153 installed the editable package without runtime dependencies, compiled source and scripts, and passed 191 tests on Python 3.10 and 191 on Python 3.12. It does not install the Coqui/PyTorch model runtime or prove a checkpoint/training run.

The gated Rasa baseline has not been imported/trained. The ASSET-007 R5 pilot remains one session with 34.29 seconds of VAD speech; its 101 word time values are estimated/not-for-training. Permission is user-attested only.

 
## Current owner-PC and CI status — 2026-12-26
 
Recorded preflight: Windows 11; Python 3.12.10 tools venv; Intel CPU with 12 logical cores; 31.59 GiB RAM; 15.79 GiB available RAM; 169.99 GiB free storage; no NVIDIA GPU/nvidia-smi; no PyTorch/CUDA in the tools venv.
 
Coqui TTS 0.22.0 requires Python 3.10/3.11. A separate .venv-vits is not install-tested on native Windows. CPU training is unbenchmarked; do not install CUDA without compatible NVIDIA hardware/driver.
 
Main CI run #153 passed editable package install, compile and 191 tests on Python 3.10 and 191 on Python 3.12. This does not install Coqui/PyTorch model runtime, import gated data, train a checkpoint or generate speech.
 
The Rasa baseline has not been imported or trained. ASSET-007's R5 pilot is one session/34.29 seconds; its 101 word times are estimates/not-for-training and permission is user-attested only.

## Resumable training and run identity — CHI-083

The VITS entrypoint now supports `--continue-path` for an interrupted CHITRA run. Every new run records a private `chitra_training_state.json` containing the pinned Rasa dataset revision/licence, a SHA-256 fingerprint over the import summary, manifest and all three split metadata files, the training settings, and the explicit identity label "Rasa baseline; not ASSET-007".

Resume is fail-closed: the run folder must contain its Coqui `config.json`, CHITRA state manifest and at least one checkpoint; the dataset fingerprint and saved configuration/settings must match; a finalized run with `training_result.json` cannot be reopened in place. Audio hashes are independently re-verified by the Rasa dataset validator before the fingerprint check. Use the exact Coqui Trainer output folder containing `config.json`, not the parent output directory.

The contract tests validate fingerprint stability/change detection, checkpoint presence, finalized-run rejection and setting mismatch. They do not execute the real Coqui resume or optimizer restore; that remains blocked until the owner has accepted/imported the gated corpus and installed the pinned runtime locally.

## Rasa baseline WAV evaluation — separate from ASSET-007

`prototype/python/scripts/synthesize_rasa_baseline.py` provides a local-only way to listen to a completed Rasa baseline run. It verifies the Rasa dataset/revision/licence, the CHITRA run manifest and a local VITS checkpoint, then emits a new mono PCM-16 WAV. It rejects non-Hindi text, unsafe checkpoint paths and an existing output path. It is not connected to VoiceKit, the ASSET-007 production adapter or JARVIS, and its output must be labelled "Rasa baseline (not ASSET-007)".

## Coqui maintenance note

The original `TTS==0.22.0` package is a legacy, pinned recipe; the upstream PyPI release history stops at 0.22.0 (December 2023). The actively maintained `coqui-tts` fork is a distinct distribution with changed packaging/runtime compatibility. Do not replace the pin in place: evaluate it in a separate virtual environment, check tokenizer/VITS/Trainer resume/Synthesizer API compatibility, and require a real local WAV plus both CI versions before migrating. References: [original TTS 0.22.0](https://pypi.org/project/TTS/0.22.0/), [coqui-tts fork](https://pypi.org/project/coqui-tts/), [fork FAQ](https://coqui-tts.readthedocs.io/en/latest/faq.html).

## Current authoritative snapshot — post PR #89 (2026-12-26)

- **Source commit validated:** `d49f3f497c3f6efa5a9c7cd08c61205b4e39159d`.
- **Main CI run #181:** editable package install and compile passed; 255/255 dependency-free tests passed on Python 3.10 and Python 3.12.
- **CHI-083:** dataset-fingerprint-bound VITS resume is implemented at the guard/API level; a separate local Rasa baseline evaluator exists. Real Coqui resume/optimizer restoration, Rasa import/training and genuine baseline WAV generation have not been performed.
- **CHI-084:** baseline evaluator captures Coqui stdout/stderr to avoid logging private evaluation sentences. R5 synthetic checksum fixtures now use newline-delimited entries; the stdout-redaction test is discovered by unittest.
- **Actual model state:** no training, checkpoint, loaded runtime or genuine CHITRA WAV. Rasa access remains gated and owner-initiated. ASSET-007 R5 remains blocked by manifest inventory, transcript/alignment, rights and session-split issues.

Historical snapshots and previous owner-PC checks below are retained for traceability; use this block for the current implementation truth.


## 2026-12-27 — CHI-101 bounded Rasa CUDA smoke path

The Rasa-first baseline route now has an optional --gpu-smoke path in the existing trainer. It does not replace the custom neural-model work or alter ordinary full-dataset CUDA training when the flag is absent.

**Bounded contract:** one epoch; default batch size 2 (maximum 4); at most 16 train and 4 validation examples; mixed precision disabled; a visible PyTorch CUDA device is mandatory; a fresh absolute output path outside the Git checkout is mandatory. The run metadata records experiment_mode=gpu_smoke and the sample limits. A stopped run must be resumed with --gpu-smoke so it cannot silently reload the entire dataset under the standard mode.

The existing CPU path is unchanged: it still requires --allow-cpu, exactly one epoch and batch size one, and caps the loaded lists at 8 training / 2 validation samples. An ordinary CUDA run without --gpu-smoke retains its prior all-samples behavior and existing defaults.

**Owner-only gates remain in force:** accept the AI4Bharat Rasa Hugging Face terms in the owner's own account; use a private local token; complete a full pinned import; validate audio, metadata, hashes and split integrity; human-review the transcripts and intended-use rights; pass the real Coqui tokenizer preflight; install the pinned TTS 0.22.0 recipe in a separate Python 3.10/3.11 environment with matching PyTorch/TorchAudio; and explicitly authorize the run. No terms were accepted, no token was used, no corpus was imported and no training/GPU job was run by CHI-101.

A successful bounded run is a pipeline/checkpoint smoke test only. It does not demonstrate convergence, speech intelligibility, naturalness, speaker identity or production readiness. The next listening step is the existing local synthesize_rasa_baseline.py tool, which must continue to label its output as **Rasa baseline (not ASSET-007)**.

The last recorded owner-PC host probe in this document is historical (2026-12-26) and reported no NVIDIA/CUDA device. CHI-101 did not perform a fresh probe of the owner's PC. Re-run the read-only preflight in the isolated VITS environment before deciding how to provision compute:

~~~powershell
python -m chitra_tts.training_preflight --workspace . --require-cuda
~~~
