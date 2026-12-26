# CHITRA — Current Project Status

**Project:** MARK 39 — CHITRA TTS MODEL  
**Audit date:** 2026-12-26  
**Latest main commit:** 65f07f0ba034fe9cf81f3a2c11b146874790b422

## What is actually complete

| Area | Verified result | Boundary |
|---|---|---|
| Project identity | MARK 39 CHITRA TTS; MARK 38 belongs to VAANI S2S | Separate repositories and histories |
| Python package | Main CI repair for two Rasa integrity assertions committed | Run #90 passed 139 tests on Python 3.10 and 139 on Python 3.12 before merge; run #91 is validating the merged repair |
| Hindi frontend | Hindi-only normalization, supported numbers/dates/times/currency, punctuation and strict Devanagari input checks | Text/IPA processing only |
| Hindi pronunciation | Curated Hindi word lexicon and conservative grapheme fallback | Partial; schwa, lexicon and native-speaker review remain |
| VoiceKit/inference | Fail-closed provider, request, WAV, streaming, lifecycle and metrics contracts | Fake provider tests only; no real backend |
| Natural voice features | Rate, pitch, loudness/emotion settings and pause/intonation/breath metadata | Metadata only; no audible effects verified |
| Audio processing | Local reference preparation, WAV diagnostics and private VAD-segment helper | Technical checks only |
| R5 private intake | ZIP integrity PASS; all 23 listed file checksums PASS; cleaned master and four segments pass technical format checks | Private Library only; no data added to Git |
| R5 transcript work | Four phrases marked reviewed at phrase level | 101 word times are estimates, not forced alignment |
| R5 permission | Consent record says user-attested permission was recorded | Not independent verification or a blanket distribution licence |
| Dataset status | 34.29 seconds of VAD speech from one source session | All train/validation/test splits excluded; not training-ready |
| First training path | DEC-019 selects local VITS from random initialization for Hindi-female-neutral baseline | Rasa import gated; no import/training/checkpoint |
| Local inference adapter | Local Coqui VITS 0.22.0 provider and Hindi WAV CLI merged | Software source and fake-provider contracts only; no loaded ASSET-007 checkpoint or real voice output |
| New integrity gate | Pinned Rasa provenance/licence/filter/split/text/path/WAV/hash validator added and fixture-tested | Does not import or validate the real gated corpus until owner access is accepted |
| Host preflight | Read-only host inventory tool and tests exist | Owner's PC/GPU/driver/RAM/storage not inspected |
| Android design | Kotlin + Jetpack Compose and Liquid Glass documented | No Android source, APK or device inference |

## Dataset and alignment

The newest private R5 manifest records one source recording and four VAD windows: 7.89, 3.24, 9.72 and 13.44 seconds, totaling 34.29 seconds of speech-window audio. All four phrase-level reviews are recorded. The 101-word time index is duration-weighted and marked estimated/not-for-training; no exact word-boundary accuracy is claimed. All dataset splits remain excluded pending permission and word-level QA.

The cleaned 24 kHz mono PCM-16 master is 36.614 seconds, peak -1.15 dBFS, with zero full-scale samples. The four VAD WAVs are mono 24 kHz PCM-16 and have no full-scale samples. The original source master has full-scale peaks. These are technical file checks, not transcript, identity or quality acceptance.

Permission is marked user-attested only; identity and rights are not independently verified.

## Training status

- VITS training recipe is selected; trainer and importer scripts exist.
- The new validator checks exact Rasa repository/config/revision/licence/filter summary, complete import marker, held-out test exclusion, split files, metadata/manifest equality, Devanagari text, path safety, WAV format/duration and per-file SHA-256 before model initialization.
- CI validation uses temporary fake WAV fixtures. It does not contain Rasa audio or ASSET-007 audio.
- Real import remains gated until the owner accepts Rasa conditions in their own Hugging Face account and sets HF_TOKEN locally. Do not send the token in chat.
- No Rasa audio imported, no VITS training run, no checkpoint and no inference.

## Remaining blocked work

1. Owner accepts gated Rasa dataset conditions and authenticates locally.
2. Import and validate the full female-neutral Hindi Rasa corpus; verify split counts and provenance.
3. Complete ASSET-007 word-level transcript alignment and record more clean sessions; the current one-session pilot is too short for training/adaptation.
4. Re-review speaker rights for the precise training/adaptation use.
5. Capture actual owner-PC hardware/OS/driver/storage and then pin compatible training dependencies.
6. Run VITS training and produce checkpoint, training logs and held-out metrics.
7. Supply an approved ASSET-007 checkpoint/permission pack, load it through the local adapter and generate a genuine Hindi WAV.
8. Conduct human listening for pronunciation, naturalness, prosody and target-speaker similarity separately.
9. Build Android only after desktop acceptance; then verify the complete model graph, APK, airplane-mode inference and POCO M6 5G.
10. Keep release blocked until licence, privacy, security, reproducibility and owner approvals pass.

## R5 archive disposition

The private R5 TTS execution pack contains historical WAV gates, a 55-case text suite, preflight and Maya/Mithi smoke scripts. It is retained as historical material only: Mithi is not ASSET-007 and Maya is not an adopted CHITRA backend. No smoke test or model download was run. See RESEARCH/ASSET007_TTS_EXECUTION_R5_DISPOSITION.md.

## Separation from MARK 38

CHITRA is MARK 39 and VAANI is MARK 38. Current repository trees show no CHITRA code import/runtime dependency in VAANI and no identical tracked Git blobs. The VAANI speech-generation subsystem is maintained inside MARK 38 and is not supplied by CHITRA.


## Local backend status after PR #25 / PR #33 / PR #34 — 2026-12-26

The local Coqui TTS 0.22.0 VITS adapter and offline Hindi WAV CLI are now merged into main. The adapter checks the ASSET-007 identity, hi-IN Devanagari character-input config, local permission declaration and model-file SHA-256 manifest before loading. It has no hosted API, model downloader or alternate-speaker fallback.

This completes the backend software layer only. The active synthesis runtime remains **NONE** because no trained ASSET-007 checkpoint, completed local permission-evidence pack or installed compatible Coqui/PyTorch runtime was supplied. The Rasa female-neutral baseline remains a different speaker and may not be represented as ASSET-007. The private pilot is still four VAD segments / 34.29 seconds from one session with unverified word-level alignment; it is not suitable for target-voice training. No real CHITRA WAV or speaker-similarity result is claimed.

GitHub Actions run #115 passed Python 3.10 and 3.12 compile plus 162/162 dependency-free contract tests. Backend adapter tests use an injected fake synthesizer; they do not load the real Coqui runtime or neural checkpoint. The next blocked gates are verified ASSET-007 audio/transcripts/rights, training, checkpoint creation, real local WAV generation and human listening review.


### Latest verification update

After local VITS model-pack/manifest hardening on main commit `43355f65ac7599f9344353ea2009ab2893e6c93c`, GitHub Actions run #119 passed compile and all 168 dependency-free contract tests on Python 3.10 and 3.12. The result is source/contract verification only. It does not change the active synthesis runtime state: no trained ASSET-007 checkpoint or real CHITRA speech output exists.
