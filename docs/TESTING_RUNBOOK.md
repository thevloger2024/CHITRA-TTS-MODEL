# CHITRA — Contract and Utility Testing Runbook

Snapshot: 2026-12-26  
Target: dependency-free Python contracts and local audio utilities.

## Current capability boundary
- Provider contracts and fail-closed VoiceKit remain.
- Reference-audio preparation/fingerprinting and WAV diagnostics remain.
- A frozen 12-case Hindi text-only corpus and a generic evaluation runner remain.
- CI evaluation uses fake test backends only.
- **No active synthesis model/backend is selected. Real TTS, ASSET-007 listening and offline model inference are unavailable.**
- The former IndicF5 model, setup/download workflow, Windows synthesis GUI and candidate-specific launcher were retired by DEC-011.

## Run the dependency-free tests

From `prototype/python`:

~~~powershell
python --version
python -m compileall -q chitra_tts tests
python -m unittest discover -s tests -v
~~~

Use Python 3.10 or newer. The supported CI matrix checks Python 3.10 and 3.12. These tests do not download a model, do not call a hosted TTS service and do not produce a real voice sample.

## Optional local reference preparation
Use `docs/WINDOWS_TESTER_QUICKSTART.md` only for the standalone FFmpeg-based private reference conversion helper. Keep the original recording, prepared WAV and exact transcript local.

## Evaluation runner
The generic `run_hindi_evaluation(voice)` function accepts an injected VoiceKit-compatible backend. CI passes fake backends to verify corpus validation, local report writing and failure handling. Do not interpret these tests as real speech generation, Hindi pronunciation quality or ASSET-007 similarity.

## Future inference gate
Do not download or run a model until a separate candidate decision is approved and the implementation, licences, exact source revision, local runtime and rights gates are recorded. The future runbook must then specify exact commands, environment, output checks, offline verification and listening acceptance. Do not reuse the retired candidate-specific steps.

## Private dataset preparation

From `prototype/python`, with Python 3.10+ and a user-installed FFmpeg:

~~~powershell
python scripts/prepare_private_voice_dataset.py --segments-manifest "C:\\path\\to\\segments_manifest.json" --master-wav "C:\\path\\to\\cleaned_master.wav" --output-dir "private_voice\\asset007_dataset_<session>"
python -m unittest discover -s tests -p test_private_dataset.py -v
~~~

The output directory must be new and should remain under the ignored `private_voice/` folder. Transcript JSON is optional and private; an entry is used only when `verified: true`. The helper does not run ASR or training. VAD clips remain unsplit and unannotated until human review. See `docs/VOICE/PRIVATE_DATASET_PREPARATION.md`.

## Prosody metadata tests

The dependency-free suite includes test_prosody.py. Run the same full suite using the commands above. The 12 prosody tests verify settings bounds, exact text preservation, punctuation-based intonation, pause planning/scaling, per-segment emotion metadata, optional breath-placement markers and Windows CRLF versus paragraph boundaries. These tests do not generate audio and do not prove audible naturalness, actual pause insertion, breathing, speaker similarity or model compatibility.
