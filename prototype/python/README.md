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

## Offline verification
After model installation, disable networking and run the inference path. The model must load from local storage only. Record the network-denial method, model hash, environment, command, output metadata and result in the testing history. A model download is not a hosted TTS API call; synthesis itself must make no network request.

## Local paths
- models/IndicF5/ — downloaded model files; ignored by Git.
- private_voice/ — private reference material; ignored by Git.
- output/ — generated WAVs; ignored by Git.
