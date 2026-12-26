# CHITRA — Local Reference-Audio Preparation

**Status:** The former IndicF5 Windows synthesis tester, model setup/download workflow and root-level setup/start entrypoints have been retired by owner decision DEC-011. This guide covers only the independent reference-audio preparation utility. It does not generate speech.

## Prerequisites
- Windows PowerShell.
- A trusted local FFmpeg build available as `ffmpeg` on PATH.
- A source recording that you are allowed to process. Keep it private.

## Prepare a private working copy

From the repository root, run:

~~~powershell
.\prototype\python\scripts\prepare_reference_audio.ps1 -Source "C:\path\to\your-recording.ogg" -Output "C:\private\ASSET-007-reference.wav"
~~~

The helper creates a separate mono 24 kHz PCM WAV. It does not overwrite the source. It refuses to overwrite an existing output path.

Keep both the original and prepared working copy in private local storage. Do not place them in Git, upload them to an AI service, or share the exact transcript in a public issue.

## Important limitation
Preparing a reference clip is not model training, fine-tuning, voice cloning or synthesis. CHITRA currently has no active model candidate or synthesis backend, so there is no supported Generate workflow. Do not run old IndicF5 setup/download instructions or restore the removed tester scripts.
