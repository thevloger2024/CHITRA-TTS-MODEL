# MARK 39 — CHITRA TTS: Consolidated Chat and Evidence Archive

**Archive date:** 2026-12-26  
**Timezone:** Asia/Kolkata (IST, UTC+05:30)  
**Repository:** https://github.com/thevloger2024/CHITRA-TTS-MODEL  
**Purpose:** organize the CHITRA-related conversation context, user-provided terminal evidence, plans, research references and next steps.

> **Coverage note:** This is a consolidation of the TTS-related conversations, conversation summaries and Library files visible to this repository task. It is not a full account-wide ChatGPT export. Missing full messages or exact timestamps are marked unavailable rather than guessed.

## 1. Project boundaries

### MARK 39 — CHITRA TTS
- Product contract: Hindi (hi-IN), Devanagari input only.
- Inference direction: local/offline only. No hosted TTS API, cloud fallback, hidden runtime download, telemetry or network inference.
- DEC-019 approves a Hindi-female-neutral VITS-from-random-initialization recipe using the gated AI4Bharat Rasa Hindi female-neutral corpus as a separate baseline. It does not mean the corpus has been imported or trained.
- The Rasa speaker is not ASSET-007 and must never be presented as the target speaker.
- DEC-020 approves the local Coqui TTS 0.22.0 adapter as software infrastructure for a permission-cleared local ASSET-007 model pack. It is not a trained model or evidence that speech generation works.
- Current audited state: no trained ASSET-007 checkpoint/model pack, no loaded synthesis runtime and no genuine CHITRA-generated speech WAV.

### Strict separation from MARK 38 — VAANI S2S
MARK 38 VAANI is a separate Speech-to-Speech project. Do not merge or reuse its source code, recordings, transcripts, datasets, model weights, checkpoints, embeddings, configurations, dependencies, runtimes, build artifacts, documentation, issues or development logs in MARK 39 CHITRA. This archive records the boundary only; it does not import VAANI material.

MARK 37 JARVIS is an upstream historical source for TTS-only research/provenance. Only relevant TTS research may be referenced; unrelated JARVIS application, Android, agent, memory or workflow systems are outside CHITRA scope.

## 2. Conversation chronology

All displayed times are IST. Where the available conversation index did not expose a precise time, it is explicitly marked unavailable. A Library file-created timestamp is not treated as the time a command was run.

| Date and time (IST) | Conversation / evidence | Consolidated subject and outcome |
|---|---|---|
| 2026-12-26; time unavailable | TTS Banane Ki Zaroorat | Initial requirements checklist: clean speech recordings, exact transcripts, licensed data, preprocessing, model/runtime, evaluation and delivery. This was planning, not proof that the assets or runtime existed. |
| 2026-12-26; time unavailable | Voice Dataset तैयार करना | Discussed transcript verification, speaker coverage, licensed sources and recording conditions. Earlier broad ideas about multiple languages/speakers were superseded by CHITRA's later Hindi-only product contract. |
| 2026-12-26; time unavailable | Inference Engine स्थिति | Distinguished request validation/contracts from actual synthesis. Audio generation remained blocked; streaming and low-latency output were not verified as working model capabilities. |
| 2026-12-26; time unavailable | Repo Ki Jaanch | Requested repository/code review and a truthful inventory of implemented versus incomplete work. Current implementation references are indexed in docs/INDEX.md and prototype/python/README.md. |
| 2026-12-26 19:34 | वॉइस प्रोसेसिंग | Owner clarified that CHITRA TTS should be Hindi-only. Current product input is Devanagari Hindi (hi-IN); English, Hinglish and Romanized Hindi are not active supported input. |
| 2026-12-26 19:51 | मॉडल विभाजन નોંધ | Explicitly separated MARK 38 VAANI S2S and MARK 39 CHITRA TTS. This remains a non-negotiable repository boundary. |
| 2026-12-26 19:58 | TTS Training Infrastructure | Reviewed Windows setup, paths, Python environments, hardware preflight and repository sync problems. The user terminal transcript is summarized in Section 4. |
| 2026-12-26 20:01 | Natural Voice Features completion | Asked to complete natural-voice functionality and whether a backend was required. Real audible speech requires a real model/runtime. An Azure credit-card verification obstacle was reported; CHITRA's local/offline rule means a hosted Azure TTS fallback must not be introduced. |
| 2026-12-26 20:05:16 | ALIGNMENT_AND_REFERENCE_REPORT_R4.txt Library item | A private alignment/reference report was uploaded. Its private audio/transcript details are not copied into public Git; only sanitized status already recorded in the repository is referenced. |
| 2026-12-26 20:41:49 | Pasted text.txt Library item | PowerShell transcript with initial setup failures, successful clone, machine preflight, dependency resolution attempt and an import SyntaxError before the later main-branch update. |
| 2026-12-26 20:52:58 | Pasted text(1).txt Library item | Follow-up PowerShell transcript with fast-forward sync, successful compileall and 133/133 local unit tests passing. |
| 2026-12-26 21:18 | वॉइस और ट्रांसक्रिप्ट जाँच (1) | `winget install` for Python 3.11.9 was started. The available snippet does not show its final result; installation success is not asserted. |

