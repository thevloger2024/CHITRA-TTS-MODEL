# CHITRA Python Contracts and Local Utilities

The Python package contains model-independent contracts and local utilities, plus an explicit local Coqui VITS adapter. A backend implementation is not a trained model. The adapter loads only a checksum-verified Hindi ASSET-007 model pack prepared by the owner; the public repository contains no checkpoint or voice recording.

## Main components
- chitra_tts/language/: strict Hindi-only Devanagari normalization and diagnostic pronunciation metadata.
- chitra_tts/kit.py: fail-closed VoiceKit; never chooses a fallback.
- chitra_tts/prosody.py: pause/intonation metadata and validated controls; not audio generation.
- chitra_tts/inference.py: local model lifecycle, manifest verification, complete WAV validation and provider-defined streaming contracts.
- chitra_tts/backends/coqui_vits.py: local-only VITS runtime adapter for an approved ASSET-007 checkpoint.
- chitra_tts/artifact_manifest.py: local SHA-256 and file-size verification.
- scripts/create_local_vits_model_pack.py: local model metadata and manifest creator; does not download or train.
- chitra_tts/private_dataset.py: private dataset preparation helpers; no ASR or training is performed by the helper.

## Install and test

From this directory with Python 3.10+:

~~~powershell
python -m compileall -q chitra_tts tests scripts
python -m unittest discover -s tests -v
~~~

Base contract tests use only the standard library. Backend integration tests inject a test-only synthesizer; they do not import Coqui, use model weights, or prove neural speech quality.

## Local Coqui VITS runtime

The optional runtime is pinned to Coqui TTS 0.22.0 and is designed for the existing VITS-from-random-initialization training recipe. Use an isolated Python 3.10/3.11 environment and install the matching local PyTorch/TorchAudio build first. Do not install the runtime globally. See docs/VOICE/LOCAL_VITS_BACKEND.md.

The adapter loads only local config/checkpoint paths; verifies every file against model-manifest.json before loading; requires Hindi hi-IN, Devanagari character input and voice ID ASSET-007; requires a local permission declaration for both training and inference; rejects Rasa baseline speaker weights, multilingual configs, network-required runtime, mismatched hashes and unsupported pitch/emotion/breathing controls; uses VITS duration scaling for speech rate and inserts configured silence for planned punctuation pauses; returns PCM-16 mono WAV.

It does not implement true pitch shifting, emotion-conditioned acoustic generation, breathing sounds or streaming.

### Model pack preparation (local only)

A completed, owner-approved ASSET-007 VITS training run must first produce its config and checkpoint. Copy templates/voice-permission.template.json to the private model folder as voice-permission.json, then fill it only when the permission evidence exists. Keep the model folder outside Git.

~~~powershell
python scripts/create_local_vits_model_pack.py --model-dir "D:\private\chitra\ASSET-007-vits" --revision "asset007-vits-r1"
~~~

The model folder must contain config.json, best_model.pth and voice-permission.json. The script creates model-metadata.json and model-manifest.json. No model data is copied or uploaded.

### Run locally in Python

~~~python
from pathlib import Path
from chitra_tts import InferenceEngine, InferenceRequest
from chitra_tts.backends import CoquiVitsBackend

backend = CoquiVitsBackend(Path(r"D:\private\chitra\ASSET-007-vits"), device="cpu")
engine = InferenceEngine(backend)
engine.load()
result = engine.generate(InferenceRequest("नमस्ते। आज हम हिन्दी में बात करेंगे।"))
Path("chitra-output.wav").write_bytes(result.audio.data)
engine.close()
~~~

A missing or invalid checkpoint produces an unavailable/error status. No dummy audio, silence, Android TTS or alternate speaker is generated as a fallback.

## Current model and data boundary

No ASSET-007 checkpoint, approved local permission file or Coqui runtime installation has been supplied to this repository session. The current private pilot is four speech segments totaling 34.29 seconds with unverified transcript drafts from one session; this is not adequate for training a useful TTS model. The gated Rasa female-neutral subset is a separate baseline speaker, not ASSET-007. Do not label it as the target voice or load it into this adapter.

Real generation, pronunciation quality, ASSET-007 similarity, offline cold-start, performance, GPU/CPU compatibility and Android inference remain unverified until an approved model pack is available.
