# Hindi Female VITS — local training

Scope: Hindi only, female source speaker, neutral style. VITS starts from random weights. No hosted TTS API or pretrained checkpoint is used.

The AI4Bharat Rasa female studio voice is a separate speaker, not ASSET-007. The owner's 36.6-second recording is too short for scratch training; a later ASSET-007 adaptation requires substantially more clean, verified same-speaker audio.

## Access

Rasa is CC-BY-4.0 but gated on Hugging Face. Sign in at:
https://huggingface.co/datasets/ai4bharat/Rasa
Review/accept its access terms, create a read token and set HF_TOKEN in the local shell only. Never paste it into chat or commit it.

PowerShell: $env:HF_TOKEN = "hf_your_read_token"
Bash: export HF_TOKEN="hf_your_read_token"

## Install

Use a dedicated Python 3.10 or 3.11 environment. The pinned `TTS==0.22.0` recipe does not support Python 3.12; do not reuse the `.venv-training` environment used for Python 3.12 contract tests.

PowerShell, from `prototype/python`:

    py -0p
    py -3.11 -m venv .venv-vits
    .\.venv-vits\Scripts\python.exe -m pip install --upgrade pip

Install the matching PyTorch and TorchAudio builds using the official PyTorch selector. Choose **CPU** on a computer without an NVIDIA CUDA GPU; choose a CUDA build only when a compatible NVIDIA GPU and driver are present. Then install this recipe:

    .\.venv-vits\Scripts\python.exe -m pip install -r training/requirements-training.txt

Keep `.venv-vits` separate from `.venv-training`. Do not paste Hugging Face tokens into chat or commit them.

## Import neutral Hindi-female files

    python scripts/import_rasa_hindi_female.py --output-dir private_voice/rasa_hindi_female

The importer pins revision 632f55c7ac590219d41cd7adffce5b440e4604f5, filters Hindi/female/neutral only, converts to mono 22.05kHz PCM-16 WAV, creates deterministic validation from train, and keeps official test separate. It writes local SHA-256 manifest and metadata. Partial import is not trainable.

## Record more of ASSET-007

    python scripts/generate_hindi_female_recording_script.py --output private_voice/ASSET-007_hindi_female_script.md

This creates vowel/consonant/nukta/matra/conjunct/barakhadi and natural-sentence prompts. Record them in the same consenting female voice with exact per-take transcript. Text coverage is not acoustic proof.

## Train from scratch

After all dataset, permission, and run-approval gates pass, launch on a compatible CUDA workstation:

    python scripts/train_hindi_female_vits.py --dataset-dir private_voice/rasa_hindi_female --output-dir training/output/chitra_hi_female_vits --epochs 1000 --batch-size 12

A CPU-only run is an explicit experimental option, not a performance-ready path. It requires a CPU PyTorch/TorchAudio build and `--allow-cpu`; no CPU training-speed benchmark has been completed on the owner's computer. Start only with a one-epoch, batch-size-one smoke run after the full dataset is approved and imported. A CPU run does not make the CUDA gate pass.

The trainer fails closed on incomplete data, incorrect scope, unsupported characters, missing splits or an existing output path. Test data is never passed to the trainer.

Audio, manifests, tokens, checkpoints and logs stay in gitignored local folders.
