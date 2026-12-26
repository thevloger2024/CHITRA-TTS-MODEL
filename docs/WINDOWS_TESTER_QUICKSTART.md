# 🧪 CHITRA Windows Tester — Quick Start

This guide starts the existing local tester. It does not install a different voice or call a hosted TTS service.

## 🗺️ The flow

```mermaid
flowchart TD
  A["📦 Extract CHITRA tester folder"] --> B["🛠️ Run SETUP-CHITRA-TEST.ps1"]
  B --> C["⬇️ One-time pinned model download"]
  C --> D["🎛️ Run START-CHITRA-TEST.ps1"]
  D --> E["🎙️ Browse / Prepare / Listen to private reference"]
  E --> F["✍️ Enter exact reference transcript"]
  F --> G["📝 Enter Hindi sample paragraph"]
  G --> H["🎧 Generate and listen to local WAV"]
```

## 1. 🛠️ First-time setup

The setup requires Windows PowerShell, Git for Windows, the Python Launcher (`py.exe`), Python 3.10 x64, FFmpeg and FFprobe, plus at least 8 GiB free disk space. Existing Python versions can stay installed.

Check the prerequisites:

~~~powershell
py -3.10 --version
git --version
~~~

If Python 3.10 is missing, install it side-by-side; do not uninstall or replace Python 3.12/3.13.

Open PowerShell in the extracted project folder and run:

```powershell
.\SETUP-CHITRA-TEST.ps1
```

The root setup entrypoint calls the repository's pinned setup and model-download scripts in order. It creates an isolated Python 3.10 virtual environment; it does not replace system Python. The pinned public model download is about 1.4 GB. Internet is needed only for this one-time dependency/model acquisition.

Do not run as Administrator. Do not disable SmartScreen, App Control, antivirus, or organizational policy. If Windows says a script or app was blocked by an administrator, stop and ask the device administrator to review/allow the reviewed project; do not try to bypass the control.

## 2. 🎛️ Open the tester

After setup completes, run:

```powershell
.\START-CHITRA-TEST.ps1
```

The GUI now opens even when the model or prepared WAV is not present, so its status and reference-preparation controls remain accessible. Generation itself remains unavailable until all required local files and acknowledgements are present.

## 3. 🎙️ Prepare the private reference

1. Press **Browse** and select the private ASSET-007 recording.
2. Choose a clean 8–12 second section and press **Prepare & Listen**.
3. Listen to the prepared clip.
4. Enter the exact words spoken in that clip into **Reference transcript**. Do not guess or use the new generated paragraph as the reference transcript.

The reference audio, transcript, and generated WAV stay in the private local folder. Never put them in public GitHub or Hugging Face.

## 4. 📝 Generate a first Hindi sample

The GUI has a short Hindi sample paragraph prefilled. You may replace it with another Devanagari Hindi paragraph. Confirm that you have the required speaker permission and have reviewed the model terms, then press **Generate ASSET-007 WAV**.

The result is a candidate inference sample—not proof of voice similarity or final CHITRA quality. Listen and evaluate identity, clarity, pronunciation, pacing and naturalness separately.

## 5. 🧪 Run the full Hindi test

After the reference transcript, permission and terms are ready, use **Run 12-case Hindi evaluation**. The app saves each WAV and `evaluation_report.json` below `prototype/python/output/hindi-evaluation/<run-id>/`. `pass_file_checks` means only that a WAV passed file-format diagnostics; it does not mean the generated speech is correct or sounds like ASSET-007.

Copy `docs/TESTING_LISTENING_REVIEW_TEMPLATE.md` to `prototype/python/output/` before recording private listening notes. Do not commit your filled scorecard or any WAV to public GitHub.

For the full step-by-step process and acceptance gates, see [TESTING_RUNBOOK.md](TESTING_RUNBOOK.md).

## Current limitation

The repository has not yet recorded a successful real IndicF5 inference or ASSET-007 listening approval. Unit/CI tests validate code contracts and helpers only. A failed setup or missing transcript keeps the project BLOCKED; it must not trigger a system-voice fallback.