### Related planning files found in Library

These are upload/creation metadata timestamps converted to IST, not execution times:

| File | Library timestamp (IST) | Handling |
|---|---:|---|
| ASSET_007_S2S_ENGINEERING_BLUEPRINT_R3.md | 2026-12-26 11:39:35 | Historical S2S design. Kept separate; not imported as CHITRA implementation. |
| ASSET_007_TTS_EXECUTION_PLAN_R4.md | 2026-12-26 11:58:24 | Historical execution-first TTS plan; current repo decisions take precedence. |
| ASSET_007_TTS_EXECUTION_PLAN_R5.md | 2026-12-26 12:10:09 | Historical hardware-aware TTS plan; candidate suggestions do not supersede current owner decisions. |

## 3. Consolidated owner requirements

### Language and pronunciation
1. Accept Devanagari Hindi (hi-IN) only.
2. Reject English, Hinglish, Romanized Hindi, other scripts and non-Hindi locales rather than silently guessing or transliterating them.
3. Preserve display text separately from normalized spoken text.
4. Normalize supported Hindi numerals, dates, times, currency, punctuation, nukta, matras and conjuncts without dropping unknown content.
5. Hindi G2P is partial and still needs native-speaker and held-out evaluation. Unit-test success is not proof that all Hindi pronunciation is correct.

### Dataset and speaker identity
1. Every training transcript must match the actual speech and be human-verified before it is promoted to a training label.
2. Dataset access terms, dataset licence, source-speaker permission, model/code licence and redistribution rights are separate gates.
3. Keep private recordings, exact private transcripts, voice embeddings, generated private samples, credentials and model weights outside public Git.
4. Rasa female-neutral baseline and ASSET-007 target voice are different speaker identities.
5. The public status record describes the private ASSET-007 R5 pilot as four segments / 34.29 seconds, with 101 estimated word timestamps. Estimated timestamps are not verified forced alignment and this pilot is not training-ready.

### Runtime, natural voice and deployment
1. A real speech sample requires an approved local model, compatible runtime and valid local artifacts. Request contracts, WAV utilities and fake test synthesizers do not generate real neural speech.
2. No hosted TTS API, paid cloud voice API, cloud fallback, network inference, silent Android system-TTS fallback or hidden runtime download.
3. A genuine output WAV must be reopened, structurally validated, checked for silence/clipping, and listened to before synthesis is claimed.
4. Streaming/low-latency, pitch shifting, non-neutral emotion and breath audio must not be claimed unless a real implementation is present and measured.
5. Android remains a later native Kotlin + Jetpack Compose project with Liquid Glass as the approved visual direction. No APK or on-device inference is claimed.

## 4. Consolidated Windows / PowerShell evidence

Source files: `Pasted text.txt` and `Pasted text(1).txt`, both uploaded on 2026-12-26. User home-directory paths are intentionally redacted here.

### Machine snapshot from the uploaded terminal output

