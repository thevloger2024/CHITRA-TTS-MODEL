# CHITRA — Contract and Utility Testing Runbook

Snapshot: 2026-12-26  
Target: dependency-free Python contracts and local audio utilities.

## Current capability boundary
- Provider contracts and fail-closed VoiceKit remain.
- Reference-audio preparation/fingerprinting and WAV diagnostics remain.
- A frozen 12-case Hindi text-only corpus and a generic evaluation runner remain.
- CI evaluation uses fake test backends only.
- The DEC-020 Coqui VITS adapter and model-pack tooling are implemented, but **no trained ASSET-007 checkpoint/model pack is available**. Real TTS, ASSET-007 listening and offline model inference remain unavailable. Coqui supports complete WAV output only; it has no streaming implementation.
- The former IndicF5 model, setup/download workflow, Windows synthesis GUI and candidate-specific launcher were retired by DEC-011.

## Run the dependency-free tests

From `prototype/python`:

~~~powershell
python --version
python -m compileall -q chitra_tts tests
python -m unittest discover -s tests -v
~~~

Use Python 3.10 or newer. The supported CI matrix checks Python 3.10 and 3.12. These tests do not download a model, call a hosted TTS service or produce a real voice sample. Test doubles and generated WAV fixtures are contract evidence only.

## Optional local reference preparation
Use `docs/WINDOWS_TESTER_QUICKSTART.md` only for the standalone FFmpeg-based private reference conversion helper. Keep the original recording, prepared WAV and exact transcript local.

## Evaluation runner
The generic `run_hindi_evaluation(voice)` function accepts an injected VoiceKit-compatible backend. CI passes fake backends to verify corpus validation, local report writing and failure handling. Do not interpret these tests as real speech generation, Hindi pronunciation quality or ASSET-007 similarity.

## Local Coqui VITS inference gate
The Coqui 0.22.0 adapter is runtime infrastructure only. It loads only a complete local ASSET-007 model pack with config, checkpoint, model metadata, permission declaration and SHA-256 manifest. It never downloads weights. The pack and rights evidence are absent, so end-to-end inference remains blocked. It does not implement sync or async streaming; stream requests fail closed without a provider method. Do not interpret fake-synthesizer tests as model execution.

## Private dataset preparation

From `prototype/python`, with Python 3.10+ and a user-installed FFmpeg:

~~~powershell
python scripts/prepare_private_voice_dataset.py --segments-manifest "C:\\path\\to\\segments_manifest.json" --master-wav "C:\\path\\to\\cleaned_master.wav" --output-dir "private_voice\\asset007_dataset_<session>"
python -m unittest discover -s tests -p test_private_dataset.py -v
~~~

The output directory must be new and should remain under the ignored `private_voice/` folder. Transcript JSON is optional and private; an entry is used only when `verified: true`. The helper does not run ASR or training. VAD clips remain unsplit and unannotated until human review. See `docs/VOICE/PRIVATE_DATASET_PREPARATION.md`.

## Prosody metadata tests

The dependency-free suite includes test_prosody.py. Run the same full suite using the commands above. The 12 prosody tests verify settings bounds, exact text preservation, punctuation-based intonation, pause planning/scaling, per-segment emotion metadata, optional breath-placement markers and Windows CRLF versus paragraph boundaries. These tests do not generate audio and do not prove audible naturalness, actual pause insertion, breathing, speaker similarity or model compatibility.


## Prepared Hindi request consistency

InferenceEngine now delegates normalization/G2P to `VoiceKit.prepare_request()` exactly once. Complete generation and optional sync/async PCM stream providers receive `PreparedHindiRequest`, matching the stable `VoiceBackend` contract. Coqui VITS remains complete-WAV only; its stream capabilities are false and stream requests fail closed. This change is tested with fake providers, not a real model.
