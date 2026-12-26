# Changelog

## 2026-12-26 — Initial MARK 38 CHITRA bootstrap
- Created the independent CHITRA TTS MODEL repository baseline.
- Carried forward the complete eight-file MARK 37 JARVIS Hindi/offline TTS research pack as a source snapshot.
- Added project plan, architecture, requirement register, roadmap, decisions, model/asset/dependency registries, project tree and append-only logs.
- Ported the TTS-specific IndicF5 Python adapter, provider contract, fail-closed facade, private-demo helpers, Windows setup/download/reference preparation scripts and dependency-free tests into the CHITRA namespace.
- Added Python CI workflow.
- No private media, reference transcript, key, model weights, generated audio or Android app code was added.
- No new CHITRA model training/fine-tuning or real synthesis was performed as part of this bootstrap.

- Added the original JARVIS language-neutral provider contract as an additional source snapshot.
- Recorded successful CI evidence for the 24-test Python suite on both Python 3.10 and 3.12.


## 2026-12-26 — Basic ASSET-007 Windows test GUI
- Added a minimal Tkinter GUI that accepts new Devanagari Hindi text, uses the selected ASSET-007 reference, requires the exact reference transcript and explicit speaker/model-term acknowledgements, and writes a local WAV.
- Reused the existing fail-closed IndicF5 backend and VoiceKit; there is no alternate speaker or system-TTS fallback.
- Added local reference preparation limited to trimming, mono 24 kHz PCM conversion and short trailing silence; no EQ, pitch shift or denoise is applied.
- Added a Windows PowerShell launcher and six reference-helper tests.
- The user's original OGG and derived private WAV are included only in a separate personal test ZIP; no private media or transcript is committed to GitHub.
- Actual model setup/download, first inference and owner listening/voice-match approval remain pending.