| Field | Captured result |
|---|---|
| OS | Windows 11, build string 10.0.26300 |
| Python | 3.12.10 |
| CPU | Intel64 Family 6 Model 186; 12 logical cores |
| RAM | 31.59 GiB total; about 15.9–16.18 GiB available in captured probes |
| Display adapter | Intel(R) UHD Graphics; driver 32.0.101.7085; driver date 2026-03-03 |
| NVIDIA | `nvidia-smi` not found; no NVIDIA devices listed |
| PyTorch | Not installed in the probed environment |
| CUDA | `cuda_available: false`; CUDA version unavailable |
| CHITRA Python contracts | PASS in read-only preflight |
| PyTorch runtime / CUDA training | BLOCKED in read-only preflight |
| Storage | About 474.44 GiB total; 169.99–170.21 GiB free |

This is a historic terminal snapshot, not a fresh inspection of the PC and not a guarantee of its current state.

### Errors and recovery sequence
1. Running `cd prototype/python` from the home directory failed because the project path was not relative to that directory.
2. Creating `.venv-training` at the home root failed with `WinError 5: Access is denied`; project-local environment creation later succeeded.
3. An initial clone to the home root failed in the conversation summary. Cloning into `Documents/Projects/CHITRA-TTS-MODEL` succeeded in the uploaded transcript.
4. An early `requirements-training-tools.txt` install failed while resolving `scipy>=1.11`. The exact cause is not established by the evidence.
5. After main was synced, the updated candidate-neutral tools install succeeded; the transcript lists NumPy 2.5.5, SoundFile 0.14.0, PyYAML 6.0.5, tqdm 4.70.2, psutil 7.2.2, cffi 2.1.1, colorama 0.4.6 and typing-extensions 4.16.0.
6. The first transcript shows repeated `SyntaxError` import failures in `chitra_tts/__init__.py` after a branch update. The follow-up transcript shows a successful fast-forward pull; this archive does not infer an exact source-line root cause.
7. Follow-up command `python -m compileall -q chitra_tts tests` completed successfully.
8. Follow-up command `python -m unittest discover -s tests -v` ran 133 tests in 0.878 seconds and returned `OK`. Some temporary-directory `ResourceWarning` messages appeared, but did not fail the run.
9. The post-test preflight again reported Python contracts PASS, PyTorch runtime BLOCKED and CUDA training BLOCKED.
10. The same follow-up transcript shows `git pull --ff-only origin main` fast-forwarding `e65c1f8` to `0e0b786` before compile/test.

**Test evidence distinction:** the user's local terminal result is 133/133. Separately, the repository README records GitHub Actions run #123 with 175/175 tests passing on Python 3.10 and 175/175 on Python 3.12. These are different runs and must not be conflated.

## 5. Existing source code and documentation map

| Area | Existing path | Scope / limitation |
|---|---|---|
| Hindi text frontend | `prototype/python/chitra_tts/language/` | Devanagari normalization, Hindi number/date/time/currency handling, lexicon and diagnostic G2P; native review remains. |
| Request/provider contracts | `prototype/python/chitra_tts/contracts.py`, `kit.py` | Typed validation and fail-closed VoiceKit; no default backend. |
| Inference orchestration | `prototype/python/chitra_tts/inference.py` | Complete-WAV and optional stream contracts, local attestation and metrics; test doubles only. |
| Natural voice planner | `prototype/python/chitra_tts/prosody.py` | Rate/pause/intonation/emotion/breath metadata planning; metadata is not proof of audible behaviour. |
| Local Coqui adapter | `prototype/python/chitra_tts/backends/coqui_vits.py` | Local-only adapter gated to a verified ASSET-007 model pack. |
| Dataset utilities | `private_dataset.py`, `rasa_dataset.py`, `training_text.py` | Local manifests/audio prep, Rasa integrity gates and spoken-Hindi transcript normalization. |
| Training scripts | `prototype/python/training/`, `prototype/python/scripts/` | Gated Rasa importer and VITS-from-random-initialization training entrypoint; import/training not completed. |
| Audio/reference helpers | `audio_diagnostics.py`, `reference_audio.py` | WAV diagnostics and reference-audio preparation; not synthesis models. |
| Evaluation | `prototype/python/chitra_tts/evaluation.py`, `prototype/python/evaluation/` | Generic evaluation harness and text corpus; real audio requires a real approved backend. |
| Tests | `prototype/python/tests/` | Contract/parser/privacy/helper tests; fake synth and fixtures do not prove actual TTS output. |

