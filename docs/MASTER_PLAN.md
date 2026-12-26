> **Authoritative status (2026-12-26):** DEC-019 selects a Hindi-female-neutral VITS-from-random-initialization training recipe. This is not a checkpoint or deployable inference backend. The Rasa source is gated; import and training have not run. A new pre-training integrity gate verifies pinned dataset provenance, splits, Devanagari text, safe WAV paths and hashes before model initialization. ASSET-007 R5 phrase review is recorded, but word times are estimated and the 34.29-second one-session pilot is not training-ready. The active synthesis runtime remains NONE. See [Current Status](PROJECT_STATUS_2026-12-26.md) and [Canonical Requirements](REQUIREMENTS.md).

# MARK 39 — CHITRA TTS MODEL Master Plan

Snapshot: 2026-12-26  
Status: the Hindi-female VITS-from-random-initialization training recipe is approved and its scripts exist; gated corpus import and actual training have not run; no checkpoint, inference adapter or speech-generation backend exists. Main CI run #85 passed; the owner's local Python 3.12.10 run passed 133/133 tests.
Status: Hindi-female VITS-from-random-initialization recipe and scripts are present; gated corpus import and training have not run; no checkpoint or inference provider exists. The owner's PC has no reported NVIDIA GPU and no PyTorch in the Python 3.12 tools environment.

## 1. Mission
Build a maintainable Hindi-first TTS engine that can run locally without hosted inference, has measurable speech quality, preserves the selected speaker identity only with required permission, and can later be evaluated for offline Android deployment. CHITRA is independent from MARK 37 JARVIS; JARVIS may consume a verified release later but is not the development workspace.

## 2. Scope
In scope: research, model/runtime comparison after owner approval, local text normalization, pronunciation/G2P, voice-reference handling, provider interfaces, reusable local audio utilities, reproducible benchmarks, offline runtime evaluation, model provenance, tests and eventual approved model artifacts.

Out of scope: hosted TTS, cloud inference, online speech-generation services, silent system-TTS fallback, unreviewed speaker cloning, private voice media in Git, Android app features unrelated to speech synthesis, and claims of a custom-trained model before one exists.

**Current model/runtime state:** DEC-019 selects a Hindi-female VITS-from-random-initialization training recipe using Coqui TTS 0.22.0 as the training toolkit and gated AI4Bharat Rasa Hindi-female neutral speech as a baseline corpus. This is not a pretrained checkpoint. No model has been trained, and a local Coqui VITS adapter exists as software infrastructure, but no trained checkpoint or active speech-generation runtime exists. Maya 2 Native remains research-only under DEC-018; IndicF5 remains retired.
**Current model/runtime state:** DEC-019 selects a Hindi-female VITS-from-random-initialization training recipe using Coqui TTS 0.22.0 and the gated Rasa Hindi-female neutral corpus. This is not a pretrained checkpoint and no model has been trained. No concrete inference provider or speech-generation backend exists. Maya 2 Native remains research-only under DEC-018; IndicF5 remains retired under DEC-011.
**Current inference-backend state:** No active model candidate, adapter, model downloader or inference runtime exists in active CHITRA source. IndicF5 was retired by owner decision on 2026-12-26. DEC-019 selects a VITS training recipe only; no checkpoint exists.

## 3. Development sequence

### M0 — Repository and evidence baseline
Preserve the source JARVIS TTS research pack and provenance. Maintain project rules, requirements, architecture, registries, logs and CI. Keep only TTS-specific contracts and reusable local utilities in active source.
Exit: file tree and provenance are complete; no private media or model weights are present.

### M1 — Reproduce portable contract and utility tests
Compile the CHITRA Python package. Run unit tests for the voice contract, fail-closed provider facade, reference-audio helper, WAV diagnostics and generic evaluation runner. Fake backends must remain labelled as test doubles, not synthesizers.
Exit: CI passes on the supported Python matrix; tests do not require model weights or network access.

