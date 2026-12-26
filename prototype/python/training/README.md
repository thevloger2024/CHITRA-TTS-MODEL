# Hindi Female VITS — local training recipe

Project: MARK 39 — CHITRA TTS MODEL  
Scope: one Hindi-only, female-source, neutral-style baseline. VITS starts from random initialization. This recipe does not use a pretrained voice checkpoint and does not provide a synthesis runtime.

**Training state:** recipe/scripts are present; gated data import is not complete; training has not run; no checkpoint exists. The AI4Bharat Rasa speaker is a separate studio speaker, not ASSET-007.

## 1. Dataset access

Rasa is distributed under CC-BY-4.0 but access is gated on Hugging Face:

https://huggingface.co/datasets/ai4bharat/Rasa

Sign in, review and accept the dataset terms in your own account, create a read token and set `HF_TOKEN` locally. Never paste the token into chat or commit it.

PowerShell:
~~~powershell
$env:HF_TOKEN = "hf_your_read_token"
~~~

## 2. Use a separate training environment

The VITS recipe pins `TTS==0.22.0`, which declares Python `>=3.9,<3.12`. The user's working contract environment is Python 3.12 and must remain untouched. Create a separate Python 3.10 or 3.11 venv.

From `prototype/python`:

~~~powershell
py -0p
py -3.11 -m venv .venv-vits
.\.venv-vits\Scripts\python.exe -m pip install --upgrade pip
~~~

Install a matching PyTorch/TorchAudio build using the official selector: https://pytorch.org/get-started/locally/

- Select Windows and **CPU** for a computer with no supported NVIDIA CUDA GPU.
- Select a CUDA wheel only when a compatible NVIDIA GPU and driver are actually present.
- Do not guess or copy old CUDA install commands.
- Then install the pinned trainer:

~~~powershell
.\.venv-vits\Scripts\python.exe -m pip install -r training/requirements-training.txt
~~~

The trainer checks the Python version before loading Coqui dependencies. Python 3.12 is valid for CHITRA contracts but not for this pinned TTS 0.22.0 recipe. **Windows training installation is not yet verified by CHITRA CI.** Upstream Coqui TTS 0.22.0 documents Ubuntu testing and its PyPI classifiers list POSIX/Linux; a successful Python venv alone does not prove the full Windows training stack installs. First perform an install-only smoke check in the disposable .venv-vits environment. Do not import the whole dataset or start training until that succeeds. WSL2 Ubuntu is a possible separate environment to evaluate, not something configured by this repository.

## 3. Import the baseline corpus

Only after accepting the dataset terms and setting the local token:

~~~powershell
.\.venv-vits\Scripts\python.exe scripts/import_rasa_hindi_female.py --output-dir private_voice/rasa_hindi_female
~~~

The importer pins revision `632f55c7ac590219d41cd7adffce5b440e4604f5`, filters Hindi/female/neutral records, converts audio to mono 22.05 kHz PCM-16 WAV, creates deterministic validation rows from train, preserves the official test split, and writes a manifest and per-file SHA-256 hashes. Partial imports are not trainable.

Before training, the trainer runs the dependency-free local dataset validator. It checks the pinned source/license/filter scope, manifest/metadata consistency, safe local paths, WAV properties, duplicate IDs/source files, exact audio hashes, Hindi-only text and nonempty train/validation/test splits. Do not edit imported files after validation; re-import to restore a trusted dataset if anything changes.

## 4. Train only after the gates pass

Training requires a full integrity-verified import, human review of corpus quality/transcripts, confirmed intended-use rights, a reproducible environment and a separately authorized experiment.

CUDA workstation command:

~~~powershell
.\.venv-vits\Scripts\python.exe scripts/train_hindi_female_vits.py --dataset-dir private_voice/rasa_hindi_female --output-dir training/output/chitra_hi_female_vits --epochs 1000 --batch-size 12
~~~

The latest owner-PC preflight did not find NVIDIA hardware or PyTorch. CUDA training is BLOCKED there. The trainer has an explicit CPU-only escape hatch, but CPU speed and stability on that machine have **not** been benchmarked. Do not start a long CPU run. After the complete data/rights gates pass, a short one-epoch, batch-size-one smoke run may be evaluated in a separate CPU venv using `--allow-cpu`; it is only a pipeline smoke test, not a useful final model.

## 5. Speaker identity boundary

The Rasa studio voice is not ASSET-007. A trained Rasa baseline must not be called the owner's voice. ASSET-007 adaptation needs substantially more clean, same-speaker recordings, exact human-verified transcripts, multiple recording sessions, a leakage-safe held-out split and explicit training-use rights. The existing short one-session pilot is insufficient.

All audio, manifests, transcripts, tokens and checkpoints remain in gitignored local folders. No hosted TTS API is used. Training a baseline does not automatically create a VoiceKit inference provider; that requires a separate local/offline adapter and end-to-end WAV/listening tests.
