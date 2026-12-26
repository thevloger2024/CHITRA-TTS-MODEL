# CHITRA Python — MARK 39

This package contains the Hindi-only text frontend, model-neutral inference contracts, local audio/data utilities, and an optional VITS-from-random-initialization training recipe.

**Important current state:** the source and contract tests are implemented, but CHITRA has no trained checkpoint, no concrete inference provider, and no real speech-generation backend. A fake backend in tests creates synthetic PCM fixtures; it is not a TTS model.

## Active product scope

- Language: Hindi (India), `hi-IN` only.
- Input: Devanagari Hindi. Latin-script English, Hinglish and Romanized Hindi are rejected rather than guessed.
- Inference: local/offline only; no hosted TTS API and no alternate system-voice fallback.
- Voice identity: ASSET-007 only after explicit permission and rights checks. The Rasa baseline voice is a different studio speaker and must never be described as ASSET-007.

## Package contents

- `chitra_tts/contracts.py`, `kit.py`: request/audio/provider contracts and fail-closed VoiceKit facade.
- `chitra_tts/language/`: Hindi normalization, pronunciation and diagnostic IPA metadata. G2P coverage remains partial and needs native-speaker/held-out evaluation.
- `chitra_tts/prosody.py`: sentence/pause/intonation/emotion metadata. This does not alter audio.
- `chitra_tts/inference.py`: model-neutral WAV validation, metrics, streaming contract and local model lifecycle. No provider implementation is bundled.
- `chitra_tts/rasa_dataset.py`: fail-closed integrity checks for the pinned local Rasa import, metadata, WAVs, provenance, splits and SHA-256 files.
- `chitra_tts/training_preflight.py`: read-only OS/CPU/RAM/storage/NVIDIA/PyTorch/CUDA inventory.
- `chitra_tts/private_dataset.py`, `scripts/prepare_private_voice_dataset.py`: private local recording preparation and transcript-verification gate.
- `scripts/import_rasa_hindi_female.py`: gated, pinned Hindi-female neutral baseline import.
- `scripts/train_hindi_female_vits.py`: VITS-from-random-initialization training entrypoint; requires a complete integrity-verified dataset and its own compatible environment.
- `reference_audio.py`: local audio preparation and source/crop fingerprinting.
- `evaluation/hindi_baseline_corpus.json`: text-only Hindi evaluation inputs.

## Contract tests

From this directory, use Python 3.10 or newer:

~~~powershell
python -m compileall -q chitra_tts tests
python -m unittest discover -s tests -v
~~~

The CI matrix checks Python 3.10 and 3.12. Tests are dependency-free and do not download a model or call hosted speech services. Passing them validates code/contracts only, not audio quality or real speech generation.

## Separate environments

Keep `.venv-training` (Python 3.12 in the latest owner-PC log) for contract tests and candidate-neutral preparation tools. The pinned legacy `TTS==0.22.0` training recipe requires Python >=3.9 and <3.12, so use a separate Python 3.10 or 3.11 environment named `.venv-vits`. The trainer now checks this before loading training dependencies. See [training/README.md](training/README.md).

The latest owner-PC probe found no NVIDIA GPU/driver through `nvidia-smi` and no PyTorch in `.venv-training`. CUDA training is therefore BLOCKED. A CPU-only PyTorch build can be explored only in `.venv-vits`, with the explicit `--allow-cpu` flag after the dataset, speaker-rights and experiment gates pass. CPU speed has not been benchmarked; do not assume a practical training run.

## Dataset and training boundaries

AI4Bharat Rasa is gated on Hugging Face. Accept its access terms in your own account and keep `HF_TOKEN` local; never paste the token into chat or commit it. A full import is required. The trainer verifies the exact dataset revision, licence, metadata, safe audio paths, per-file SHA-256, transcript/script restrictions and split consistency before loading training packages.

The Rasa studio speaker is not ASSET-007. The existing private pilot is short and from one session, with unverified transcript drafts; it is not enough for ASSET-007 adaptation. Keep all private audio, transcripts, keys, embeddings, imported dataset files and checkpoints outside Git.

No training has run and no checkpoint exists. A Rasa VITS baseline, even after training, would not prove ASSET-007 voice identity. Real local inference still needs a concrete offline provider adapter and human listening review.

## Local audio helpers

Reference clip preparation (FFmpeg required):

~~~powershell
.\scripts\prepare_reference_audio.ps1 -Source "C:\path\to\recording.ogg" -Output "C:\private\ASSET-007-reference.wav"
~~~

The helper does not overwrite source or existing output. Keep the source, prepared WAV and exact transcript private.

## Retired/research-only model boundaries

IndicF5 is retired and must not be restored. Maya 2 Native was screened as documentation/source research only under DEC-018; no code, weights or dependencies are approved for acquisition or integration. Neither is an active fallback.
