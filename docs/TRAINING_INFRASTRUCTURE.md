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

Python contract readiness is PASS. PyTorch runtime and CUDA training are BLOCKED in the current environment. The owner's local run compiled the source and passed 133 tests before the latest Rasa-dataset integrity work was added to main; re-run the tests after pulling the latest head.

## Current implementation state

- Host preflight: IMPLEMENTED; read-only inventory only.
- Candidate-neutral tools: optional `requirements-training-tools.txt` profile.
- Hindi-female VITS training entrypoint: IMPLEMENTED using random initialization and the pinned `TTS==0.22.0` trainer dependency.
- Gated Rasa importer: IMPLEMENTED; imports the pinned Hindi-female neutral baseline only after local Hugging Face access is granted.
- Rasa dataset validator: IMPLEMENTED; validates pinned provenance/scope, safe paths, audio format, SHA-256, transcripts, metadata, and split consistency before the trainer imports heavy model packages.
- Training runtime in the owner's current venv: NOT INSTALLED.
- Training execution: NOT RUN; no checkpoint exists.
- Concrete inference backend: NOT IMPLEMENTED; no generated Hindi WAV exists.

A working host-preflight utility and passing code tests do not mean the dataset is ready, a model is trained, or speech generation is available.

## Python environment separation

The active CHITRA contract tests support Python 3.10+. Keep the user's current Python 3.12 `.venv-training` for contract tests and preparation tools.

The selected legacy training pin `TTS==0.22.0` declares Python `>=3.9,<3.12` (see [PyPI package metadata](https://pypi.org/project/TTS/0.22.0/)). Therefore create a separate Python 3.10 or 3.11 environment named `.venv-vits`. The VITS entrypoint now rejects unsupported Python versions before loading training dependencies. Native Windows installation of the pinned legacy Coqui TTS 0.22.0 stack has not been verified by CHITRA CI; upstream documentation describes Ubuntu testing and package classifiers list POSIX/Linux. Treat install compatibility as an open gate. Perform an isolated install-only smoke test before importing data. WSL2 Ubuntu may be evaluated separately if native Windows installation fails.

PowerShell, from `prototype/python`:

~~~powershell
py -0p
py -3.11 -m venv .venv-vits
.\.venv-vits\Scripts\python.exe -m pip install --upgrade pip
~~~

Do not delete or repurpose `.venv-training`. Install the model-specific dependencies only in `.venv-vits`.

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

No real training run, checkpoint, VITS inference adapter, valid model-generated Hindi WAV, ASSET-007 voice identity test, audible naturalness test, Android build or device inference has been performed.
