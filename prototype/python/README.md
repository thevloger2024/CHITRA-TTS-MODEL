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

The actual model download and first inference have not been completed by this repository bootstrap. Keep reference audio, exact transcript, credentials and output WAV private. Never commit them.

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

## Basic Windows test GUI

A minimal GUI is available for the first owner listening test:

1. Run `scripts/setup_indicf5_windows.ps1` and then `scripts/download_indicf5_model.ps1` once.
2. Keep the source recording and exact transcript inside the private local `private_voice/` folder (never in Git). Prepare a short 3–14 second mono 24 kHz WAV reference clip; a helper exists at `reference_audio.py`.
3. From this directory, run `scripts/run_chitra_tts_tester.ps1`.
4. Listen to the prepared prompt, enter the **exact words spoken in that prompt**, enter new Devanagari Hindi text, confirm permitted use/model terms, then press Generate.
5. The generated WAV is saved to `output/CHITRA-ASSET-007-basic-test.wav`.

The GUI uses the existing `IndicF5Backend` and `VoiceKit`; it does not substitute another voice. The first setup needs a one-time model download. The GUI has not yet completed an actual synthesis run; a successful file write and a good ASSET-007 voice match remain unverified.

## Offline verification
After model installation, disable networking and run the inference path. The model must load from local storage only. Record the network-denial method, model hash, environment, command, output metadata and result in the testing history. A model download is not a hosted TTS API call; synthesis itself must make no network request.

## Local paths
- models/IndicF5/ — downloaded model files; ignored by Git.
- private_voice/ — private reference material; ignored by Git.
- output/ — generated WAVs; ignored by Git.