### M2 — Approve the first Hindi-female training recipe
The VITS-from-random-initialization recipe is selected by DEC-019. Coqui TTS 0.22.0 is a training toolkit, not a pretrained voice checkpoint; AI4Bharat Rasa is a gated Hindi-female neutral baseline corpus, not ASSET-007. This approval does not approve third-party pretrained weights or a training run; DEC-020 separately approves only local adapter software, not a trained ASSET-007 model. Maya 2 Native remains a research-only comparison. Do not restore IndicF5 or silently add a fallback.
Exit: training prerequisites, package compatibility, dataset access/rights, hardware plan, and a separately recorded run authorization are satisfied.

### M3 — Gated dataset import and VITS training
Use the pinned Rasa importer only after the owner accepts Hugging Face dataset terms and authenticates locally. Reject partial imports; verify source revision, metadata, audio hashes, licence, split integrity, transcript quality and training-use rights. Keep audio, transcripts and checkpoints private. The trainer pins Coqui TTS 0.22.0 and requires a separate Python 3.10/3.11 environment; the Python 3.12 contract-test environment must remain untouched. CPU mode is explicit and unbenchmarked; CUDA is unavailable on the latest owner-PC probe.
Exit: a reproducible, provenance-recorded checkpoint from a fully accepted training corpus. This does not by itself create a usable inference backend or prove ASSET-007 similarity.
The VITS-from-random-initialization recipe is selected by DEC-019. Coqui TTS 0.22.0 is the training toolkit, not a pretrained voice checkpoint; gated AI4Bharat Rasa Hindi-female neutral speech is the baseline corpus, not ASSET-007. This does not approve a training run or third-party pretrained weights; DEC-020 separately approves local adapter software only. Maya 2 Native remains a research-only comparison. Do not restore IndicF5 or add an automatic fallback.
Exit: access, source-data rights, corpus validation, compatible isolated environment, hardware plan and separately authorized experiment are satisfied.
### M2 — Select a deployable local inference backend
The VITS training recipe selected by DEC-019 does not satisfy this inference-runtime milestone. This milestone remains **BLOCKED pending a separate owner-approved decision**. Compare potential candidates against Hindi quality, reference-conditioning capability, complete local/offline inference, model/code/dataset terms, speaker rights, dependency closure, artifact size, desktop feasibility and Android feasibility. Do not restore IndicF5 or automatically substitute another provider.
Exit: a written decision names one candidate, source revision, licence/provenance gates, exact requirements and explicit owner approval. No downloads before this gate.

### M3 — Gated dataset import and VITS training
Import the pinned Rasa corpus only after the owner accepts Hugging Face access terms and authenticates locally. Reject partial imports; verify revision, licence, filters, transcripts, audio hashes, safe paths and train/validation/test splits. The trainer validates the complete local dataset before loading Coqui/Torch. Coqui TTS 0.22.0 requires Python >=3.9,<3.12, so use a separate Python 3.10/3.11 environment and retain Python 3.12 for contract tests. CPU execution is explicit and unbenchmarked; CUDA is blocked on the latest owner-PC probe.
Exit: reproducible, provenance-recorded checkpoint from a rights-cleared accepted corpus. A checkpoint alone does not create an inference backend or prove ASSET-007 identity.

### M4 — Voice identity and speech-quality review
Run the frozen Hindi corpus, blind listening and supporting objective diagnostics. Evaluate speaker identity separately from intelligibility, pronunciation and naturalness. Reject the candidate if identity or quality thresholds are not met.
Exit: reviewed comparison report with fixed criteria and owner acceptance.

### M5 — Hindi-only text front end
Implement and evaluate Devanagari Hindi (hi-IN) Unicode normalization, Hindi number/date/time expansion, punctuation segmentation, pronunciation lexicon and Hindi G2P. English, Hinglish, Romanized Hindi and other Indic language packs are outside the active product contract. Build regression tests for conjuncts, schwa deletion, nukta and nasalization.
Implement and evaluate Devanagari Hindi (hi-IN) normalization, number/date/time expansion, punctuation segmentation, pronunciation lexicon and G2P. Romanized Hindi, Hinglish, English and other Indic language packs are outside the active product contract. Build regression tests for conjuncts, schwa deletion, nukta and nasalization.
Exit: frozen Hindi pronunciation corpus passes.

