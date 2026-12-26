# CHITRA Python Prototype

This directory contains an early local IndicF5 adapter and provider contract carried forward from MARK37 JARVIS. It is a desktop prototype, not a trained CHITRA model.

## Truthful current scope
- Hindi-only first candidate path.
- Model: upstream AI4Bharat IndicF5, pinned in the setup/download scripts.
- Reference input: local 24 kHz mono WAV plus the exact transcript spoken in that reference.
- Inference loading: local model directory with local_files_only and offline environment flags.
- No hosted TTS request or automatic alternate-voice fallback.
- No fine-tuning, new checkpoint, English/Hinglish quality claim, Android runtime or target-device result.

## Run contract tests
From this directory:

~~~powershell
python -m compileall -q chitra_tts examples tests
$env:PYTHONPATH = (Get-Location).Path
python -m unittest discover -s tests -v
~~~

The tests use fake backends and temporary placeholder assets. They verify contracts and guards only; they do not synthesize speech or prove speaker similarity.

## Windows local prototype setup
1. Review the AI4Bharat IndicF5 model card and current terms: https://huggingface.co/ai4bharat/IndicF5
2. Confirm permission/provenance requirements in ../../docs/VOICE/ASSET-007_STATUS_RECONCILIATION.md before using any voice reference.
3. Install Python 3.10 x64 in an isolated environment. Existing Python installations should not be removed or globally upgraded.
4. Run scripts/setup_indicf5_windows.ps1.
5. Run scripts/download_indicf5_model.ps1 to fetch pinned model artifacts once. Weights remain outside Git.
6. Prepare a local private reference WAV with scripts/prepare_reference_audio.ps1.
7. Run scripts/run_chitra_tts.ps1 or examples/run_indicf5_local.py with the exact private reference transcript and explicit permission/model-terms acknowledgements.

The actual model download and first inference have not been completed in this work session. The Windows downloader checks the pinned revision's expected weight size, creates a local SHA-256 manifest for `config.json`, `model.py` and `model.safetensors`, and verifies the files before inference. The manifest stays inside the ignored model directory. Keep reference audio, exact transcript, credentials and output WAV private. Never commit them.

## Root-level Windows entrypoints

When using the repository or a complete tester bundle, run `SETUP-CHITRA-TEST.ps1` from the project root for the isolated environment and one-time model download. After it succeeds, run `START-CHITRA-TEST.ps1`. The inner tester launcher requires only the isolated Python executable and GUI source; it no longer blocks the GUI when the model or prepared reference WAV is missing. The GUI itself reports missing prerequisites and keeps Generate unavailable until they are present.

If Windows security policy blocks a script, do not disable or bypass the policy. Ask the device administrator to review the script and approve it through the normal device-management process.

## Basic Windows test GUI

A minimal GUI is available for the first owner listening test:

1. Run `scripts/setup_indicf5_windows.ps1` and then `scripts/download_indicf5_model.ps1` once.
2. Keep the source recording and exact transcript inside the private local `private_voice/` folder (never in Git). Prepare a short 3–14 second mono 24 kHz WAV reference clip; a helper exists at `reference_audio.py`.
3. From this directory, run `scripts/run_chitra_tts_tester.ps1`.
4. Listen to the prepared prompt, enter the **exact words spoken in that prompt**, enter new Devanagari Hindi text, confirm permitted use/model terms, then press Generate.
5. The generated WAV is saved to `output/CHITRA-ASSET-007-basic-test.wav`.

The GUI uses the existing `IndicF5Backend` and `VoiceKit`; it does not substitute another voice. The first setup needs a one-time model download. The GUI has not yet completed an actual synthesis run; a successful file write and a good ASSET-007 voice match remain unverified.

## Reference integrity and model integrity

The GUI binds the prepared reference clip to the selected source recording and crop using the source's resolved path, size, modification time, SHA-256, start offset and duration. Changing the source or crop clears the previous transcript; both generation actions require a freshly prepared clip and matching fingerprint.

The pinned model downloader checks the official weight file size and saves a local SHA-256 manifest. The backend verifies those hashes immediately before model loading and fails closed if the model files differ. The manifest does not claim publisher-signed provenance; it records the bytes acquired by the local setup process.

## Generated WAV diagnostics and Hindi evaluation corpus

The GUI includes **Analyze generated WAV**. It checks that the output is 24 kHz, mono, uncompressed 16-bit PCM and reports duration, peak/RMS level, clipping, near-silence and DC offset. These checks detect file-level issues only; they do not score pronunciation, intelligibility, naturalness or ASSET-007 speaker similarity.

A frozen 12-case Hindi text-only corpus is stored at `evaluation/hindi_baseline_corpus.json` for future repeatable listening and regression tests. It contains no voice recordings or generated WAVs and has not yet been run through a real model.

## Offline verification
After model installation, disable networking and run the inference path. The model must load from local storage only. Record the network-denial method, model hash, environment, command, output metadata and result in the testing history. A model download is not a hosted TTS API call; synthesis itself must make no network request.

## Local paths
- models/IndicF5/ — downloaded model files; ignored by Git.
- private_voice/ — private reference material; ignored by Git.
- output/ — generated WAVs; ignored by Git.
