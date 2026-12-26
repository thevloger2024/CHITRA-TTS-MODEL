# CHITRA Python Contracts and Local Utilities

The Python package currently contains model-independent contracts and reusable local utilities. **There is no active synthesis backend or model candidate.** The former IndicF5 implementation and its model-specific setup/download/Windows GUI workflows were removed by owner decision DEC-011.

## Contents
- `chitra_tts/contracts.py`: dependency-free request, audio, status and backend protocol types.
- `chitra_tts/kit.py`: fail-closed VoiceKit facade. With no injected backend it reports unavailable; it never chooses a fallback.
- `chitra_tts/local_io.py`: exact reference-transcript input helper and atomic local WAV writer.
- `chitra_tts/audio_diagnostics.py`: objective WAV format/signal checks; it does not score pronunciation or speaker similarity.
- `chitra_tts/evaluation.py`: generic Hindi corpus runner that accepts an injected VoiceKit-compatible backend. Current tests use fake backends only.
- `reference_audio.py`: local source/crop fingerprinting and reference-audio preparation helpers.
- `scripts/prepare_reference_audio.ps1`: optional FFmpeg local conversion helper.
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

## Language frontend foundation

The optional language frontend is model-independent and dependency-free:

    from chitra_tts.language import LanguageFrontend
    result = LanguageFrontend().process("नमस्ते! आज 26 दिसंबर 2026 है।", "hi-IN")
    print(result.normalized.normalized_text)
    print(result.phonemes.ipa_text)
    print(result.phonemes.unsupported_tokens)

Run its regression suite with the existing command:

    PYTHONPATH=. python -m unittest discover -s tests -v

The frontend prepares text and IPA metadata only. It does not call a model, create audio, or change VoiceKit. Hindi G2P is a starter rule set; English IPA is available only for its explicit starter lexicon plus locally registered overrides. See ../../docs/LANGUAGE_FRONTEND.md for limitations and acceptance gates.

## Training host preflight

Run the read-only host inventory from this directory:

~~~powershell
python -m chitra_tts.training_preflight --workspace .
python -m chitra_tts.training_preflight --workspace . --json
python -m chitra_tts.training_preflight --workspace . --require-cuda
~~~

The probe reports Python, CPU, RAM, workspace free storage, NVIDIA driver/GPU visibility and the installed PyTorch/CUDA status. It does not install anything, download a model, inspect private voice files or start training. A failed CUDA check is expected on a CPU-only host and is not evidence that model training is ready.

Optional candidate-neutral preparation tools live in requirements-training-tools.txt. Signal-processing extras are separate in requirements-training-audio.txt, and local metrics extras are in requirements-training-monitoring.txt. Install only into the isolated training venv. PyTorch, TorchAudio and CUDA wheels must be selected after a future model/runtime decision and a hardware/driver check. See ../../docs/TRAINING_INFRASTRUCTURE.md. The base pyproject remains dependency-free.
