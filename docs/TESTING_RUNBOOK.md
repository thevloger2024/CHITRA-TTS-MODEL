# CHITRA TTS — Owner Testing Runbook

Snapshot: 2026-12-26  
Target: Windows desktop, local CPU inference, Hindi (hi-IN), ASSET-007 private reference.

## What is ready to test

- 44 dependency-free automated tests pass on Python 3.10 and 3.12.
- Windows GUI for selecting/preparing a private speaker reference and generating one Hindi WAV.
- File-level diagnostics for generated 24 kHz mono PCM_16 WAVs.
- A local 12-case Hindi evaluation runner that generates one WAV per frozen corpus item and a private JSON report.
- No alternate speaker or Windows/System TTS fallback.

This is a candidate-model listening test, not a completed or custom-trained CHITRA release.

## A. Get the latest project

Use the current `main` branch ZIP after PR #4 is merged. Do not use the older personal archive if it predates the root setup/start scripts and offline evaluation runner.

Keep the extracted project folder outside OneDrive-synced folders where possible. The model weights are downloaded separately and are not included in GitHub.

## B. One-time Windows setup

Before starting, confirm that the Python Launcher can find Python 3.10 x64 and that Git is available:

~~~powershell
py -3.10 --version
git --version
~~~

The first command must report Python 3.10.x; the second must print a Git version. The project setup also checks that Python is 64-bit, FFmpeg and FFprobe are in PATH, and at least 8 GiB is free on the project drive. If Python 3.10 is missing, install Python 3.10 x64 alongside existing versions—do not remove or replace Python 3.12/3.13. If Git or FFmpeg is missing, install the required tool normally. Do not disable device security controls to install or run anything.

Open PowerShell in the extracted project root and run:

~~~powershell
.\SETUP-CHITRA-TEST.ps1
~~~

This creates an isolated Python 3.10 environment and downloads the pinned IndicF5 model files. It does not uninstall or replace another Python installation. A working internet connection is needed for one-time package/model acquisition.

The primary `model.safetensors` file is about 1.31 GiB. After download, CHITRA checks the exact expected file size, writes a local ignored SHA-256 manifest for the model config/code/weights, and verifies the recorded hashes before model loading. These hashes protect the local copy against later changes; they are not a publisher-signed upstream attestation.

### If model access is denied

Open the official model card, review its current conditions, and follow the local Hugging Face CLI login prompt only if the model itself requires your account to accept access. Never paste an access token into ChatGPT, GitHub files, or a public issue. The repository's current model metadata reports automatic gating, so access may still need to be confirmed on the Windows machine.

### If Windows security blocks a file

Stop. Do not disable SmartScreen, App Control, antivirus or execution policy, and do not run as Administrator. Have the device administrator review the project and approve it through the normal channel.

## C. Open the local tester

After setup succeeds, run:

~~~powershell
.\START-CHITRA-TEST.ps1
~~~

The GUI opens and shows whether the model files are present.

## D. Prepare the ASSET-007 reference correctly

1. Press **Browse** and select your private original recording.
2. Select a clean 8–12 second section using the start and duration fields.
3. Press **Prepare & Listen** and listen to the resulting clip.
4. Type the **exact words spoken in that prepared clip** into Reference transcript. Do not guess. Do not paste the new test paragraph as the reference transcript.
5. Confirm that the voice is yours or that you have explicit permission for this exact use, and that you have reviewed the current IndicF5 terms.

The reference clip and transcript stay on your PC. They are not needed in the Git repository or Hugging Face.

## E. Test 1 — One Hindi paragraph

The GUI has a starter paragraph prefilled. You can replace it with this neutral test text:

> नमस्कार! यह CHITRA का हिंदी टेक्स्ट-टू-स्पीच परीक्षण है। इस परीक्षण में हम शब्दों की स्पष्टता, सही उच्चारण, स्वाभाविक गति और वाक्यों के बीच उचित विराम को जाँचेंगे। हमारा उद्देश्य है कि आवाज़ स्पष्ट और सहज लगे तथा चुनी गई ASSET-007 reference voice के अनुरूप बनी रहे।

Press **Generate ASSET-007 WAV**.

Expected local file:

`prototype/python/output/CHITRA-ASSET-007-basic-test.wav`

Then press **Play generated WAV** and **Analyze generated WAV**.

The diagnostics check file format, duration, signal level, clipping, near-silence and DC offset. A clean file does not prove correct pronunciation, naturalness or target-speaker similarity; those require listening.

## F. Test 2 — Full 12-case Hindi evaluation

With the same reference and acknowledgements filled in, press **Run 12-case Hindi evaluation**.

The app generates all 12 frozen Hindi corpus cases. It writes:

- One WAV for every case.
- `evaluation_report.json` with file-level diagnostics and per-case completion/error status.

The run directory is under:

`prototype/python/output/hindi-evaluation/<run-id>/`

All generated WAVs and report files are local and ignored by Git. The evaluation button never sends voice data or synthesis requests to a hosted TTS service.

A `pass_file_checks` item means only that generation produced a file accepted by the current WAV format checks. It does **not** mean the Hindi speech sounds correct or resembles ASSET-007.

## G. Human listening review

Copy `docs/TESTING_LISTENING_REVIEW_TEMPLATE.md` to a local file under `prototype/python/output/` before adding notes.

For each of the 12 case IDs, listen and record separately:

- Intelligibility: could you hear every intended word correctly?
- Pronunciation: were conjuncts, nukta words, nasalization, numerals and borrowed words spoken correctly?
- Naturalness: were rhythm, pauses, pitch and emphasis comfortable?
- ASSET-007 identity: does the generated voice sound recognizably like the permitted target reference, consistently across cases?
- Artifacts: any clipping, long silence, repeated/missing words or abrupt stop?

Mark the candidate **NOT ACCEPTED** when the target identity does not match or important Hindi words are wrong. Do not quietly replace it with a different speaker.

Keep your completed listening notes private. Never commit private source voice, exact private transcript, generated WAVs, embeddings or listening notes to this public repository.

## H. What this test does not complete

Even if the 12 files generate successfully, these later gates remain separate:

- A repeatable offline cold-start test with OS networking disabled.
- Pronunciation front-end (normalization, number expansion, lexicon/G2P) regression coverage.
- Long-text/chunk-boundary, cancellation, crash-recovery and soak tests.
- Resource/latency/memory measurement on target Windows hardware.
- Android conversion/runtime/device tests.
- Permission-cleared speaker adaptation/training, only if baseline evidence justifies it.
- Licensing, provenance, security and owner approval before a CHITRA model release.

Do not publish IndicF5 upstream weights under a CHITRA-trained label. No custom CHITRA model has been trained yet.