### M6 — Robustness and prosody
Implement backend-independent settings and deterministic pause/intonation/emotion metadata first. After a candidate is separately approved, measure actual audio duration, natural pause placement, chunk continuity, audible pitch/rate/loudness/emotion controls, breath realism, cancellation, memory and thermal behavior. Add only controls that the selected backend genuinely supports.
Exit: metadata contracts pass; after backend approval, real-audio robustness and human listening quality error budgets pass.

### M7 — Runtime/mobile feasibility
Profile target hardware and Android version before selecting ONNX or another runtime. Check the complete selected model graph, operators, ABI, packaging, memory, latency, thermal and offline startup. Quantize only after measuring quality changes.
Exit: real target-device offline tests pass. Desktop tests do not satisfy this gate.

### M8 — ASSET-007 speaker adaptation
After the distinct Rasa baseline exists and is evaluated, consider adaptation to ASSET-007 only when substantially more clean same-speaker recordings are permission-cleared, sentence-aligned and human-verified. Split by recording session; preserve held-out identity data and checkpoint rollback. The current short one-session pilot is not sufficient.
Exit: independent held-out listening and objective evaluation show acceptable Hindi intelligibility, naturalness and speaker identity without leakage.
### M8 — Adaptation to ASSET-007
Consider only after the distinct Rasa baseline has been trained/evaluated and substantially more clean same-speaker ASSET-007 recordings are permission-cleared, sentence-aligned and human-verified. Split by recording session, preserve held-out identity data and retain checkpoint rollback. The current short one-session pilot is insufficient.
Exit: independent held-out listening/evaluation confirms acceptable Hindi intelligibility, naturalness and speaker identity without leakage.

### M9 — Release and downstream integration
Complete licences, privacy/security checks, provenance, reproducibility, benchmarks and rollback. Publish approved CHITRA model artifacts only after every release gate passes. Integrate into JARVIS only through its documented provider boundary and a separate reviewed change.
Exit: owner-approved versioned model release and reproducible downstream integration.

## 4. State and reporting
Every feature uses PLANNED, IMPLEMENTED, TESTED, VERIFIED, BLOCKED or RETIRED. Distinguish source contracts from actual inference. Record exact evidence; never convert missing data into a success claim.

## 5. Native Android application plan
The Android tester is a delivery surface for a future approved model, not a substitute for one. The app may be developed as a native Kotlin + Jetpack Compose shell using the mandatory Liquid Glass visual design. Until a backend receives separate owner approval and is proven end-to-end, Generate must remain unavailable; do not create fake audio or use another voice.

Android work package:
1. Build a native Kotlin + Jetpack Compose application; no web wrapper or WebView.
2. Implement Liquid Glass-only UI for Hindi text, locked ASSET-007 identity, local readiness, diagnostics and privacy.
3. Maintain private reference selection/preparation with exact-crop transcript binding and source fingerprint invalidation.
4. Do not add model downloads, weights or a model manager until a candidate and offline artifact format are approved.
5. Add an inference engine interface, but do not implement a model-specific runtime before M2 approval.
6. Build, lint and test the APK; UI build alone does not pass the model gate.
7. Verify actual offline inference on the physical target phone only after a complete approved backend exists.

### Model completion definition
CHITRA is not complete merely because an app builds or a provider interface exists. Completion requires repeatable local Hindi WAV generation from an approved pinned candidate, offline cold-start and synthesis, owner ASSET-007 listening/identity review, Hindi frontend and quality acceptance, reliability/performance evidence, and documented artifact provenance. A custom CHITRA-trained checkpoint is a separate optional milestone and cannot be claimed without actual training and held-out evaluation evidence.

### Google AI Studio handoff
Use Google AI Studio Build mode only as a code-generation/build environment. Do not upload private ASSET-007 audio or transcript. App inference must remain local/offline and disabled until the future backend approval gate is met.

## M1.5 — Private voice dataset curation foundation
Implement a local-only intake helper that converts VAD segments into the current mono 24 kHz PCM-16 working format, records a local manifest and emits a human transcript template. Keep all media, exact transcripts and private hashes outside Git. The first pilot is four VAD windows totaling 34.29 seconds; it is unannotated, has no train/validation/test split and is not training-ready. Do not run ASR, adaptation or training automatically.

