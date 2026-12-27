# CHITRA Python — MARK 39

The Python package contains model-independent Hindi text/runtime contracts, reusable local utilities, and an optional Hindi-female VITS-from-random-initialization training recipe. **There is still no trained checkpoint, active synthesis backend, or working speech-generation runtime.** The VITS recipe is a training path, not an inference backend. IndicF5 remains retired by DEC-011.

## Contents
- `chitra_tts/contracts.py`: dependency-free request, audio, status and backend protocol types.
- `chitra_tts/kit.py`: fail-closed VoiceKit facade. With no injected backend it reports unavailable; it never chooses a fallback.
- `chitra_tts/prosody.py`: dependency-free prosody settings, sentence/intonation metadata, pause planning and optional breath-placement markers; no audio is synthesized.
- `chitra_tts/local_io.py`: exact reference-transcript input helper and atomic local WAV writer.
- `chitra_tts/audio_diagnostics.py`: objective WAV format/signal checks; it does not score pronunciation or speaker similarity.
- `chitra_tts/evaluation.py`: generic Hindi corpus runner that accepts an injected VoiceKit-compatible backend. Current tests use fake backends only.
- `reference_audio.py`: local source/crop fingerprinting and reference-audio preparation helpers.
- `scripts/prepare_reference_audio.ps1`: optional FFmpeg local conversion helper.
- `scripts/import_rasa_hindi_female.py`: gated, pinned local import of the approved Hindi-female neutral Rasa baseline corpus.
- `scripts/train_hindi_female_vits.py`: VITS from-random-initialization training entrypoint; it requires the dedicated training environment and a complete approved dataset.
- chitra_tts/training_budget.py: architecture-neutral, standard-library-only arithmetic for explicitly supplied memory components and raw PCM payload storage.
- scripts/report_training_budget.py: text/JSON CLI for the resource estimator; it does not install, download or start training.
- tests/test_training_budget.py: synthetic-only validation of arithmetic, input boundaries and CLI output.
- `evaluation/hindi_baseline_corpus.json`: text-only 12-case Hindi evaluation inputs.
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

This is an orchestration interface, **not an active TTS backend**. Test doubles in `tests/test_inference_engine.py` do not generate speech. No real local model, generated WAV, streaming provider or latency result is currently available; M2 model approval and M3 real inference remain BLOCKED.


## VITS training environment

Optional candidate-neutral preparation tools live in requirements-training-tools.txt. Signal-processing extras are separate in requirements-training-audio.txt, and local metrics extras are in requirements-training-monitoring.txt. Install only into the isolated training venv. PyTorch, TorchAudio and CUDA wheels must be selected after a future model/runtime decision and a hardware/driver check. See ../../docs/TRAINING_INFRASTRUCTURE.md. The base pyproject remains dependency-free.
The VITS recipe is pinned to Coqui TTS 0.22.0 and must run in a separate Python 3.10 or 3.11 environment. The existing Python 3.12 `.venv-training` is for contracts and preparation utilities; it is not the VITS environment. See `training/README.md` for the CPU/CUDA distinction, gated dataset import and training gates. CPU training is unbenchmarked and requires the trainer's explicit `--allow-cpu` flag. No real training or speech synthesis has been run.
IndicF5 is retired and must not be restored. Maya 2 Native was screened as documentation/source research only under DEC-018; no code, weights or dependencies are approved for acquisition or integration. Neither is an active fallback.

## Local VITS training utilities

The training-only entrypoints are deliberately kept outside the base inference API. `scripts/train_hindi_female_vits.py` now supports guarded continuation of its own Coqui Trainer output folder using a dataset/metadata SHA-256 fingerprint. `scripts/synthesize_rasa_baseline.py` can create a local listening WAV from a completed Rasa run and always identifies that voice as "Rasa baseline (not ASSET-007)". Neither function starts automatically, downloads data/models or changes the ASSET-007 production provider.


## Architecture-neutral resource budget (CHI-094)

The read-only estimator is independent of any selected model architecture. Supply a parameter count and the byte widths you actually intend to use; optionally supply gradient bytes per parameter and either a direct activation-memory byte total or activation bytes per sample with an explicit batch size.

Example (illustrative arithmetic only; these values are not CHITRA model dimensions or an approved optimizer configuration):

~~~powershell
python scripts/report_training_budget.py --parameter-count 1000000 --parameter-bytes-per-parameter 4 --optimizer-state-bytes-per-parameter 8 --gradient-bytes-per-parameter 4 --activation-bytes-per-sample 1048576 --batch-size 4 --format json
~~~

For raw, uncompressed PCM payload storage, supply all four audio fields together. Duration is a decimal string so sample-frame arithmetic remains exact:

~~~powershell
python scripts/report_training_budget.py --parameter-count 1000000 --parameter-bytes-per-parameter 4 --optimizer-state-bytes-per-parameter 8 --duration-seconds 3600 --sample-rate-hz 16000 --channels 1 --bits-per-sample 16
~~~

The output separates parameters, optimizer state, gradients and activations. Missing gradient or activation information remains explicitly unknown. The subtotal is not peak RAM/VRAM and excludes framework/CUDA context, workspaces, temporary buffers and allocator fragmentation. No throughput or training-time estimate is produced. PCM bytes exclude container headers, compression and filesystem overhead. This tool neither imports the gated Rasa corpus nor accesses private ASSET-007 material; it does not run training or inference.


## CHI-094 verification

PR #107 latest source head ab52bd72e3ebede768e56fa40a0ae4840624f22b passed Actions run #232 with editable installation, compile and 292/292 dependency-free tests on Python 3.10 and 3.12. The estimator accounts only for explicitly supplied memory components; absent values remain unknown. It is not a trained model, peak-VRAM predictor, throughput estimator or synthesis backend.
