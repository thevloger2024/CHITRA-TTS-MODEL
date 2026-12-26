# CHITRA Training Infrastructure — MARK 39

Snapshot: 2026-12-26

## Current state

- Host preflight utility: IMPLEMENTED; read-only inventory of Python, CPU, RAM, workspace storage, NVIDIA GPU and PyTorch/CUDA visibility.
- Optional candidate-neutral audio/data utilities: DOCUMENTED in prototype/python/requirements-training-tools.txt; not installed into the base package.
- Hindi-female VITS-from-scratch recipe: IMPLEMENTED as `prototype/python/scripts/train_hindi_female_vits.py` using the pinned Coqui TTS 0.22.0 toolkit; no training run has started.
- VITS training runtime: NOT INSTALLED in the owner's `.venv-training`; the current Python 3.12.10 environment is for contracts and preparation tools, not this pinned trainer.
- NVIDIA/CUDA: BLOCKED on the latest owner-PC probe (`nvidia-smi` absent; PyTorch absent; CUDA unavailable).
- CPU-only training: the trainer exposes an explicit `--allow-cpu` option, but CPU training speed has not been benchmarked and data/rights/run gates remain open.
- No dataset, private recording, transcript, checkpoint or model weight is included.

This is infrastructure preparation only. A green host preflight does not mean CHITRA has a selected model or is ready to train.

## Interim hardware planning targets

These are planning bands, not guaranteed requirements. Real requirements depend on the approved model graph, tokenization/frontend, sample rate, batch size, sequence length, precision, training method, data size and target device.

| Workload | Interim planning target | What it enables |
|---|---|---|
| Text/audio preparation and contract tests | 4+ logical CPU cores, 8–16 GiB RAM, 30 GiB free SSD | Metadata, text preparation, audio validation and tests; no model training claim |
| First approved local model evaluation | 8+ logical CPU cores, 32 GiB RAM, NVIDIA CUDA GPU where required, 100 GiB free SSD/NVMe | Candidate-specific install and small evaluation runs, subject to model fit |
| Fine-tuning/custom training feasibility | 32–64 GiB system RAM and preferably 24 GiB+ GPU VRAM as an initial planning target | Only a feasibility target; large models or training from scratch may need substantially more |

Do not treat 24 GiB VRAM or 100 GiB disk as a pass/fail guarantee. Before acquisition, calculate storage for model artifacts, dataset copies, temporary preprocessing, checkpoints, logs and at least one rollback checkpoint. Keep the private dataset and all checkpoints outside this public Git repository.

## Python environment

The existing CHITRA contracts and tests support Python 3.10+. The new training environment must be isolated from the default dependency-free prototype environment. Use Python 3.10 or 3.11 for the current VITS recipe because it pins `TTS==0.22.0` (the upstream package declares Python >=3.9 and <3.12). Keep the Python 3.12 `.venv-training` environment for contract tests and candidate-neutral preparation utilities. Do not upgrade or replace that environment to install VITS dependencies.

Windows PowerShell example:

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
~~~

For Linux/macOS, create and activate a separate venv with the installed Python interpreter. Do not install these optional packages globally or into the contract-test environment.

### Diagnosing "No matching distribution found"

SciPy 1.11.2 publishes a Windows x86-64 CPython 3.12 wheel, so Python 3.12 alone does not explain an empty SciPy candidate list. Check whether the configured package index/mirror exposes SciPy and whether PyPI can be reached:
~~~powershell
.\.venv-training\Scripts\python.exe -m pip index versions scipy --index-url https://pypi.org/simple
~~~

If this explicit PyPI query lists compatible versions, an approved optional audio install can use `--index-url https://pypi.org/simple`. If it cannot connect, inspect the network/proxy/TLS path with `-vv`; do not disable certificate verification and do not paste package-index credentials into logs or chat. See the official PyPI troubleshooting guide for verbose pip diagnostics.

## PyTorch and CUDA installation

Do not guess a CUDA wheel from the GPU name alone. First record the GPU and driver with nvidia-smi, then select the operating system, package manager, Python and compute platform in the official PyTorch installer. On the latest owner-PC probe, no NVIDIA GPU/driver was reported and PyTorch is absent, so a CUDA build is not appropriate. A CPU PyTorch/TorchAudio build can be evaluated in the separate Python 3.10/3.11 VITS environment, but it will not satisfy CUDA readiness and has not been performance-tested.

- Official selector: https://pytorch.org/get-started/locally/
- Previous/version-specific wheel commands: https://pytorch.org/get-started/previous-versions/
- TorchAudio compatibility and dependency notes: https://docs.pytorch.org/audio/stable/installation

The TorchAudio compatibility matrix is version-sensitive. Use the release pairing shown by its official matrix rather than mixing arbitrary torch and torchaudio versions. Do not copy a CUDA command from an old research note.

After installation, run:

~~~powershell
nvidia-smi
python -m chitra_tts.training_preflight --workspace .
python -m chitra_tts.training_preflight --workspace . --require-cuda
python -c "import torch; print(torch.__version__); print(torch.version.cuda); print(torch.cuda.is_available())"
~~~

The strict command must return exit code 2 when PyTorch cannot see CUDA. A GPU listed by nvidia-smi but not by torch usually indicates a driver/wheel/environment mismatch; it is not a training pass.

## Optional library roles

| Package | Intended role | State |
|---|---|---|
| PyTorch | Tensor/autograd/model training and inference | Not installed/pinned by this change; candidate-specific selection required |
| TorchAudio | Audio transforms/datasets only where the selected backend requires it | Not installed/pinned by this change; must match the chosen PyTorch release |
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