Exit: local manifest/audio integrity checks pass; human transcripts, additional permission-cleared sessions, speaker-rights review and a future separately approved model remain independent gates.
## 2026-12-26 — M5 language frontend foundation update

A dependency-free, model-agnostic frontend has been added under prototype/python/chitra_tts/language. It provides Unicode normalization, conservative script detection, basic Hindi/English locale-aware number expansion, ISO date and clock-time expansion, common currency/percent/symbol handling, punctuation-preserving sentence segmentation, Hindi Devanagari IPA approximations, and a starter English pronunciation lexicon with explicit unknown-word reporting.

State: IMPLEMENTED in source; automated CI verification pending. This is a partial M5 foundation, not completion of Hindi G2P, full English pronunciation, Romanized Hindi, broad multilingual support, native-speaker evaluation or TTS integration. The current no-approved-model/no-synthesis boundary remains unchanged. See LANGUAGE_FRONTEND.md and DEC-013.

## M5 frontend CI verification — 2026-12-26

The first language frontend source batch passed GitHub Actions run #28: compile checks plus 54 unit tests on each of Python 3.10 and 3.12. This confirms the current dependency-free frontend and existing contract tests. M5 remains PARTIAL: full Hindi G2P, reviewed English pronunciation coverage, Romanized Hindi, additional locale packs and native-speaker evaluation are not complete. The repository still has no approved TTS backend, so no speech inference is claimed.

## Transcript annotation and training gate update — 2026-12-26

A provisional Hindi/Hinglish transcript draft has been retained in the owner's private dataset package from wording previously supplied in chat. No independent audio-to-text verification or forced alignment was performed; all four entries remain `verified: false`. The dataset helper now preserves unverified draft wording separately from the `text` field that is reserved for verified labels.

The pilot remains 34.29 seconds across four coarse VAD windows from one session. It is not enough to start a meaningful TTS training/fine-tuning run, cannot be split session-safely, and lacks predeclared data acceptance thresholds and training-specific rights review. No model candidate is approved. TTS model training remains BLOCKED; do not run a random or placeholder trainer.
## Owner-approved Hindi-only product scope — 2026-12-26

CHITRA is now strictly monolingual Hindi (hi-IN). English, Hinglish, Romanized Hindi, multilingual routing and other language packs are out of product scope. The owner has approved designing and implementing CHITRA-owned Hindi-only frontend and model components without importing a third-party model checkpoint. Indic NLP is reference material for language-processing functionality, not a speech model. IndicF5 remains retired. See docs/HINDI_ONLY_TTS_BLUEPRINT.md.

The Hindi normalizer, G2P metadata and PreparedHindiRequest are now connected to VoiceKit. The frontend is partial and the repository still has no acoustic model, vocoder or real inference backend. The current private ASSET-007 intake is not sufficient for training; human transcript verification, more permission-cleared sessions, session-aware splits and training-specific speaker-rights review remain blocking gates.


## M5 language frontend v2 update — 2026-12-26

The dependency-free language frontend now has a wider partial foundation: Hindi lexical schwa/conjunct/nukta/nasal regressions, cautious Romanized-Hindi conversion, English starter dictionary/number routing, and starter Marathi/Bengali/Tamil G2P packs. These are text/IPA preparation paths, not synthesized multilingual speech or complete locale support. Native-speaker and held-out language reviews remain pending. IPA is not passed to VoiceKit or any future model without a separate accepted input contract.

## Training infrastructure preparation — 2026-12-26

A read-only Python/CPU/RAM/storage/NVIDIA/PyTorch/CUDA host inventory and isolated optional audio/data tools profile are available. This does not install a training stack, select a model, download weights, authorize speaker use or create a training run. Host-specific checks and model/data/rights approval remain separate gates.

## 2026-12-26 — M6 natural voice planning foundation

Implemented a dependency-free ProsodySettings request contract and plan_prosody metadata planner. The layer preserves exact input text, assigns punctuation-aware intonation, creates adjustable pause events, supports global/per-segment emotion hints, carries existing pitch/rate controls and exposes loudness metadata. Optional breath-placement markers are disabled by default and never generate audio. The 12-test prosody module passed local verification and GitHub Actions on Python 3.10/3.12. The no-backend gate remains unchanged.


