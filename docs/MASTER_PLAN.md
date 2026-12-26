# MARK 39 — CHITRA TTS MODEL Master Plan

Snapshot: 2026-12-26  
Status: Hindi-female VITS from-scratch training path approved and implemented as scripts; gated corpus import and actual training have not run; no checkpoint or synthesis backend exists.

## 1. Mission
Build a maintainable Hindi-first TTS engine that can run locally without hosted inference, has measurable speech quality, preserves the selected speaker identity only with required permission, and can later be evaluated for offline Android deployment. CHITRA is independent from MARK 37 JARVIS; JARVIS may consume a verified release later but is not the development workspace.

## 2. Scope
In scope: research, model/runtime comparison after owner approval, local text normalization, pronunciation/G2P, voice-reference handling, provider interfaces, reusable local audio utilities, reproducible benchmarks, offline runtime evaluation, model provenance, tests and eventual approved model artifacts.

Out of scope: hosted TTS, cloud inference, online speech-generation services, silent system-TTS fallback, unreviewed speaker cloning, private voice media in Git, Android app features unrelated to speech synthesis, and claims of a custom-trained model before one exists.

**Current backend state:** No active model candidate, adapter, model downloader or inference runtime exists in active CHITRA source. IndicF5 was retired by owner decision on 2026-12-26. No alternative is selected.

## 3. Development sequence

### M0 — Repository and evidence baseline
Preserve the source JARVIS TTS research pack and provenance. Maintain project rules, requirements, architecture, registries, logs and CI. Keep only TTS-specific contracts and reusable local utilities in active source.
Exit: file tree and provenance are complete; no private media or model weights are present.

### M1 — Reproduce portable contract and utility tests
Compile the CHITRA Python package. Run unit tests for the voice contract, fail-closed provider facade, reference-audio helper, WAV diagnostics and generic evaluation runner. Fake backends must remain labelled as test doubles, not synthesizers.
Exit: CI passes on the supported Python matrix; tests do not require model weights or network access.

### M2 — Select a future local model candidate
This milestone is **BLOCKED pending a separate owner-approved decision**. Compare potential candidates against Hindi quality, reference-conditioning capability, complete local/offline inference, model/code/dataset terms, speaker rights, dependency closure, artifact size, desktop feasibility and Android feasibility. Do not restore IndicF5 or automatically substitute another provider.
Exit: a written decision names one candidate, source revision, licence/provenance gates, exact requirements and explicit owner approval. No downloads before this gate.

### M3 — Controlled artifact acquisition and first offline inference
Begin only after M2 approval. Verify source, access terms, model/code/data permissions, dependency closure, exact artifact revisions and SHA-256. Acquire artifacts deliberately, then demonstrate cold-start and synthesis with network disabled. Keep reference media/transcripts/outputs private.
Exit: repeatable valid Hindi WAV generation in offline mode. This proves candidate inference only, not speaker similarity or release quality.

### M4 — Voice identity and speech-quality review
Run the frozen Hindi corpus, blind listening and supporting objective diagnostics. Evaluate speaker identity separately from intelligibility, pronunciation and naturalness. Reject the candidate if identity or quality thresholds are not met.
Exit: reviewed comparison report with fixed criteria and owner acceptance.

### M5 — Hindi text front end
Implement Unicode normalization, number/date/time expansion, punctuation segmentation, pronunciation dictionary and G2P. Build regression tests for conjuncts, schwa deletion, nukta, nasalization and mixed Hindi-English text.
Exit: frozen Hindi pronunciation corpus passes.

### M6 — Robustness and prosody
Implement backend-independent settings and deterministic pause/intonation/emotion metadata first. After a candidate is separately approved, measure actual audio duration, natural pause placement, chunk continuity, audible pitch/rate/loudness/emotion controls, breath realism, cancellation, memory and thermal behavior. Add only controls that the selected backend genuinely supports.
Exit: metadata contracts pass; after backend approval, real-audio robustness and human listening quality error budgets pass.

### M7 — Runtime/mobile feasibility
Profile target hardware and Android version before selecting ONNX or another runtime. Check the complete selected model graph, operators, ABI, packaging, memory, latency, thermal and offline startup. Quantize only after measuring quality changes.
Exit: real target-device offline tests pass. Desktop tests do not satisfy this gate.

### M8 — Optional speaker adaptation or custom training
Consider only when a separately approved pretrained baseline demonstrably fails agreed thresholds. Obtain sufficient permission-cleared, transcribed and correctly split data. Preserve train/validation/held-out sets, checkpoint provenance and rollback.
Exit: held-out tests show improvement without identity drift or reduced intelligibility. Training is never assumed or automatic.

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


## 2026-12-26 — Local backend and model readiness reconciliation

DEC-019 now authorizes a Hindi-female VITS-from-random-initialization baseline training recipe using the gated Rasa Hindi female-neutral corpus and local Coqui TTS 0.22.0. The Rasa speaker is separate and is not ASSET-007. The owner must accept Hugging Face access conditions and authenticate locally; no Rasa audio import or training completion is claimed.

DEC-020 authorizes a local-only Coqui VITS inference adapter for a separately prepared, rights-cleared ASSET-007 hi-IN checkpoint. Backend source, local model-pack manifest helper and permission declaration template are now implemented on the feature branch / PR #25. The adapter does not load a Rasa baseline speaker as the target voice.

Current execution status: local backend contract tests pass in the Python 3.10/3.12 CI matrix, but the full run #88 has two unrelated Rasa dataset-validator assertion failures. No Coqui runtime/model pack was available, no ASSET-007 acoustic checkpoint exists, and no real WAV was generated. The existing 34.29-second ASSET-007 pilot with unverified transcript drafts is not training-ready. Do not start training or report model quality until the required larger verified dataset, session-safe split, permission evidence and local compute are available.
