# CHITRA — Current Project Status

**Project:** MARK 39 — CHITRA TTS MODEL  
**Audit date:** 2026-12-26  


## Latest authoritative snapshot — after PR #75 (2026-12-26)

- **Current main:** `172fe13ea4c3af66037801ce1a0066ba18de3691` (PR #75 documentation-only merge).
- **Latest source CI:** GitHub Actions [run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755), testing source commit `66f3126f98bfef346f8310c0d40fbbf12894285f`: Python 3.10 **216/216 PASS**; Python 3.12 **216/216 PASS**; editable package installation and compile passed. No separate CI was triggered for the documentation-only PR #75.
- **Hindi normalization — CHI-080:** PR #63 added INR rupees/paise, precision-preserving decimals, leading-zero identifier pronunciation and natural zero-padded date/time wording.
- **Negative INR correction — CHI-081:** PR #72 fixed duplicate negative-marker output for INR values with more than two fractional digits. Tests cover `₹-1.234` and `₹-0.005`, preserving all decimal digits with one negative marker. PR #75 records the audit trail.
- **Tokenizer gate — CHI-079:** Coqui 0.22.0 tokenizer preflight checks OOV/missing/extra/duplicate vocabulary symbols, blank-token and token-ID bounds, suppresses transcript output, and validates train/validation/test metadata plus fixed smoke sentences before VITS construction. Unit tests use a Coqui-compatible fake tokenizer.
- **Inference consistency:** VoiceKit runs canonical Hindi normalization/G2P once and passes `PreparedHindiRequest` to providers. The current Coqui VITS adapter is complete-WAV only; it does not implement streaming.
- **Evidence boundary:** the pinned real Coqui tokenizer has not been run against the owner's gated corpus. Rasa is not imported; training has not run; no trained checkpoint, loaded model or genuine CHITRA speech WAV exists.
- **Owner-PC inventory:** last reported Windows 11, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM, about 169.99 GiB free storage; no NVIDIA GPU/`nvidia-smi`, PyTorch or CUDA in the tools environment. A separate Python 3.10/3.11 Coqui environment remains unverified.
- **Next external gates:** owner accepts Rasa dataset terms and authenticates privately; completes data/rights/transcript checks; installs and validates pinned Coqui in a separate compatible environment. A validation pass alone is not authorization to train.
- **Still blocked:** VITS training/checkpoint, real local inference/audio listening, ASSET-007 training/adaptation, native Android APK/device inference and live EthioDeploy project creation.

## Historical source and CI snapshots
## Latest authoritative snapshot — after PR #72 (2026-12-26)

- **Current main:** `93a886b750fd1a38ee825a5b397be1ade4563f58`.
- **Latest post-merge source CI:** GitHub Actions [run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755) — Python 3.10: **216/216 PASS**; Python 3.12: **216/216 PASS**; editable package install and compile passed.
- **Hindi normalization:** PR #63 added INR rupees/paise, precision-preserving decimals, leading-zero numeric identifiers and natural zero-padded date/time wording. PR #72 corrected negative INR values with more than two fractional digits so the negative marker appears exactly once; regression cases cover `₹-1.234` and `₹-0.005`.
- **CHI-079 complete:** Coqui 0.22.0 tokenizer preflight checks OOV/missing/extra/duplicate vocabulary symbols, blank-token and token-ID bounds, suppresses transcript output, and validates train/validation/test metadata plus fixed smoke sentences before VITS construction. Unit tests use a fake tokenizer.
- **Inference consistency:** VoiceKit runs canonical Hindi normalization/G2P once and passes a prepared request to providers. The current Coqui VITS adapter is complete-WAV only; it does not stream.
- **Evidence boundary:** the pinned real Coqui tokenizer has not been run against the owner's gated corpus. Rasa is not imported; training has not run; no trained checkpoint, loaded model or genuine CHITRA speech WAV exists.
- **Owner-PC inventory:** Windows 11, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM, about 169.99 GiB free storage; no NVIDIA GPU/`nvidia-smi`, PyTorch or CUDA reported in the tools environment. A separate Python 3.10/3.11 Coqui environment remains unverified.
- **Next external gates:** owner accepts Rasa dataset terms and authenticates privately; completes data/rights/transcript checks; installs and validates pinned Coqui in a separate compatible environment. A validation pass alone is not authorization to train.
- **Still blocked:** VITS training/checkpoint, real local inference/audio listening, ASSET-007 training/adaptation, native Android APK/device inference and live EthioDeploy project creation.

## Historical source and CI snapshots
## Latest authoritative snapshot — post PR #63 (2026-12-26)
## Latest authoritative snapshot — after PR #63 (2026-12-26)

- **Main commit:** `3faa75155e56763763ddb2fc9373e45d8de9fcdf` — PR #63 merged the Hindi INR/identifier pronunciation improvement.
- **Latest source CI:** [GitHub Actions run #160](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51978455567) passed on both Python 3.10 and 3.12: editable package installation PASS, compile PASS, **214/214 dependency-free tests PASS** on each interpreter.
- **PR #63 changes:** leading-zero numeric identifiers are read digit-by-digit; INR values up to two decimal places are spoken as rupees/paise; higher precision is preserved without rounding; zero-padded times/dates remain natural. This is deterministic text normalization, not proof of acoustic quality.
- **CHI-079 remains complete:** Coqui 0.22.0 tokenizer preflight checks OOV/missing/extra/duplicate vocabulary symbols, blank token and token-ID bounds, suppresses third-party transcript output, and validates train/validation/test metadata plus fixed smoke sentences before model construction. Unit tests use a fake tokenizer.
- **Inference consistency:** VoiceKit runs canonical Hindi normalization/G2P once and passes a prepared request to providers. The current Coqui VITS adapter is complete-WAV only; it does not implement streaming.
- **Evidence boundary:** the pinned real Coqui tokenizer has not been run against the owner's gated corpus. Rasa is not imported; training has not run; no trained checkpoint, loaded model or genuine CHITRA speech WAV exists.
- **Last recorded owner-PC inventory:** Windows 11, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM, about 169.99 GiB free storage; no NVIDIA GPU/`nvidia-smi`, PyTorch or CUDA reported in the tools environment. A separate Python 3.10/3.11 Coqui environment remains unverified.
- **Next external gates:** owner accepts Rasa dataset terms and authenticates privately; complete data/rights/transcript checks; install and validate pinned Coqui in a separate compatible environment. A validation pass alone is not authorization to train.
## Latest authoritative snapshot — after PR #72 and PR #74 (2026-12-26)

- **Current main documentation commit:** `93a886b750fd1a38ee825a5b397be1ade4563f58` (PR #74 merged; 130 tracked files remain).
- **Latest source commit:** `66f3126f98bfef346f8310c0d40fbbf12894285f` (PR #72 negative-INR sign correction merged).
- **Latest source CI:** [GitHub Actions run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755) on `66f3126f98bfef346f8310c0d40fbbf12894285f`: Python 3.10 — **216/216 tests PASS**; Python 3.12 — **216/216 tests PASS**. Both matrix jobs completed successfully; their logs end with `OK`.
- **PR #72 / CHI-081:** negative INR values with more than two fractional digits now apply exactly one negative marker while retaining all decimal digits. Regression tests cover `₹-1.234` and `₹-0.005`.
- **PR #63 / CHI-080:** INR values up to two decimal places use rupees/paise; greater precision is preserved without rounding; standalone leading-zero identifiers retain every digit; padded dates/times are normalized to natural Hindi.
- **CHI-079:** Coqui 0.22.0 tokenizer preflight checks OOV/missing/extra/duplicate vocabulary symbols, blank token and token-ID bounds, suppresses third-party transcript output, and validates train/validation/test metadata plus fixed smoke prompts before VITS construction. CI coverage uses a Coqui-compatible fake tokenizer.
- **Inference boundary:** VoiceKit performs canonical Hindi normalization/G2P once. The Coqui VITS adapter supports complete WAV only; it does not implement streaming.
- **Evidence boundary:** the pinned real Coqui tokenizer has not been run against the owner's gated corpus. Rasa has not been imported; training has not run; no trained checkpoint, loaded model or genuine CHITRA-generated speech WAV exists.
- **Last recorded owner-PC inventory:** Windows 11, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM, about 169.99 GiB free; no NVIDIA GPU/`nvidia-smi`, PyTorch or CUDA reported in the recorded environment. A separate compatible Python 3.10/3.11 Coqui environment remains unverified.
- **Next external gates:** owner accepts gated Rasa terms and authenticates privately; completes data/rights/transcript review; validates real Coqui in a separate compatible environment. Validation is not authorization to train.
- **Still blocked:** VITS training/checkpoint, real local inference/audio listening, ASSET-007 training/adaptation, native Android APK/device inference and live EthioDeploy project creation.

- **Current main:** `3faa75155e56763763ddb2fc9373e45d8de9fcdf`.
- **Latest post-merge source CI:** GitHub Actions run [#160](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51978455567) — Python 3.10: **214/214 PASS**; Python 3.12: **214/214 PASS**; editable package install and compile passed.
- **Hindi numeric normalization:** PR #63 merged. INR fractions up to two digits are read as rupees/paise; higher precision is preserved without rounding. Leading zeroes in standalone identifiers are spoken individually; ordinary quantities, dates and times retain natural Hindi grouping.
- **Inference consistency:** VoiceKit performs the canonical Hindi normalization/G2P pass once and passes `PreparedHindiRequest` to complete and optional streaming providers. The Coqui adapter itself remains complete-WAV only and does not implement streaming.
- **CHI-079 complete:** Coqui 0.22.0 tokenizer preflight checks OOV/missing/extra/duplicate vocabulary symbols, blank-token and token-ID bounds, suppresses transcript output, and validates all three split metadata sets plus fixed smoke sentences before VITS construction. PR #62 merged as `e0e7e0a`; CI #157 and main CI #158 each passed 210 tests on Python 3.10/3.12.
- **Remaining model boundary:** tokenizer unit tests use a Coqui-compatible fake; the pinned Coqui tokenizer has not yet been run against the owner's gated local corpus. Rasa is not imported, training has not run, and no trained checkpoint or genuine CHITRA WAV exists.
- **Next external gate:** owner accepts the Rasa dataset terms and authenticates locally, completes private corpus import and rights checks, then runs `--validate-tokenizer-only` in the isolated Python 3.10/3.11 Coqui environment. This does not authorize training by itself.

## Historical source/CI snapshots

**Historical source commit:** `6c2f8fd97e2618455b0ff11d0371bb5d1cf37896`  
**CI evidence:** run #147 — Python 3.10: 184/184 PASS; Python 3.12: 184/184 PASS; package metadata install and compile passed.
**Historical source commit:** `43355f65ac7599f9344353ea2009ab2893e6c93c`  
**CI evidence:** run #119 — Python 3.10: 168/168 PASS; Python 3.12: 168/168 PASS.
**Historical source commit:** `4ba951647a40c58f7ea6243ebd4ecbe13fb435c7`  
**CI evidence:** run #123 — Python 3.10: 175/175 PASS; Python 3.12: 175/175 PASS.

### Historical CI snapshots and earlier source audits
### Historical CI snapshots
- Run #160 on source commit `3faa75155e56763763ddb2fc9373e45d8de9fcdf`: 214/214 on Python 3.10 and 3.12.
- Run #158: 210/210 on Python 3.10 and 3.12.
- Runs #147, #123 and #119 are older historical milestones.
## Latest verified source/runtime snapshot — post PR #72 (docs reconciled in PR #76, 2026-12-26)

- **Main baseline at start of this docs sync:** `172fe13ea4c3af66037801ce1a0066ba18de3691` (after PR #75; 130 tracked files).
- **Latest source commit:** `66f3126f98bfef346f8310c0d40fbbf12894285f` (PR #72, negative INR precision correction).
- **Latest main source CI:** [GitHub Actions run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755) on `66f3126f98bfef346f8310c0d40fbbf12894285f`: Python 3.10 — **216/216 tests PASS**; Python 3.12 — **216/216 tests PASS**. Both jobs completed successfully and their logs report `OK`.
- **PR #72 / CHI-081:** negative INR values with more than two fractional digits apply exactly one negative marker and preserve every decimal digit. Regression tests cover `₹-1.234` and `₹-0.005`.
- **PR #63 / CHI-080:** INR values up to two decimal places use rupees/paise; greater precision is preserved without rounding; standalone leading-zero identifiers retain every digit; padded dates/times are normalized to natural Hindi.
- **CHI-079:** Coqui 0.22.0 tokenizer preflight checks OOV/missing/extra/duplicate vocabulary symbols, blank token and token-ID bounds, suppresses third-party transcript output, and validates train/validation/test metadata plus fixed smoke prompts before VITS construction. CI uses a Coqui-compatible fake tokenizer.
- **Inference boundary:** VoiceKit performs canonical Hindi normalization/G2P once. The current Coqui VITS adapter supports complete WAV only; it does not implement streaming.
- **Evidence boundary:** the pinned real Coqui tokenizer has not been run against the owner's gated corpus. Rasa has not been imported; VITS training has not run; no trained checkpoint, loaded model or genuine CHITRA-generated speech WAV exists.
- **Last recorded owner-PC inventory:** Windows 11, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM, about 169.99 GiB free; no NVIDIA GPU/`nvidia-smi`, PyTorch or CUDA reported in the recorded environment. A separate compatible Python 3.10/3.11 Coqui environment remains unverified.
- **External gates:** owner accepts gated Rasa terms and authenticates privately; completes data/rights/transcript review; validates real Coqui in a separate compatible environment. Validation alone is not authorization to train.
- **Still blocked:** VITS training/checkpoint, real local inference/audio listening, ASSET-007 training/adaptation, native Android APK/device inference and live EthioDeploy project creation.

### Historical CI snapshots
- Run #161 (PR #72 validation): 216/216 on Python 3.10 and 3.12.
- Run #160 on source commit `3faa75155e56763763ddb2fc9373e45d8de9fcdf`: 214/214 on Python 3.10 and 3.12.
- Run #158: 210/210 on Python 3.10 and 3.12; runs #147, #123 and #119 are older milestones.

## Verified implementation

| Area | State | Evidence boundary |
|---|---|---|
| Coqui tokenizer preflight | IMPLEMENTED / TESTED (fake-tokenizer contract) | CHI-079; exact Hindi vocabulary/OOV, blank token/ID, token bounds and train/validation/test text plus fixed prompts are checked before VITS construction. Real Coqui/corpus execution remains pending. |

|---|---|---|
| Project identity | MARK 39 CHITRA TTS; MARK 38 belongs to VAANI S2S | Separate repositories and histories |
| Python package | Main package metadata is valid; editable-install smoke check is part of CI | Run #163 passed package install, compile and 216 tests on Python 3.10 and Python 3.12 |
| Hindi frontend | Hindi-only normalization, number/date/time/currency, INR paise, leading-zero identifiers, punctuation and strict Devanagari input checks | Text/IPA processing only; PR #63 tests text behavior, not acoustic quality |
| Hindi pronunciation | Curated Hindi word lexicon and conservative grapheme fallback | Partial; schwa, lexicon and native-speaker review remain |
| Hindi numeric/currency normalization | INR rupees/paise, preserved long decimal precision, single negative marker, leading-zero identifiers and padded date/time wording | Text regression tests pass; native-speaker evaluation and acoustic quality remain pending |
| Python package | Main package metadata is valid; editable-install smoke check is part of CI | Run #160 passed package install, compile and 214 tests on Python 3.10 and Python 3.12 |
| Hindi frontend | Hindi-only normalization, number/date/time/currency, INR paise, leading-zero identifiers, punctuation and strict Devanagari input checks | Text/IPA processing only; PR #63 tests text behavior, not acoustic quality |
| Hindi pronunciation | Curated Hindi word lexicon and conservative grapheme fallback | Partial; schwa, lexicon and native-speaker review remain |
| Hindi numeric normalization | INR rupees/paise, precision-preserving decimals, leading-zero identifiers and padded date/time wording | Implemented and regression-tested in PR #63; native-speaker review remains |
| Python package | Main package metadata is valid; editable-install smoke check is part of CI | Run #163 passed 216 tests on Python 3.10 and Python 3.12 |
| Hindi frontend | Hindi-only normalization, number/date/time/currency, INR paise, leading-zero identifiers, punctuation and strict Devanagari input checks | Text/IPA processing only; PR #63 tests text behavior, not acoustic quality |
| Hindi pronunciation | Curated Hindi word lexicon and conservative grapheme fallback | Partial; schwa, lexicon and native-speaker review remain |
| Hindi numeric normalization | INR rupees/paise, precision-preserving decimals, leading-zero identifiers and padded date/time wording | Implemented and regression-tested in PR #63 and PR #72; native-speaker review remains |
| VoiceKit/inference | Fail-closed provider, prepared-request, WAV, lifecycle and metrics contracts | Fake provider tests only; no trained checkpoint or real model execution |
| Natural voice features | Rate, pitch, loudness/emotion settings and pause/intonation/breath metadata | Metadata only; no audible effects verified |
| Audio processing | Local reference preparation, WAV diagnostics and private VAD-segment helper | Technical checks only |
| R5 private intake | ZIP integrity PASS; all 23 listed file checksums PASS; cleaned master and four segments pass technical format checks | Private Library only; no data added to Git |
| R5 transcript work | Four phrases marked reviewed at phrase level | 101 word times are estimates, not forced alignment |
| R5 permission | Consent record says user-attested permission was recorded | Not independent verification or a blanket distribution licence |
| Dataset status | 34.29 seconds of VAD speech from one source session | All train/validation/test splits excluded; not training-ready |
| First training path | DEC-019 selects local VITS from random initialization for Hindi-female-neutral baseline | Rasa import gated; no import/training/checkpoint |
| Local inference adapter | Local Coqui VITS 0.22.0 provider and Hindi WAV CLI merged | Adapter software and fake-provider contracts only; no loaded ASSET-007 checkpoint or real voice output |
| New integrity gate | Pinned Rasa provenance/licence/filter/split/text/path/WAV/hash validator added and fixture-tested | Does not import or validate the real gated corpus until owner access is accepted |
| Host preflight | Read-only host inventory tool and tests exist | Owner's PC/GPU/driver/RAM/storage not inspected |
| Android design | Kotlin + Jetpack Compose and Liquid Glass documented | No Android source, APK or device inference |

## Dataset and alignment

The newest private R5 manifest records one source recording and four VAD windows: 7.89, 3.24, 9.72 and 13.44 seconds, totaling 34.29 seconds of speech-window audio. All four phrase-level reviews are recorded. The 101-word time index is duration-weighted and marked estimated/not-for-training; no exact word-boundary accuracy is claimed. All dataset splits remain excluded pending permission and word-level QA.

The cleaned 24 kHz mono PCM-16 master is 36.614 seconds, peak -1.15 dBFS, with zero full-scale samples. The four VAD WAVs are mono 24 kHz PCM-16 and have no full-scale samples. The original source master has full-scale peaks. These are technical file checks, not transcript, identity or quality acceptance.

Permission is marked user-attested only; identity and rights are not independently verified.
| Project identity | IMPLEMENTED | MARK 39 CHITRA; MARK 38 VAANI is separate. |
| Hindi product frontend | TESTED | hi-IN Devanagari normalization, numeric/date/time/currency expansion, punctuation and explicit unsupported-token handling. |
| Hindi G2P | PARTIAL / TESTED | Curated lexicon and conservative grapheme rules; native-speaker review, wider lexicon and held-out accuracy remain. |
| VoiceKit and inference orchestration | TESTED | Fail-closed provider, input/output checks, lifecycle, complete/streaming contracts and metrics; unit tests use fake providers. |
| Prosody | TESTED as metadata | Rate/pitch/loudness/emotion settings, pauses, intonation and optional breath markers. No claim of audible effects. |
| WAV/audio helpers | TESTED | Reference prep, local diagnostics, VAD dataset helper and format/hash checks. |
| Rasa dataset integrity gate | TESTED with fixtures | Pinned provenance/revision/licence/filter checks, manifest/split/text/path/WAV/SHA-256 checks and held-out test isolation. No real Rasa audio was imported. |
| VITS training recipe | IMPLEMENTED as scripts; NOT RUN | Hindi-female-neutral VITS from random initialization using gated Rasa baseline data. No checkpoint. |
| Local ASSET-007 Coqui VITS adapter | IMPLEMENTED / TESTED with fake synthesizer | Local-only loader, permission declaration gate, model metadata, artifact checksums, output WAV serialization and CLI. No real Coqui model loaded. |
| Local model-pack helper | IMPLEMENTED / TESTED with synthetic fixtures | Private pack metadata/manifest and permission-template path. The helper does not create model weights or verify speaker identity. |
| ASSET-007 real model/output | BLOCKED | No target checkpoint/model pack, no installed Coqui runtime and no genuine CHITRA WAV. |
| R5 private intake | TECHNICAL CHECK PASS | ZIP integrity and 23/23 listed checksums pass; cleaned 24 kHz mono PCM-16 master and four VAD WAVs pass technical checks. |
| R5 transcript | PARTIAL | Four phrases marked reviewed; 101 word boundaries are estimates, not forced alignment or training labels. |
| R5 rights | BLOCKED for training/inference release | Permission record is user-attested only, not independent identity/rights verification. |
| Android | PLANNED / BLOCKED | No Android source, APK, emulator or physical-device inference. |

## R5 dataset findings

The private R5 manifest records one source recording and four VAD windows of 7.89, 3.24, 9.72 and 13.44 seconds (34.29 seconds total). Phrase-level review is recorded for all four. The 101-word timing index is duration-weighted and explicitly estimated/not-for-training. Train, validation and test splits remain excluded.

The cleaned master is 36.614 seconds, mono 24 kHz PCM-16, peak -1.15 dBFS and zero full-scale samples. The four VAD WAVs are mono 24 kHz PCM-16 with no full-scale samples. The original source master has full-scale peaks. These are file-integrity/audio-level checks only; they do not establish word boundaries, speaker identity or legal rights.

## Training status

1. The VITS-from-random-initialization recipe targets a Rasa Hindi-female-neutral **baseline speaker**. It is not ASSET-007.
2. The Rasa importer is gated. The owner must accept the dataset conditions in their own Hugging Face account and authenticate locally. No HF token was requested or handled in chat.
3. A fail-closed validator checks the imported dataset before Coqui/PyTorch/model initialization. CI uses temporary generated WAV fixtures only.
4. The trainer has not run. No Rasa corpus import, checkpoint, training log or held-out score exists.
5. The owner PC currently has no reported NVIDIA GPU, no `nvidia-smi`, no PyTorch in the tools venv and no CUDA. Coqui TTS 0.22.0 needs a separate Python 3.10/3.11 environment; Windows installation is unverified and CPU training unbenchmarked.
6. ASSET-007 needs more clean multi-session recordings, exact word-level transcript alignment, separate training/adaptation rights review and its own target-speaker training/adaptation workflow.

## Local inference adapter status

A separate Coqui TTS 0.22.0 VITS adapter accepts a local ASSET-007 pack with Devanagari character input, owner permission declaration and SHA-256 artifact manifest. It does not download models or use Rasa as a substitute speaker. Its fake-synthesizer tests verify software contracts only.

The permission JSON is an owner-supplied declaration. Its flags and evidence-hash format are checked mechanically, but the software cannot independently verify the underlying consent evidence or biometric identity. Human review and the private evidence remain required.

Supported by this adapter: VITS duration-scale speech-rate control, prosody-planned digital pauses, and loudness gain. Explicitly unsupported: pitch shifting, non-neutral emotion, breath synthesis and streaming. These requests are rejected rather than silently ignored.

## Remaining work, in order

1. Accept Rasa gated data terms and authenticate locally; import and verify all source/split hashes and licence attribution.
2. Install-test a separate Python 3.10/3.11 environment for Coqui TTS 0.22.0 and matching PyTorch/TorchAudio. Do not install CUDA without compatible NVIDIA hardware/driver.
3. Complete the Rasa baseline training run only after dataset, environment, rights and experiment authorization pass; retain the checkpoint privately.
4. Build a separate ASSET-007 training/adaptation path after word-level transcript QA, more multi-session recordings, and training-specific rights review.
5. Produce a permitted ASSET-007 checkpoint, create its private model pack and verify model-manifest revision/hash consistency.
6. Load the real checkpoint with the local Coqui runtime, generate a genuine Hindi WAV and test with networking disabled.
7. Perform human listening for intelligibility, pronunciation, naturalness, prosody and target-speaker similarity separately.
8. Expand Hindi G2P with native-speaker review and held-out pronunciation evaluation.
9. Build Android only after desktop acceptance; then verify model portability, APK and POCO M6 5G airplane-mode inference.
10. Complete privacy, licensing, security, reproducibility, quality and owner release reviews.

## Project boundary

MARK 38 VAANI S2S and MARK 39 CHITRA TTS must not share code, datasets, voice media, transcripts, checkpoints, dependencies, runtime services, private assets or development logs.

## EthioDeploy deployment status — DEC-021


The permission JSON is an owner-supplied declaration. Its flags and evidence-hash format are checked mechanically, but the software cannot independently verify the underlying consent evidence or biometric identity. Human review and the private evidence remain required.

Supported by this adapter: VITS duration-scale speech-rate control, prosody-planned digital pauses, and loudness gain. Explicitly unsupported: pitch shifting, non-neutral emotion, breath synthesis and streaming. These requests are rejected rather than silently ignored.

## Remaining work, in order

1. Accept Rasa gated data terms and authenticate locally; import and verify all source/split hashes and licence attribution.
2. Install-test a separate Python 3.10/3.11 environment for Coqui TTS 0.22.0 and matching PyTorch/TorchAudio. Do not install CUDA without compatible NVIDIA hardware/driver.
3. Complete the Rasa baseline training run only after dataset, environment, rights and experiment authorization pass; retain the checkpoint privately.
4. Build a separate ASSET-007 training/adaptation path after word-level transcript QA, more multi-session recordings, and training-specific rights review.
5. Produce a permitted ASSET-007 checkpoint, create its private model pack and verify model-manifest revision/hash consistency.
6. Load the real checkpoint with the local Coqui runtime, generate a genuine Hindi WAV and test with networking disabled.
7. Perform human listening for intelligibility, pronunciation, naturalness, prosody and target-speaker similarity separately.
8. Expand Hindi G2P with native-speaker review and held-out pronunciation evaluation.
9. Build Android only after desktop acceptance; then verify model portability, APK and POCO M6 5G airplane-mode inference.
10. Complete privacy, licensing, security, reproducibility, quality and owner release reviews.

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
## Project boundary

MARK 38 VAANI S2S and MARK 39 CHITRA TTS must not share code, datasets, voice media, transcripts, checkpoints, dependencies, runtime services, private assets or development logs.


## Prepared Hindi request consistency repair — 2026-12-26

A follow-up source repair consolidates Hindi normalization/G2P in `VoiceKit.prepare_request()` so complete inference and optional sync/async stream providers receive the same `PreparedHindiRequest` contract. A regression test asserts one canonical frontend pass. The Coqui adapter remains complete-WAV only and does not expose streaming. This is source/contract work; no real model was loaded or speech generated.
CHITRA is MARK 39 and VAANI is MARK 38. Current repository trees show no CHITRA code import/runtime dependency in VAANI and no identical tracked Git blobs. The VAANI speech-generation subsystem is maintained inside MARK 38 and is not supplied by CHITRA.


## EthioDeploy deployment status — DEC-021

- A status-only Python service is implemented on the review branch; it exposes health and non-sensitive readiness metadata only.
- It has no synthesis, text, transcript, audio, upload, database, storage or model-loading route. It always reports speech generation unavailable.
- Seven local HTTP/security tests pass on Python 3.13.5. This does not prove hosted deployment.
- EthioDeploy account connection, GitHub App authorization and project creation remain owner actions; no live URL is claimed.
- Free-tier compute is for the status process only; it is not suitable for the CHITRA VITS model or speech inference.
## Local backend status after PR #25 / PR #33 / PR #34 — 2026-12-26

The local Coqui TTS 0.22.0 VITS adapter and offline Hindi WAV CLI are now merged into main. The adapter checks the ASSET-007 identity, hi-IN Devanagari character-input config, local permission declaration and model-file SHA-256 manifest before loading. It has no hosted API, model downloader or alternate-speaker fallback.

This completes the backend software layer only. The active synthesis runtime remains **NONE** because no trained ASSET-007 checkpoint, completed local permission-evidence pack or installed compatible Coqui/PyTorch runtime was supplied. The Rasa female-neutral baseline remains a different speaker and may not be represented as ASSET-007. The private pilot is still four VAD segments / 34.29 seconds from one session with unverified word-level alignment; it is not suitable for target-voice training. No real CHITRA WAV or speaker-similarity result is claimed.

GitHub Actions run #115 passed Python 3.10 and 3.12 compile plus 162/162 dependency-free contract tests. Backend adapter tests use an injected fake synthesizer; they do not load the real Coqui runtime or neural checkpoint. The next blocked gates are verified ASSET-007 audio/transcripts/rights, training, checkpoint creation, real local WAV generation and human listening review.


### Latest verification update

After local VITS model-pack/manifest hardening on main commit `43355f65ac7599f9344353ea2009ab2893e6c93c`, GitHub Actions run #119 passed compile and all 168 dependency-free contract tests on Python 3.10 and 3.12. The result is source/contract verification only. It does not change the active synthesis runtime state: no trained ASSET-007 checkpoint or real CHITRA speech output exists.
Source commit `4ba951647a40c58f7ea6243ebd4ecbe13fb435c7` adds a deterministic training-text normalizer that expands supported numerals, dates, times, currency and punctuation into spoken Hindi before VITS metadata is written. It rejects Latin/Hinglish/other scripts rather than transliterating or dropping them. The training character inventory is explicitly Devanagari. This is text-preparation logic; it does not prove that the model has acoustically learned every grapheme.


## Current verification update — 2026-12-26

Main commit audited: `6c2f8fd97e2618455b0ff11d0371bb5d1cf37896`.

GitHub Actions run #147: Python 3.10 — 184/184 PASS; Python 3.12 — 184/184 PASS. Package metadata install, compile and dependency-free unit tests all succeeded.

The package CI now installs the project in editable mode without runtime dependencies, compiles source/tests, then runs the complete dependency-free suite on Python 3.10 and 3.12. This verifies package metadata and software contracts only. It does not verify Coqui runtime installation, trained weights, speech naturalness, ASSET-007 identity or Android playback.

## Hindi INR normalization review follow-up — 2026-12-26

CHI-080 corrects duplicate negative-marker output for INR values with more than two fractional digits. The source fix merged via PR #72 at `66f3126f98bfef346f8310c0d40fbbf12894285f`; CI run #161 passed 216/216 dependency-free tests on Python 3.10 and 3.12. PR #68 carries the documentation, requirement and audit trail. No neural model, trained checkpoint, local inference runtime or genuine speech output is added or claimed.
## CHI-081 — Negative INR precision correction (2026-12-26)

A review of the INR formatter found that negative amounts with more than two fractional digits could receive the negative marker twice. The fix passes the unsigned portion to the generic decimal formatter and applies the sign once in the INR layer. Regression tests cover `₹-1.234` and `₹-0.005`.

- Source/test fix: merged via PR #72 at `66f3126f98bfef346f8310c0d40fbbf12894285f`.
- CI: run #161 passed editable installation, compile and 216/216 dependency-free tests on Python 3.10 and 3.12.
- Scope: Hindi text normalization only. No model checkpoint, real speech output or acoustic-quality result is claimed.


## ASSET-007 R5 archive inventory audit — 2026-12-26

A local-only archive preflight was added at prototype/python/chitra_tts/asset007_archive.py and prototype/python/scripts/validate_asset007_r5_archive.py, with synthetic fixture tests. It distinguishes ZIP CRC/SHA integrity from the separate dataset-manifest completeness and training-readiness gates.

The private Library R5 ZIP passed CRC and all 23 entries in SHA256SUMS_R5.txt. However, its package inventory failed: 28 declared paths, 22 actual data files, 15 declared-but-missing paths, 9 unlisted archive paths, and one present README.md size/SHA mismatch. The four VAD WAVs pass 24 kHz mono PCM-16 technical checks.

Other blockers from the sanitized report: one source recording / 34.29 seconds; 101 estimated word-time rows with zero verified boundaries; four transcript-disagreement rows; 13 Latin-script tokens under the Devanagari-only training contract; one-session data with no session-disjoint split evidence; user-attested permission only, with no signed consent or independent identity/rights check; and all splits excluded. The preflight returns BLOCKED (exit code 2). No private archive, transcript or audio was added to Git.

The new validator does not correct the ZIP, fill missing files, rewrite transcripts, align words, infer speaker identity, grant permission, or train a model. ASSET-007 training/adaptation remains blocked.


## Latest main verification — ASSET-007 R5 preflight PR #77

- PR #77 merged to main as commit b49141f38affafb10651197fc5977f928a6d3b4a.
- Post-merge GitHub Actions run #170: Python 3.10 and 3.12 both passed editable package installation, compile and 224/224 dependency-free tests.
- R5 archive validation remains intentionally BLOCKED. ZIP CRC and 23/23 SHA checksums pass, but the internal inventory has 15 missing paths, 9 unlisted files and one README size/hash mismatch. Transcript, permission, one-session and session-disjoint split blockers remain.
- The new validator is an offline preflight only. It does not fix the archive, verify speaker identity/rights independently, align speech, train a model, or generate audio.