Final combined-branch verification: GitHub Actions run #56 passed the Python 3.10/3.12 compile and dependency-free unit-test matrix after synchronizing the Natural Voice changes with the latest main commit. Actual synthesis remains blocked.

## M2.1 — Owner-approved Hindi-female baseline training path (2026-12-26)

The owner directed that the first model be Hindi-only and female; English and other languages are deferred. DEC-019 records this scope. The chosen first training route is VITS from random initialization, using only female Hindi neutral rows from AI4Bharat Rasa (CC-BY-4.0) and Coqui TTS 0.22.0 as an optional local training toolkit.

The source repository is gated on Hugging Face. The owner must accept its access conditions and provide a local read token before audio can be imported. The importer pins a source revision, filters language/gender/style, creates a deterministic validation subset from train, preserves official test separately, and records SHA-256 hashes. Partial imports are rejected by the trainer.

The Rasa speaker is a separate studio female voice, not ASSET-007. It is suitable for a Hindi-female baseline, not for claiming owner voice identity. ASSET-007 adaptation requires additional clean, verified recordings from the same female speaker and separate session-disjoint evaluation.

State: training path IMPLEMENTED on main; source import BLOCKED pending gated access; checkpoint NOT TRAINED; real inference NOT AVAILABLE. No hosted TTS API is used.
## 2026-12-26 — Owner scope correction: Hindi only

The active CHITRA language frontend is **Hindi (hi-IN) only**, accepting Devanagari input. Romanized Hindi, Hinglish, English, Marathi, Bengali and Tamil are deferred. The earlier English dictionary was limited and the Romanized-Hindi fallback was approximate; exposing them would risk unreliable pronunciation. The current source reports Latin-script tokens in Hindi text as unsupported rather than guessing. Devanagari is shared across languages, so script detection alone does not prove the language is Hindi.

M5 now focuses on Hindi normalization, lexicon coverage, schwa behavior, conjuncts, nukta, nasalization, native-speaker review and held-out pronunciation evaluation. Fresh CI is required for this Hindi-only source state; previous multilingual v2 CI is historical and does not validate these changes.
## 2026-12-26 — Model-neutral inference orchestration foundation

Added a provider-neutral Python inference façade for request validation, complete WAV structural checks, synthesis/real-time-factor metrics, optional ordered PCM streaming, first-audio timing, local runtime attestation and load/unload/stop lifecycle hooks. Streaming is pull-based and opt-in; it never falls back to complete generation.

The façade has no default provider and no model-specific dependency. It requires the existing ASSET-007 identity, offline-only status and rights-verification contract, plus a loaded runtime whose artifact manifest has a SHA-256 and whose adapter attests that all files were checked offline. The adapter—not the façade—must compute and verify those actual file hashes.

State: source foundation IMPLEMENTED; CI verification pending. This is not a real TTS model and does not generate audio without an approved provider. M2 remains BLOCKED pending a separate written owner-approved model decision; M3 real local WAV inference remains BLOCKED until M2 passes.


## Inference orchestration CI result — 2026-12-26

GitHub Actions run #59 passed the compile and dependency-free contract-test jobs on Python 3.10 and Python 3.12 for PR #14. The model-neutral orchestration source is now TESTED. Actual speech generation, stream latency, provider artifact verification, ASSET-007 review and local-device inference remain BLOCKED until an approved real provider is implemented.

## 2026-12-26 — DEC-018 external candidate screen (Maya 2 Native)

The owner approved a documentation/source evaluation of Maya 2 Native only. The research report identifies a Hindi and reference-audio/exact-transcript conditioning path, but also records its Linux/CUDA requirement, approximate voice-clone similarity, undisclosed training dataset identities, incomplete natural-voice controls and the lack of a human naturalness study.

