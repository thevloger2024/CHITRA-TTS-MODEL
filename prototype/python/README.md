# CHITRA Python Contracts and Local Utilities

This package contains the Hindi-only frontend, prosody planning, model-neutral local inference orchestration and a local Coqui VITS adapter. **The adapter is backend software, not a trained TTS model.** It loads only a checksum-verified, permission-cleared Hindi ASSET-007 model pack supplied in a private local folder. The public repository contains no checkpoint or voice recording.

## Main components

- chitra_tts/language/: strict Hindi Devanagari normalization and diagnostic G2P/IPA metadata.
- chitra_tts/kit.py: fail-closed VoiceKit.
- chitra_tts/prosody.py: pause/intonation and delivery metadata.
- chitra_tts/inference.py: local model lifecycle, manifest verification, complete WAV validation and provider streaming contracts.
- chitra_tts/backends/coqui_vits.py: local-only Coqui VITS runtime adapter.
- chitra_tts/artifact_manifest.py: file-size and SHA-256 verification.
- scripts/create_local_vits_model_pack.py: private local metadata/manifest creator; it does not download or train.
- templates/voice-permission.template.json: blank owner-permission declaration.

## Install and test

Run from this directory with Python 3.10+:

~~~powershell
python -m compileall -q chitra_tts tests scripts
python -m unittest discover -s tests -v
~~~

The base contract tests use the standard library. Backend tests inject a fake synthesizer and fake test-only checkpoint bytes; they do not prove real speech generation or naturalness.

## Local Coqui VITS runtime

The optional runtime is pinned to Coqui TTS 0.22.0 in requirements-runtime-coqui-vits.txt. Use an isolated compatible Python 3.10/3.11 environment and install a matching local PyTorch/TorchAudio build first. Do not install globally. The adapter imports Coqui lazily and does not fetch model files.

### Private model-pack layout

After a separate authorized ASSET-007 VITS training/adaptation run, keep the local pack outside Git:

~~~text
ASSET-007-vits/
├── config.json
├── best_model.pth
├── voice-permission.json
├── model-metadata.json
└── model-manifest.json
~~~

Copy templates/voice-permission.template.json into the private model directory as voice-permission.json. Set its owner_attested, training_use_authorized and inference_use_authorized fields to true only after the specific recording's provenance and permission evidence has been reviewed. Record only a SHA-256 reference to private permission evidence. The template deliberately has all permissions disabled.

The separate Rasa Hindi female-neutral baseline belongs to a different speaker; it is not ASSET-007 and cannot be passed off as the target voice.

### Create the local pack manifest

After config.json, best_model.pth and the completed permission file exist:

~~~powershell
python scripts/create_local_vits_model_pack.py --model-dir "D:\private\chitra\ASSET-007-vits" --revision "asset007-vits-r1"
~~~

The script checks the local VITS character-input config and creates metadata and a SHA-256/size manifest for the config, checkpoint, permission declaration and metadata. It does not download, copy or upload model files.

### Generate a local WAV

~~~python
from pathlib import Path
from chitra_tts import InferenceEngine, InferenceRequest
from chitra_tts.backends import CoquiVitsBackend

backend = CoquiVitsBackend(Path(r"D:\private\chitra\ASSET-007-vits"), device="cpu")
engine = InferenceEngine(backend)
engine.load()  # checks permission declaration and local SHA-256 manifest
result = engine.generate(InferenceRequest("नमस्ते। आज हम हिन्दी में बात करेंगे।"))
Path("chitra-output.wav").write_bytes(result.audio.data)
engine.close()
~~~

A missing/invalid checkpoint, permission declaration, checksum or local runtime causes an unavailable/error response. No dummy audio, silence, Android TTS, hosted API or alternate-speaker fallback is generated.

## Capabilities and limitations

- Hindi Devanagari input only (hi-IN); Latin-script tokens and other languages are rejected.
- Model input is Devanagari graphemes because this VITS recipe uses use_phonemes=false. CHITRA's IPA output is diagnostic metadata, not the model's phoneme input.
- WAV output is mono PCM-16, at the local model's configured sample rate.
- Rate is controlled with the VITS duration scale; punctuation pauses are inserted as digital silence.
- Pitch shifting, non-neutral emotion conditioning, breath audio and streaming are not implemented by this adapter and are rejected rather than simulated.

## Current blocker

No trained ASSET-007 checkpoint, approved local permission evidence or local Coqui runtime was supplied in this repository session. The current private pilot is four segments totaling 34.29 seconds with unverified transcript drafts from one recording session. It is not enough for a useful target-speaker TTS training run. Human transcript verification, broader same-speaker recording coverage, recording/session-held-out evaluation and training/inference permissions still block model training.

The current PR adds only tested software contracts. Real synthesis, pronunciation quality, ASSET-007 similarity, offline cold-start, runtime performance, GPU/CPU compatibility and Android deployment remain unverified until a real local pack is available.


## Command-line synthesis

After an approved local ASSET-007 pack is ready:

~~~powershell
python scripts/synthesize_hindi.py --model-dir "D:\private\chitra\ASSET-007-vits" --text "नमस्ते। आज हम हिन्दी में बात करेंगे।" --output "D:\private\chitra\output.wav" --device cpu --rate 1.0
~~~

For longer passages, use a UTF-8 text file with --text-file instead of --text. The CLI never overwrites an existing output file. It prints only model/output metadata and timing, not the input transcript. It returns an error until the permission-cleared local checkpoint and runtime load successfully.
