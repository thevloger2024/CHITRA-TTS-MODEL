# CHITRA Python Contracts and Local Utilities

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
- `evaluation/hindi_baseline_corpus.json`: text-only 12-case Hindi evaluation inputs.

## Tests

From this directory, use Python 3.10 or newer:

~~~powershell
python -m compileall -q chitra_tts tests
python -m unittest discover -s tests -v
~~~

The GitHub Actions workflow checks Python 3.10 and 3.12. The tests do not download a model or call a hosted speech service. Fake-backend evaluation tests verify contract and report handling only; they are not real speech-generation tests.

## Reference audio utility

A private reference clip may be prepared locally with FFmpeg:

~~~powershell
.\scripts\prepare_reference_audio.ps1 -Source "C:\path\to\recording.ogg" -Output "C:\private\ASSET-007-reference.wav"
~~~

The helper does not overwrite the source or an existing output. Keep the source, prepared WAV and exact transcript private and out of Git.

## Future backend boundary

No provider implementation is currently bundled. A future backend must be separately approved, implement the VoiceBackend contract, enforce ASSET-007 identity and permission, report offline-only behavior, validate model/source provenance and pass actual offline inference/listening gates. Do not restore IndicF5 or automatically substitute another model.

## Private voice dataset preparation

`chitra_tts/private_dataset.py` and `scripts/prepare_private_voice_dataset.py` prepare local VAD segments as mono 24 kHz PCM-16 clips, create a JSONL manifest and write an empty transcript template. Only entries marked `verified: true` in a local transcript JSON file are included as text. The output folder should be under the ignored `private_voice/` directory. This helper performs no ASR, training, adaptation, embedding generation or synthesis. See `docs/VOICE/PRIVATE_DATASET_PREPARATION.md`.
## Hindi-only language frontend

The local, dependency-free frontend currently supports **Hindi (India) in Devanagari script only**:

    from chitra_tts.language import LanguageFrontend
    result = LanguageFrontend().process("नमस्ते! आज 26 दिसंबर 2026 है।", "hi-IN")
    print(result.normalized.normalized_text)
    print(result.phonemes.ipa_text)
    print(result.phonemes.unsupported_tokens)

Run its regression suite from this directory:

    python -m compileall -q chitra_tts tests
    python -m unittest discover -s tests -v

The frontend prepares text and IPA metadata only. It does not call a model, create audio, or change VoiceKit. Hindi G2P is a starter rule set; English IPA is available only for its explicit starter lexicon plus locally registered overrides. See ../../docs/LANGUAGE_FRONTEND.md for limitations and acceptance gates.

The frontend prepares normalized Hindi text and diagnostic IPA metadata only. It does not call a model, create audio, or change VoiceKit. Hindi G2P remains partial: common words use lexical overrides, uncovered words use conservative grapheme rules, and native-speaker pronunciation review is still required. Latin-script tokens inside Hindi text are reported as unsupported rather than guessed.

Romanized Hindi, Hinglish, English, Marathi, Bengali and Tamil are intentionally deferred. No partial English or multilingual pack is advertised as supported.
See ../../docs/LANGUAGE_FRONTEND.md for scope, limitations and acceptance gates.

## Language frontend v2
The dependency-free frontend adds cautious Romanized-Hindi conversion, an English starter dictionary/number route, and partial Marathi/Bengali/Tamil script-to-IPA packs. These are experimental text/IPA preparation capabilities, not full language coverage or speech synthesis. Unknown and ambiguous tokens are surfaced rather than silently guessed. See `../../docs/LANGUAGE_FRONTEND.md`.

## Training host preflight
Run a read-only host inventory from this directory:

~~~powershell
python -m chitra_tts.training_preflight --workspace .
python -m chitra_tts.training_preflight --workspace . --json
~~~

The optional `requirements-training-tools.txt` profile belongs in a separate virtual environment. It does not install PyTorch, TorchAudio, a TTS model, or a provider. Training remains blocked until candidate, rights, data and actual hardware gates pass. See `../../docs/TRAINING_INFRASTRUCTURE.md`.

## Natural voice / prosody foundation

`VoiceRequest` retains its existing rate and pitch controls and also accepts validated `ProsodySettings`. Use `VoiceKit().plan_prosody(request)` to inspect exact-text-preserving sentence segments, punctuation-based intonation, pause timings and optional breath markers without a backend. This method creates metadata only; it does not generate audio. See `../../docs/NATURAL_VOICE_FEATURES.md` for limits and remaining model/listening gates.

## Hindi-female VITS training (DEC-014)

The optional first training path is Hindi-only, female and neutral. See prototype/python/training/README.md. The importer requires gated AI4Bharat Rasa access accepted by the owner and a local HF_TOKEN; it filters female-neutral Hindi, pins the source revision and stores all media outside Git. The trainer initializes VITS from random weights and refuses partial imports. It does not enable VoiceKit inference.

Rasa's studio speaker is not ASSET-007. A later ASSET-007 adaptation requires substantially more clean same-speaker recordings with exact verified transcripts.
## Model-neutral inference orchestration

`chitra_tts/inference.py` adds `InferenceEngine`, `InferenceRequest` and two explicit output modes:

- `InferenceMode.COMPLETE`: returns one structurally validated PCM-16 WAV with synthesis time, audio duration and real-time-factor metrics.
- `InferenceMode.LOW_LATENCY_STREAM`: yields ordered raw PCM-16LE chunks from a provider that explicitly implements streaming. The first chunk reports elapsed time from request start. Chunk size, sequence, frame alignment and format consistency are checked.

A provider must be injected; the module does not choose or download a model. Before use, the existing ASSET-007/offline/rights checks and a local runtime attestation are required. The provider adapter must pin its model revision and actually verify its local artifact files before reporting the manifest SHA-256 as verified. No network-dependent runtime is accepted. Streaming is opt-in and does not fall back to complete generation after a stream failure.

This is an orchestration interface, **not an active TTS backend**. Test doubles in `tests/test_inference_engine.py` do not generate speech. No real local model, generated WAV, streaming provider or latency result is currently available; M2 model approval and M3 real inference remain BLOCKED.


## VITS training environment

The VITS recipe is pinned to Coqui TTS 0.22.0 and must run in a separate Python 3.10 or 3.11 environment. The existing Python 3.12 `.venv-training` is for contracts and preparation utilities; it is not the VITS environment. See `training/README.md` for the CPU/CUDA distinction, gated dataset import and training gates. CPU training is unbenchmarked and requires the trainer's explicit `--allow-cpu` flag. No real training or speech synthesis has been run.