This screening does not supersede the CHITRA-owned Hindi-only VITS direction or authorize a third-party checkpoint, code import, download, dependency installation, runtime adapter, ASSET-007 conditioning, training or inference. CHITRA's active runtime remains None. The next gate is a separate written adoption decision after owner-PC hardware, exact artifact revisions/hashes, licences/data provenance, ASSET-007 rights/reference transcript and offline inference feasibility are verified. See DEC-018 and docs/RESEARCH/MAYA2_NATIVE_EVALUATION_2026-12-26.md.


## Active-state reconciliation (2026-12-26)

For current milestones and machine-specific status, use [ROADMAP.md](ROADMAP.md) and [TRAINING_INFRASTRUCTURE.md](TRAINING_INFRASTRUCTURE.md). Historical appended notes below are preserved for audit and may describe earlier, superseded states. The current product contract is Hindi (hi-IN), Devanagari only. The current training recipe is the VITS-from-random-initialization path in DEC-019; its actual import/training gates remain closed. The owner PC has no reported NVIDIA GPU and no PyTorch in the contract/tools environment. The pinned TTS 0.22.0 training environment must be Python 3.10/3.11 and separate from the Python 3.12 contract environment. No checkpoint or real speech backend exists.
## 2026-12-26 — Local backend and model readiness reconciliation

DEC-019 now authorizes a Hindi-female VITS-from-random-initialization baseline training recipe using the gated Rasa Hindi female-neutral corpus and local Coqui TTS 0.22.0. The Rasa speaker is separate and is not ASSET-007. The owner must accept Hugging Face access conditions and authenticate locally; no Rasa audio import or training completion is claimed.

DEC-020 authorizes a local-only Coqui VITS inference adapter for a separately prepared, rights-cleared ASSET-007 hi-IN checkpoint. Backend source, local model-pack manifest helper and permission declaration template are merged in main through PR #25. The adapter does not load a Rasa baseline speaker as the target voice.

Current execution status: main CI run #115 passes 162/162 dependency-free tests on Python 3.10 and 3.12. Backend tests use a fake synthesizer; the Coqui runtime/model pack was not executed. No ASSET-007 acoustic checkpoint exists and no real WAV has been generated. The existing 34.29-second ASSET-007 pilot with unverified transcript drafts is not training-ready. Do not start training or report model quality until the required larger verified dataset, session-safe split, permission evidence and local compute are available.
## Current-state reconciliation — 2026-12-26

The authoritative milestone snapshot is [ROADMAP.md](ROADMAP.md); current host facts and commands are in [TRAINING_INFRASTRUCTURE.md](TRAINING_INFRASTRUCTURE.md). Historical appended notes below are retained for audit and may describe superseded intermediate states. The active language contract is Devanagari Hindi (hi-IN) only. DEC-019's VITS recipe is approved, but Rasa import/training have not run. The owner's Python 3.12 `.venv-training` is for contracts/tools; the pinned TTS 0.22.0 recipe requires a separate Python 3.10/3.11 venv. The owner PC reports no NVIDIA GPU and no PyTorch in the current venv. No checkpoint, real WAV synthesis or inference provider exists.


## Current local backend status — 2026-12-26

PR #25 merged the local Coqui TTS 0.22.0 VITS adapter and offline Hindi WAV CLI. The implementation is software infrastructure only: it loads a locally supplied ASSET-007 checkpoint after the Hindi-only model config, permission declaration and model artifact SHA-256 manifest pass. No cloud API, model downloader or speaker fallback exists.

The active synthesis runtime remains NONE. No ASSET-007 checkpoint or complete permission-evidence pack is available in this repository session, and the private pilot still contains 34.29 seconds from one session with word-level alignment not yet verified. The Rasa Hindi-female-neutral baseline is a separate speaker, not the target voice. No actual neural inference or generated sample has been tested.


## Latest CI and runtime state — 2026-12-26

Main commit `43355f65ac7599f9344353ea2009ab2893e6c93c` adds local VITS pack/manifest hardening. Actions run #119 passed compile and 168/168 dependency-free contract tests on Python 3.10 and 3.12. The local Coqui VITS adapter/CLI remain software-only until an approved ASSET-007 pack and compatible local runtime are supplied. No trained target checkpoint or genuine generated WAV is available; the active synthesis runtime remains NONE.
