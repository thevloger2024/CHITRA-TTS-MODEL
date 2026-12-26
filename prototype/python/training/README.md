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

Use Python 3.10 or 3.11. Install matching local PyTorch/torchaudio CUDA wheels first, then from prototype/python:
    python -m venv .venv-chitra-tts
    python -m pip install --upgrade pip
    python -m pip install -r training/requirements-training.txt

## Import neutral Hindi-female files

    python scripts/import_rasa_hindi_female.py --output-dir private_voice/rasa_hindi_female

The importer pins revision 632f55c7ac590219d41cd7adffce5b440e4604f5, filters Hindi/female/neutral only, converts to mono 22.05kHz PCM-16 WAV, creates deterministic validation from train, and keeps official test separate. It writes local SHA-256 manifest and metadata. Partial import is not trainable.

## Record more of ASSET-007

    python scripts/generate_hindi_female_recording_script.py --output private_voice/ASSET-007_hindi_female_script.md

This creates vowel/consonant/nukta/matra/conjunct/barakhadi and natural-sentence prompts. Record them in the same consenting female voice with exact per-take transcript. Text coverage is not acoustic proof.

## Train from scratch

On a CUDA workstation after successful full import:
    python scripts/train_hindi_female_vits.py --dataset-dir private_voice/rasa_hindi_female --output-dir training/output/chitra_hi_female_vits --epochs 1000 --batch-size 12

The trainer fails closed on incomplete data, incorrect scope, unsupported characters, missing splits or an existing output path. Test data is never passed to the trainer.

Audio, manifests, tokens, checkpoints and logs stay in gitignored local folders.