Start with `docs/INDEX.md`, then `docs/MASTER_PLAN.md`, `docs/ROADMAP.md`, `docs/REQUIREMENTS.md`, `docs/ARCHITECTURE.md` and `docs/VOICE/LOCAL_VITS_BACKEND.md`.

## 6. Research and decisions

- **DEC-011:** AI4Bharat IndicF5 was retired from active CHITRA implementation on 2026-12-26.
- **DEC-012:** no replacement model is automatically selected.
- **DEC-018:** Maya 2 Native was approved for research-only screening; acquisition, weights, integration and runtime use were not approved.
- **DEC-019:** Hindi-female-neutral VITS from random initialization using gated Rasa data was approved as a baseline recipe only; corpus access/import/training are not complete.
- **DEC-020:** local Coqui VITS adapter approved as infrastructure for a separately permission-cleared local ASSET-007 model pack; no target checkpoint exists.

Relevant research and provenance are already retained in `docs/RESEARCH/`, including `CURRENT_MODEL_REASSESSMENT_2026-12-26.md` (archived/superseded candidate assessment), `MAYA2_NATIVE_EVALUATION_2026-12-26.md` (research only), `UPSTREAM_SOURCE_INDEX.md` and the preserved JARVIS TTS research snapshot. Historical candidate comparisons must not be treated as active implementation approval.

## 7. Current status and next actions

| Work item | Evidence-based state |
|---|---|
| Hindi-only input validation and normalization | IMPLEMENTED / TESTED at source-contract level |
| Hindi G2P / pronunciation | IMPLEMENTED / PARTIAL; native-speaker and held-out review remain |
| Natural-voice metadata planner | IMPLEMENTED / TESTED; audible expressive features are not verified |
| Inference and streaming contracts | IMPLEMENTED / TESTED with test doubles; no real streaming provider |
| Local Coqui VITS adapter | IMPLEMENTED as software infrastructure; real model pack/runtime absent |
| Gated Rasa corpus import | BLOCKED pending owner access acceptance, local authentication and complete integrity checks |
| Rasa VITS training | BLOCKED; no training run or checkpoint |
| ASSET-007 adaptation | BLOCKED by short pilot, estimated word alignment, insufficient multi-session data and rights gates |
| Genuine CHITRA speech generation | BLOCKED; no real generated WAV |
| CUDA training on captured PC | BLOCKED by absent NVIDIA device/driver and PyTorch in the recorded environment |
| CPU training | Not benchmarked; do not promise practical speed |
| Android app/device inference | PLANNED / BLOCKED; no APK or physical-device evidence |

Next sequence:
1. Verify whether the Python 3.11.9 installation command completed; its final result was not present in the available snippet.
2. Re-run read-only hardware preflight on the current PC and save the report; do not assume the earlier snapshot is current.
3. Accept the gated Rasa dataset terms in the owner's own Hugging Face account and authenticate locally before any import. Never paste a token into chat or Git.
4. Verify dataset/source-speaker rights, revision, licence, transcripts, hashes and session-separated splits before training; Rasa is not ASSET-007.
5. Use an isolated compatible environment for Coqui TTS 0.22.0; keep Python 3.12 for dependency-free contracts. Training is not authorized until the data, environment and explicit experiment gates pass.
6. Keep ASSET-007 adaptation separate and blocked until sufficient permission-cleared, multi-session, human-verified recordings and exact alignment exist.
7. Claim real synthesis only after an approved local ASSET-007 model pack passes permission and SHA-256 verification, local runtime loads offline, and a genuine Hindi WAV is generated, reopened, validated and reviewed.
8. Keep streaming, advanced expressive controls and Android blocked until each has its own implementation and evidence.

## 8. Archive provenance and limits

This archive uses the records available to the repository task on 2026-12-26. It does not reproduce raw full transcripts for every ChatGPT conversation, private audio, exact private transcript text, private embeddings, credentials, model weights or unrelated VAANI S2S materials. Unknown timestamps are explicitly marked unavailable. Later exports can be appended as dated amendments; do not silently rewrite this historical record.