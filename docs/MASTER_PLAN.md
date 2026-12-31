## CHI-129 — incoming local Hindi TTS research intake (2026-12-30)

- Added [incoming local Hindi TTS and voice-cloning research](RESEARCH/LOCAL_HINDI_TTS_VOICE_CLONING_RESEARCH_2026-12-30.md) as a structured digest of owner-supplied material.
- This is evidence intake only. It does not approve VoxCPM2, Qwen3-TTS, Indic-Speak or any other external model, and does not modify the model registry, requirements, training authorization, speaker identity, licence gates or implementation plan.
- DEC-022 remains authoritative: CHITRA's approved direction is its own incrementally implemented VITS-inspired architecture with random initialization and no third-party TTS source/pretrained TTS weights. Reconsideration requires a separate written owner-approved decision.
- All agents and contributors must complete the CHI-129 research-first gate in `AGENTS.md` before every task.

---

## Latest execution update — 2026-12-27 (CHI-126)

- Branch `fix/chi126-full-model-tests-and-pending-gates-20261227` repairs the `main` CI failure in `test_chitra_full_model_and_trainer.py` by adding `_tiny_config` and `_make_samples` plus missing local imports in `test_exact_resume_matches_uninterrupted_run` and `test_resume_rejects_mismatched_batch_size`, and adds `test_synthesize_chitra_custom_cli_runs_end_to_end`.
- Created `docs/PENDING_GATES.md` and `docs/superpowers/plans/2026-12-27-complete-chitra-custom-tts-and-pending-gates.md` to explicitly separate verified local software/synthetic execution from owner-gated GPU training, held-out listening review, ASSET-007 data/rights remediation, and Android/device testing.

---
## Latest execution update — 2026-12-27 (CHI-124)

- Branch `fix/chi124-exact-resume-and-cli-json-20261227` implements exact checkpoint resume in `ChitraTrainer` (`batch_cursor`, `batch_size` validation, and `torch`/CUDA/sample-generator RNG state persistence, remaining backward-compatible with pre-CHI-124 checkpoints such as `step-0000500.pt`).
- `test_chitra_full_model_and_trainer.py` adds exact-resume equivalence and `batch_size`-mismatch tests and updates `test_synthetic_smoke_cli_runs_end_to_end` to decode streamed `train_step` JSON lines plus the final summary JSON payload.
- Dependency-free local checks (`compileall` and `unittest`: 374 discovered, 18 torch-dependent skipped) passed; full PyTorch CI verification runs on the PR.

---
## Latest execution update — 2026-12-27 (CHI-123)

- PRs #134–#137 (CHI-119 through CHI-122) are merged; main baseline is 147544fd86b4da52f9210577a1c13657f4b85a16.
- Owner-provided Colab evidence confirms 10,694 training entries, 559 validation entries, and 5,466,850 train-only acoustic frames at 22,050 Hz / 80 mel channels.
- A private step-500 experimental checkpoint is integrity-verified and safely loadable with both optimizer states. Metrics reached step 675, but no checkpoint after step 500 exists.
- Current checkpoint resume is not exact: batch cursor, batch size and RNG state are not saved/restored; fit restarts batch iteration at the saved epoch boundary. Exact resumability is a prerequisite for continuing the same run without replay.
- Main Python contract and neural component workflows pass; full custom trainer workflow fails its synthetic CLI JSON parsing test on Python 3.11/3.12 because progress JSON lines precede final JSON stdout.
- No reviewed WAV, naturalness/quality result, ASSET-007 checkpoint, production inference or Android inference is established. All private artifacts remain in Drive, not Git.
- Canonical evidence: docs/LOGS/CHI-123-REAL-DATA-TRAINING-AUDIT.md. The older CHI-094 and earlier execution notes below are retained as historical snapshots.

---
## Current execution update — 2026-12-27 (CHI-094 continuation)

- **Audited main base:** `ad5ff6b122191e6868c2a9621b94030c126de2aa`; main CI [run #228](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52050332608) passed editable installation, compile and 271/271 tests on Python 3.10 and Python 3.12.
- **CHI-094 / PR #107:** latest PR head `52fc1e7561b2415a8df12656d174f46fb1f1230c`; its source/test head `40a2bc1831d08971beb256137a838dab219146f3` passed [run #240](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52052023915): editable install, compile and **298/298 dependency-free tests** on both Python 3.10 and Python 3.12. The later PR head commit only updates documentation/audit records.
- The estimator retains the owner-requested default planning assumption of FP32 parameters (4 bytes), same-width FP32 gradients (4 bytes), and two FP32 Adam moments (8 bytes) — 16 bytes per parameter total. It also supports caller-supplied workspace, safety factor, activation memory and available-memory comparison; no peak/capacity verdict is emitted without activation memory.
- The PCM estimator uses Decimal/integer duration arithmetic, rounds a partial sample-frame upward, and reports raw uncompressed payload plus a configurable storage margin. The optional JSON report uses exclusive-create semantics and never overwrites an existing file.
- The estimator is architecture-neutral and uses only caller-supplied assumptions. It does not probe hardware, inspect private data, install a runtime, estimate throughput or start training.
- **Model status remains NOT TRAINED:** CHI-093 remains a research proposal; no CHITRA-owned neural acoustic model/vocoder, trained checkpoint, loaded synthesis runtime or genuine CHITRA-generated WAV exists.
- Rasa import/training and ASSET-007 remain separately blocked by owner dataset, data-quality, speaker-rights and compute/runtime gates. No private recording, transcript, token, model weight or checkpoint was accessed by CHI-094.
- PR #107 remains open for owner review; this commit records test evidence and documentation only. The owner must merge it after review.

# Current execution state — 2026-12-27 (after PRs #103–#106)

**Audited main base:** ad5ff6b122191e6868c2a9621b94030c126de2aa. **Latest main CI:** [run #228](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52050332608) — successful; Python 3.10 and 3.12 both completed editable install, compile and dependency-free tests.

- PRs #103 (CHI-090 strict summary counts), #104 (CHI-091 importer privacy), #105 (CHI-092 documentation reconciliation) and #106 (CHI-093 architecture research) are merged.
- CHI-093 is a research proposal recommending evaluation of a small custom VITS-inspired joint acoustic model with a CHITRA-owned waveform generator; it has **not** approved a final architecture or model graph. The FastSpeech-2-style alternative remains documented.
- No CHITRA-owned neural acoustic model or vocoder implementation, trained checkpoint, loaded synthesis runtime or genuine CHITRA-generated WAV exists. Existing Coqui-based scripts/adapters are separate baseline/runtime infrastructure, not the finished in-house model.
- Rasa data import and training remain unperformed. ASSET-007 remains blocked by insufficient one-session pilot duration, inventory/transcript/alignment and rights gates. No private dataset, token, recording or model artifact was accessed by this task.
- CHI-094 adds an architecture-neutral resource estimator driven only by caller-supplied numeric assumptions. It does not select an architecture, inspect data or hardware, install dependencies or run training.
- The passing run #228 verifies the main base only. CHI-094 source changes require their own PR CI before being marked tested.


## CHI-094 — architecture-neutral resource planning utility

This task adds a dependency-free estimate layer to make the next compute/data feasibility review reproducible without selecting a neural graph. It reports arithmetic from user-entered parameter, optimizer, activation and audio-format assumptions. Activation-inclusive peak and capacity verdicts are omitted unless the caller supplies activation and available-memory values. No architecture, runtime or dataset is chosen; no training is started. The next architecture-specific source milestone remains gated on explicit owner approval of CHI-093.

# Authoritative status — 2026-12-26

# Current authoritative snapshot — 2026-12-27 (supersedes older current-main snippets below)

**Current main head:** `760e4882d0cdf3deb2b7c3851af14b2a5b41deda`.

### Recently merged work

- **CHI-087 / PR #100** merged by the owner at 2026-12-26 20:35:48 UTC as `fbb9920497e89afd1abb588995c3f62e9d6b3f1f`. CPU-only VITS smoke now applies a deterministic cap of 8 training and 2 validation samples to the lists passed to Coqui Trainer; CUDA preserves all loaded samples. Codex reviewed source commit `39891aa` and reported no major issues or unresolved findings. PR head CI #208 passed 265/265 tests on Python 3.10 and 3.12; merge CI #216 passed both matrix jobs.
- **CHI-088 / PR #99** merged by the owner at 2026-12-26 20:36:02 UTC as `a465d0de77f73218dbc3d2c37a1f00397463724c`. Its strict private-dataset manifest validation and synthetic tests were confined to `private_dataset.py` and `test_private_dataset.py`. PR CI #195 passed 264/264 tests on Python 3.10 and 3.12; merge CI #217 passed both matrix jobs.
- **CHI-090 / PR #102** merged test-first at 2026-12-26 20:37:37 UTC as `760e4882d0cdf3deb2b7c3851af14b2a5b41deda`. This merge contained the new strict import-summary count tests before their production validator, so main Actions runs #218–#220 failed on eight targeted invalid-value subcases. C2's follow-up **PR #103** now contains the matching `rasa_dataset.py` implementation; Actions run #221 passed 269/269 tests on Python 3.10 and Python 3.12. PR #103 is open and awaits owner review/merge.

### Current main and acceptance state

- Main's latest push CI at this snapshot is [run #220](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52005334810), which failed due to the CHI-090 test-first merge described above. The implementation fix is green on PR #103 but is not yet in main.
- CHITRA's acoustic model and vocoder remain **NOT IMPLEMENTED**. The in-house blueprint's Hindi phone encoder, duration/prosody module, acoustic decoder, vocoder and local inference adapter are design boundaries, not trained neural model components.
- No gated Rasa corpus has been imported; no VITS training run or checkpoint exists; no genuine CHITRA-generated WAV or loaded synthesis runtime is available.
- ASSET-007's current private pilot remains insufficient for training/adaptation: one source session, approximately 34.29 seconds, estimated word timings, transcript/phonetic QA and rights/provenance gaps. Do not train from it.
- The owner-PC preflight remains the last recorded evidence: no NVIDIA/CUDA or PyTorch in the contract environment; the pinned Coqui TTS 0.22.0 profile requires an isolated Python 3.10/3.11 environment and has not been verified on native Windows.
- The next model milestone must be a small, reproducible design/prototype and compute/data feasibility review for CHITRA-owned acoustic-model/vocoder components. Do not silently replace the active Hindi-only/from-scratch decisions, import third-party source/weights, start training, or build Android before the existing rights/data/runtime gates pass.

### Active privacy task — CHI-091

C2 owns PR #104 to stop rejected private transcript fragments from being serialized or printed via Rasa import exception messages. Exact paths are `prototype/python/scripts/import_rasa_hindi_female.py`, new `rasa_import_safety.py`, and `test_rasa_import_safety.py`. The implementation now records only fixed error categories. PR run #224 passed package install, compile and both focused privacy tests on Python 3.10 and 3.12; the full suite failed only eight CHI-090 summary-count cases still present on main. After PR #103 is merged, C2 must replay on a fresh main branch and run the full suite again. This task is synthetic-test-only and no private Rasa corpus/token is used. Keep its code paths separate from CHI-092 documentation work.

### Coordination source of truth

- Current exclusive task paths and contributor state: [WORKSTREAM_BOARD.md](COORDINATION/WORKSTREAM_BOARD.md) and [DEVELOPMENT_TASK_OWNERSHIP.md](REGISTRIES/DEVELOPMENT_TASK_OWNERSHIP.md).
- CHI-092 reconciles the post-merge coordination and append-only history after PRs #100 and #99 in [draft PR #105](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/105). CHI-090's production fix remains separately owned by C2 in PR #103; CHI-091's importer redaction task is separately owned by C2 in PR #104 and its focused tests pass, while the full suite awaits CHI-090 integration.

---


**Current main:** `172fe13ea4c3af66037801ce1a0066ba18de3691` (PR #75 documentation-only merge). The latest source CI is [run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755), testing source commit `66f3126f98bfef346f8310c0d40fbbf12894285f`: editable package installation, compile and **216 dependency-free tests on each of Python 3.10 and 3.12** passed. PR #75 changed documentation only and did not trigger another source CI run.

PR #63 (CHI-080) adds INR rupees/paise wording, precision-preserving decimals, leading-zero identifier pronunciation and natural zero-padded date/time normalization. PR #72 (CHI-081) fixes negative INR values with more than two fractional digits so the negative marker appears exactly once; regression tests cover `₹-1.234` and `₹-0.005`. CHI-079's Coqui 0.22.0 tokenizer preflight remains merged (PR #62), with tests using a Coqui-compatible fake tokenizer.
**Latest main:** `93a886b750fd1a38ee825a5b397be1ade4563f58`. **CI run #163** passed editable package installation, compile and **216 dependency-free tests on each of Python 3.10 and 3.12**. PR #63 added Hindi INR/paise wording, precision-preserving decimals, leading-zero identifier pronunciation and natural zero-padded time/date normalization. PR #72 corrected a duplicate negative marker for negative INR values with more than two fractional digits; tests cover `₹-1.234` and `₹-0.005`.

CHI-079's Coqui 0.22.0 tokenizer preflight is merged (PR #62). Its CI uses a Coqui-compatible fake tokenizer; the pinned real Coqui tokenizer has not yet run against the gated owner's corpus. No Rasa import, neural training, checkpoint, loaded model or genuine speech output exists. The Coqui adapter is local software only and does not stream. The 34.29-second ASSET-007 pilot remains insufficient for training/adaptation.
**Latest main:** `3faa75155e56763763ddb2fc9373e45d8de9fcdf`. **CI run #160** passed editable package installation, compile and 214 dependency-free tests on each of Python 3.10 and 3.12. PR #63 added Hindi INR/paise wording, leading-zero identifier pronunciation and natural zero-padded time/date normalization. CHI-079's Coqui tokenizer preflight is merged (PR #62 / `e0e7e0a`) and validates the approved Hindi vocabulary, OOVs, blank IDs and token bounds before VITS construction.

The tokenizer suite uses a Coqui-compatible fake; the actual TTS 0.22.0 tokenizer has not yet run against the owner's gated corpus. No Rasa import, neural training, checkpoint, loaded model or genuine speech output exists. The Coqui adapter is local software only and does not stream. The 34.29-second ASSET-007 pilot remains insufficient for training/adaptation.
**Latest main verification:** commit `3faa75155e56763763ddb2fc9373e45d8de9fcdf` (PR #63 merged). Main CI [run #160](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51978455567) passed editable package installation, compile and **214 tests on each of Python 3.10 and 3.12**. PR #63 improves Hindi INR rupees/paise and leading-zero identifier normalization without rounding away precision. CHI-079's Coqui 0.22.0 tokenizer preflight remains merged (PR #62); its unit tests use a fake tokenizer. The pinned real Coqui tokenizer has not yet been run against the gated owner's corpus. No Rasa import, neural training, checkpoint or genuine speech output exists.
**Current main documentation commit:** `93a886b750fd1a38ee825a5b397be1ade4563f58` (PR #74; documentation snapshot). **Latest source commit:** `66f3126f98bfef346f8310c0d40fbbf12894285f` (PR #72). Main CI [run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755) passed **216 dependency-free tests on each of Python 3.10 and 3.12**. PR #72 (CHI-081) fixes the negative marker for INR decimals beyond paise; regression tests cover `₹-1.234` and `₹-0.005`. PR #63 (CHI-080) adds rupees/paise, leading-zero identifier and padded date/time normalization. CHI-079's Coqui 0.22.0 tokenizer preflight is tested with a fake tokenizer; real gated Coqui/corpus validation has not run. No Rasa import, VITS training, checkpoint or genuine speech output exists.
**Main baseline audited for this docs sync:** `172fe13ea4c3af66037801ce1a0066ba18de3691` (after PR #75). **Latest source commit:** `66f3126f98bfef346f8310c0d40fbbf12894285f` (PR #72). Main CI [run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755) passed **216 dependency-free tests on each of Python 3.10 and 3.12**. PR #72 / CHI-081 fixes the negative marker for INR decimals beyond paise; regression cases cover `₹-1.234` and `₹-0.005`. PR #63 / CHI-080 adds rupees/paise, leading-zero identifier and padded date/time normalization. CHI-079's Coqui 0.22.0 tokenizer preflight is tested with a fake tokenizer; real gated Coqui/corpus validation has not run. No Rasa import, VITS training, checkpoint or genuine speech output exists.

The pinned real Coqui tokenizer has not yet run against the owner's gated corpus. No Rasa import, neural training, checkpoint, loaded model or genuine speech output exists. The Coqui adapter is local software only and does not stream. The 34.29-second ASSET-007 pilot remains insufficient for training/adaptation.

### Historical verification notes

# MARK 39 — CHITRA TTS MODEL Master Plan

**Snapshot:** 2026-12-26  
**Product:** Hindi (hi-IN), Devanagari only, local/offline synthesis.  
Historical baseline snapshot: initial project/status evidence is retained in the append-only logs. Current main commit and current CI evidence are listed in the authoritative status block above.

## 1. Mission
Build a maintainable Hindi-first TTS engine that can run locally without hosted inference, has measurable speech quality, preserves the selected speaker identity only with required permission, and can later be evaluated for offline Android deployment. CHITRA is independent from MARK 37 JARVIS; JARVIS may consume a verified release later but is not the development workspace.

## 2. Scope
In scope: research, model/runtime comparison after owner approval, local text normalization, pronunciation/G2P, voice-reference handling, provider interfaces, reusable local audio utilities, reproducible benchmarks, offline runtime evaluation, model provenance, tests and eventual approved model artifacts.

Out of scope: hosted TTS, cloud inference, online speech-generation services, silent system-TTS fallback, unreviewed speaker cloning, private voice media in Git, Android app features unrelated to speech synthesis, and claims of a custom-trained model before one exists.


## Current source/runtime status — authoritative snapshot (2026-12-26)

- Hindi language scope: `hi-IN` Devanagari only; English, Romanized Hindi and Hinglish remain unsupported.
- Text and inference software: normalization (including INR rupees/paise and leading-zero identifiers), Hindi G2P metadata, one-pass prepared-request handling, fail-closed provider contracts and WAV CLI are in main.
- Baseline training: DEC-019 selects VITS from random initialization for the separate Hindi-female-neutral Rasa baseline. Rasa audio is gated and has not been imported; training has not run.
- Target-speaker inference software: DEC-020's local Coqui TTS 0.22.0 VITS adapter is implemented. It validates a local ASSET-007 pack, permission declaration and artifact hashes before loading.
- Active speech runtime: **NONE**. No trained Rasa checkpoint or ASSET-007 checkpoint is present; no real model WAV has been generated or listened to.
- ASSET-007 data: 34.29 seconds of four VAD windows from one session; transcript word times remain estimated/not-for-training. More recordings, exact transcript/alignment review and purpose-specific rights evidence are required.
- Supported adapter controls are limited to rate scaling, planned pauses and loudness gain. Pitch shift, non-neutral emotion, breath synthesis and streaming are rejected/unsupported.
- Android: no native app, APK or offline-device test. Work begins after desktop model and real-inference acceptance.

GitHub Actions run #163: Python 3.10 — 216/216 PASS; Python 3.12 — 216/216 PASS. Package metadata install, compile and dependency-free unit tests all succeeded.
GitHub Actions run #160: Python 3.10 — 214/214 PASS; Python 3.12 — 214/214 PASS. Package metadata install, compile and dependency-free unit tests all succeeded.
GitHub Actions run #163: Python 3.10 — 216/216 PASS; Python 3.12 — 216/216 PASS. Both matrix jobs completed successfully.

Historical milestone notes below are retained for audit. Where an older appended note says that no adapter/provider source exists, use this current snapshot and the Model Registry as the current state.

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

## Mission and current truth

Build a genuine Hindi TTS model and private local inference path without hosted speech APIs or fallback voices. Preserve ASSET-007 identity and source rights. Do not claim completion from contracts, fake backends, metadata, or test WAVs.

Current facts:
- Hindi-only text frontend, diagnostic G2P, VoiceKit/inference contracts, prosody metadata, WAV diagnostics, private VAD helper, Rasa integrity gate, VITS training entrypoint and local Coqui VITS adapter/CLI are in source.
- DEC-019 selects VITS from random initialization for a Hindi-female-neutral **Rasa baseline**. Its gated data have not been imported; training has not run; no baseline checkpoint exists.
- DEC-020 provides optional local Coqui TTS 0.22.0 adapter software for a **separate ASSET-007 checkpoint**. The adapter, private model-pack helper and synthesis CLI exist; no target checkpoint or model pack is present.
- No genuine CHITRA WAV has been generated. Current adapter tests inject a fake synthesizer and test-only checkpoint bytes.
- ASSET-007's private R5 pilot has four phrase-level reviews but 101 estimated word times, one session and only 34.29 seconds of VAD speech. It is not training-ready.
- The owner's latest preflight reports Windows 11, Python 3.12.10 tools venv, 12 logical CPU cores, 31.59 GiB RAM, 169.99 GiB free storage, no NVIDIA GPU/`nvidia-smi`, no PyTorch in the current venv and no CUDA.
- Coqui TTS 0.22.0 requires a separate Python 3.10/3.11 environment; native Windows installation remains unverified and CPU training unbenchmarked.

## Non-negotiable rules

1. No hosted TTS API, cloud inference or silent Android/system-voice fallback.
2. Do not download or add unapproved model weights/source/dependencies. No automatic model acquisition.
3. Never present the Rasa female-neutral baseline as ASSET-007.
4. Owner permission flags and evidence hashes are software gates only; they do not independently prove consent, legal rights or biometric identity.
5. Keep recordings, exact transcripts, embeddings, permission evidence, tokens, checkpoints and generated private speech outside Git.
6. Hindi-only product means Devanagari hi-IN. English, Hinglish and Romanized Hindi remain deferred.
7. Only claim features supported by the selected model; the current VITS adapter rejects pitch, non-neutral emotion, breathing audio and streaming.
8. Preserve completed source/history; maintain current requirements, registries, tree, changelog, audit and testing evidence.
9. MARK 38 VAANI S2S and MARK 39 CHITRA TTS must never share code, data, weights, dependencies, private media or runtime services.

## Milestones and gates

### M0 — Repository and evidence foundation
State: IMPLEMENTED / TESTED. Maintain provenance, requirements, project rules, private-asset exclusions, branch/test history and repository separation.

### M1 — Hindi frontend and provider contracts
State: TESTED / PARTIAL. Maintain the dependency-free Hindi normalizer, G2P, fail-closed VoiceKit, inference contracts, WAV diagnostics, prosody metadata and fake-provider tests. Exit requires native-speaker G2P review and held-out pronunciation coverage.

### M1.5 — ASSET-007 private intake
State: PARTIAL. Keep the R5 source private. Complete human word-level alignment/forced alignment, record additional clean sessions, verify exact transcripts and review training/adaptation-specific permission. The present pilot cannot be split session-safely or used for training.

### M2 — Rasa Hindi-female-neutral baseline data
State: BLOCKED. Owner accepts gated AI4Bharat Rasa terms in their own Hugging Face account and authenticates locally. Import the pinned revision, reject partial imports and verify manifest, source hashes, transcript, license and train/validation/test isolation.

### M3 — VITS baseline training
State: RECIPE/SCRIPT IMPLEMENTED; NOT RUN. Install-test isolated Python 3.10/3.11 Coqui TTS 0.22.0 + matching PyTorch/TorchAudio. Keep Python 3.12 tools venv unchanged. Confirm hardware/runtime compatibility, rights and explicit experiment authorization before training. Save logs/checkpoints privately. Rasa output is a baseline speaker only.

### M4 — ASSET-007 target-speaker training/adaptation
State: BLOCKED. Define and implement a separate target-speaker adaptation/training workflow only after rights-cleared multi-session ASSET-007 recordings and exact labels exist. Preserve held-out sessions and evaluate identity separately from intelligibility/naturalness.

### M5 — Local inference and model pack
State: ADAPTER SOFTWARE IMPLEMENTED; REAL PACK BLOCKED. The Coqui adapter loads only a local ASSET-007 hi-IN Devanagari VITS pack with permission declaration and SHA-256 manifest. Create metadata/manifest only after a genuine authorized checkpoint exists. Validate metadata/manifest revision match, hashes, sample rate and runtime version before load.

### M6 — Real speech and offline acceptance
State: BLOCKED. Run real Coqui inference locally, generate non-empty PCM-16 WAV, verify network-disabled cold start, run Hindi corpus tests and owner listening. Current fake synthesizer tests are not evidence of real speech.

### M7 — Natural voice controls
State: PARTIAL. Rate scaling, pause insertion and loudness gain are implemented in the adapter. Pitch shift, emotion conditioning, breath synthesis and streaming are currently rejected/unsupported. Add only after model support and objective/listening validation.

### M8 — Native Android tester
State: BLOCKED / PLANNED. Native Kotlin + Jetpack Compose; Liquid Glass only. Start after desktop model/inference passes. Prove complete graph portability, artifact integrity, airplane-mode cold start, memory/latency/thermal performance and physical POCO M6 5G playback. No fake audio.

### M9 — Security and model release
State: PLANNED. Verify code/model/data licences, speaker rights, privacy, provenance, reproducibility, model hashes, human quality, rollback and owner approval before any artifact release or JARVIS integration.

## Testing and acceptance policy

Main CI run #163 passed 216 dependency-free tests on Python 3.10 and 216 on Python 3.12. These tests verify source contracts, Hindi normalization, fake-synthesizer behavior and model-pack/path/hash gates. They do not install Coqui/PyTorch, import Rasa data, run VITS training, create a target checkpoint, verify speaker identity, or generate real speech.

The project is complete only when real Hindi audio is generated offline from a permitted target checkpoint, passes held-out and human review, and clears speaker/data/privacy/release checks.

## EthioDeploy status-only control surface — DEC-021

EthioDeploy is used only for a small health/status process, not the TTS backend. The repository-root `main.py` starts a Python-standard-library server on `0.0.0.0:$PORT`; it exposes only `/healthz` and `/v1/status`, rejects write methods, and never accepts text/audio or model artifacts. The status response permanently reports synthesis unavailable. This gives the owner a deployable service-health endpoint without changing CHITRA's local/offline inference rule. The owner must connect the GitHub account and create the EthioDeploy project; deployment is not yet claimed.
The source repository is gated on Hugging Face. The owner must accept its access conditions and provide a local read token before audio can be imported. The importer pins a source revision, filters language/gender/style, creates a deterministic validation subset from train, preserves official test separately, and records SHA-256 hashes. Partial imports are rejected by the trainer.
**Snapshot:** 2026-12-26  
**Product:** Hindi (hi-IN), Devanagari only, local/offline synthesis.  
**Source commit audited:** `43355f65ac7599f9344353ea2009ab2893e6c93c`  
**Source CI:** run #119 — Python 3.10 168/168 PASS; Python 3.12 168/168 PASS.

## Mission and current truth

Build a genuine Hindi TTS model and private local inference path without hosted speech APIs or fallback voices. Preserve ASSET-007 identity and source rights. Do not claim completion from contracts, fake backends, metadata, or test WAVs.

Current facts:
- Hindi-only text frontend, diagnostic G2P, VoiceKit/inference contracts, prosody metadata, WAV diagnostics, private VAD helper, Rasa integrity gate, VITS training entrypoint and local Coqui VITS adapter/CLI are in source.
- DEC-019 selects VITS from random initialization for a Hindi-female-neutral **Rasa baseline**. Its gated data have not been imported; training has not run; no baseline checkpoint exists.
- DEC-020 provides optional local Coqui TTS 0.22.0 adapter software for a **separate ASSET-007 checkpoint**. The adapter, private model-pack helper and synthesis CLI exist; no target checkpoint or model pack is present.
- No genuine CHITRA WAV has been generated. Current adapter tests inject a fake synthesizer and test-only checkpoint bytes.
- ASSET-007's private R5 pilot has four phrase-level reviews but 101 estimated word times, one session and only 34.29 seconds of VAD speech. It is not training-ready.
- The owner's latest preflight reports Windows 11, Python 3.12.10 tools venv, 12 logical CPU cores, 31.59 GiB RAM, 169.99 GiB free storage, no NVIDIA GPU/`nvidia-smi`, no PyTorch in the current venv and no CUDA.
- Coqui TTS 0.22.0 requires a separate Python 3.10/3.11 environment; native Windows installation remains unverified and CPU training unbenchmarked.

## Non-negotiable rules

1. No hosted TTS API, cloud inference or silent Android/system-voice fallback.
2. Do not download or add unapproved model weights/source/dependencies. No automatic model acquisition.
3. Never present the Rasa female-neutral baseline as ASSET-007.
4. Owner permission flags and evidence hashes are software gates only; they do not independently prove consent, legal rights or biometric identity.
5. Keep recordings, exact transcripts, embeddings, permission evidence, tokens, checkpoints and generated private speech outside Git.
6. Hindi-only product means Devanagari hi-IN. English, Hinglish and Romanized Hindi remain deferred.
7. Only claim features supported by the selected model; the current VITS adapter rejects pitch, non-neutral emotion, breathing audio and streaming.
8. Preserve completed source/history; maintain current requirements, registries, tree, changelog, audit and testing evidence.
9. MARK 38 VAANI S2S and MARK 39 CHITRA TTS must never share code, data, weights, dependencies, private media or runtime services.

## Milestones and gates

### M0 — Repository and evidence foundation
State: IMPLEMENTED / TESTED. Maintain provenance, requirements, project rules, private-asset exclusions, branch/test history and repository separation.

### M1 — Hindi frontend and provider contracts
State: TESTED / PARTIAL. Maintain the dependency-free Hindi normalizer, G2P, fail-closed VoiceKit, inference contracts, WAV diagnostics, prosody metadata and fake-provider tests. Exit requires native-speaker G2P review and held-out pronunciation coverage.

### M1.5 — ASSET-007 private intake
State: PARTIAL. Keep the R5 source private. Complete human word-level alignment/forced alignment, record additional clean sessions, verify exact transcripts and review training/adaptation-specific permission. The present pilot cannot be split session-safely or used for training.

### M2 — Rasa Hindi-female-neutral baseline data
State: BLOCKED. Owner accepts gated AI4Bharat Rasa terms in their own Hugging Face account and authenticates locally. Import the pinned revision, reject partial imports and verify manifest, source hashes, transcript, license and train/validation/test isolation.

### M3 — VITS baseline training
State: RECIPE/SCRIPT IMPLEMENTED; NOT RUN. Install-test isolated Python 3.10/3.11 Coqui TTS 0.22.0 + matching PyTorch/TorchAudio. Keep Python 3.12 tools venv unchanged. Confirm hardware/runtime compatibility, rights and explicit experiment authorization before training. Save logs/checkpoints privately. Rasa output is a baseline speaker only.

### M4 — ASSET-007 target-speaker training/adaptation
State: BLOCKED. Define and implement a separate target-speaker adaptation/training workflow only after rights-cleared multi-session ASSET-007 recordings and exact labels exist. Preserve held-out sessions and evaluate identity separately from intelligibility/naturalness.

### M5 — Local inference and model pack
State: ADAPTER SOFTWARE IMPLEMENTED; REAL PACK BLOCKED. The Coqui adapter loads only a local ASSET-007 hi-IN Devanagari VITS pack with permission declaration and SHA-256 manifest. Create metadata/manifest only after a genuine authorized checkpoint exists. Validate metadata/manifest revision match, hashes, sample rate and runtime version before load.

### M6 — Real speech and offline acceptance
State: BLOCKED. Run real Coqui inference locally, generate non-empty PCM-16 WAV, verify network-disabled cold start, run Hindi corpus tests and owner listening. Current fake synthesizer tests are not evidence of real speech.

### M7 — Natural voice controls
State: PARTIAL. Rate scaling, pause insertion and loudness gain are implemented in the adapter. Pitch shift, emotion conditioning, breath synthesis and streaming are currently rejected/unsupported. Add only after model support and objective/listening validation.

### M8 — Native Android tester
State: BLOCKED / PLANNED. Native Kotlin + Jetpack Compose; Liquid Glass only. Start after desktop model/inference passes. Prove complete graph portability, artifact integrity, airplane-mode cold start, memory/latency/thermal performance and physical POCO M6 5G playback. No fake audio.

### M9 — Security and model release
State: PLANNED. Verify code/model/data licences, speaker rights, privacy, provenance, reproducibility, model hashes, human quality, rollback and owner approval before any artifact release or JARVIS integration.

DEC-020 authorizes a local-only Coqui VITS inference adapter for a separately prepared, rights-cleared ASSET-007 hi-IN checkpoint. Backend source, local model-pack manifest helper and permission declaration template are merged in main through PR #25. The adapter does not load a Rasa baseline speaker as the target voice.

Current execution status: main CI run #115 passes 162/162 dependency-free tests on Python 3.10 and 3.12. Backend tests use a fake synthesizer; the Coqui runtime/model pack was not executed. No ASSET-007 acoustic checkpoint exists and no real WAV has been generated. The existing 34.29-second ASSET-007 pilot with unverified transcript drafts is not training-ready. Do not start training or report model quality until the required larger verified dataset, session-safe split, permission evidence and local compute are available.
## Current-state reconciliation — 2026-12-26

The authoritative milestone snapshot is [ROADMAP.md](ROADMAP.md); current host facts and commands are in [TRAINING_INFRASTRUCTURE.md](TRAINING_INFRASTRUCTURE.md). Historical appended notes below are retained for audit and may describe superseded intermediate states. The active language contract is Devanagari Hindi (hi-IN) only. DEC-019's VITS recipe is approved, but Rasa import/training have not run. The owner's Python 3.12 `.venv-training` is for contracts/tools; the pinned TTS 0.22.0 recipe requires a separate Python 3.10/3.11 venv. The owner PC reports no NVIDIA GPU and no PyTorch in the current venv. No checkpoint, real WAV synthesis or inference provider exists.


## EthioDeploy status-only control surface — DEC-021

EthioDeploy is used only for a small health/status process, not the TTS backend. The repository-root `main.py` starts a Python-standard-library server on `0.0.0.0:$PORT`; it exposes only `/healthz` and `/v1/status`, rejects write methods, and never accepts text/audio or model artifacts. The status response permanently reports synthesis unavailable. This gives the owner a deployable service-health endpoint without changing CHITRA's local/offline inference rule. The owner must connect the GitHub account and create the EthioDeploy project; deployment is not yet claimed.
## Current local backend status — 2026-12-26

PR #25 merged the local Coqui TTS 0.22.0 VITS adapter and offline Hindi WAV CLI. The implementation is software infrastructure only: it loads a locally supplied ASSET-007 checkpoint after the Hindi-only model config, permission declaration and model artifact SHA-256 manifest pass. No cloud API, model downloader or speaker fallback exists.

The active synthesis runtime remains NONE. No ASSET-007 checkpoint or complete permission-evidence pack is available in this repository session, and the private pilot still contains 34.29 seconds from one session with word-level alignment not yet verified. The Rasa Hindi-female-neutral baseline is a separate speaker, not the target voice. No actual neural inference or generated sample has been tested.


## Latest CI and runtime state — 2026-12-26

Main source commit `66f3126f98bfef346f8310c0d40fbbf12894285f` includes PR #72's negative high-precision INR sign correction. Actions run #163 passed 216/216 dependency-free contract tests on Python 3.10 and 3.12. The local Coqui VITS adapter/CLI remain software-only until an approved ASSET-007 pack and compatible local runtime are supplied. No trained target checkpoint or genuine generated WAV is available; the active synthesis runtime remains NONE.
## Testing and acceptance policy

Main CI run #119 passed 168 dependency-free tests on Python 3.10 and 168 on Python 3.12. These tests verify source contracts, fake-synthesizer behavior, model-pack/path/hash gates and synthetic fixture handling. They do not install Coqui/PyTorch, import Rasa data, run VITS training, create a target checkpoint, verify speaker identity, or generate real speech.

The project is complete only when real Hindi audio is generated offline from a permitted target checkpoint, passes held-out and human review, and clears speaker/data/privacy/release checks.

## 2026-12-26 — Conversation and evidence archive

Added `docs/CHAT_HISTORY/2026-12-26-TTS-CHAT-ARCHIVE.md` as an evidence-labelled index of available CHITRA TTS conversation summaries, dated source metadata, user-provided setup/test transcripts, existing research/decision references, source-code map and next-step plan. This is documentation only: no model, training recipe, runtime, candidate or product requirement is changed. Missing timestamps remain explicitly unavailable; MARK 38 VAANI remains outside this repository.

## CHI-080 — Negative INR precision correctness (2026-12-26)

A review found that negative INR values with more than two fractional digits could receive the negative marker twice. The fix passes the unsigned numeric portion to the generic number formatter, then applies the negative marker once in the currency formatter. Regression cases cover `₹-1.234` and `₹-0.005`.

Implementation: merged to main via PR #72 (`66f3126`). CI run #161 passed 216/216 dependency-free tests on Python 3.10 and 216/216 on Python 3.12. PR #68 records the project-history and governance documentation. This is deterministic Hindi text preprocessing only; no acoustic model or speaker asset changed.
## CHI-081 — Negative INR precision correctness (2026-12-26)

A review found duplicate negative-marker output for negative INR values with more than two fractional digits. The fix passes the unsigned numeric portion to the generic number formatter, then applies the marker once at the currency layer. Regression coverage verifies `₹-1.234` and `₹-0.005` and preserves every fractional digit.

Implementation merged to main via PR #72 (`66f3126`). CI run #161 passed 216/216 dependency-free tests on Python 3.10 and 216/216 on Python 3.12. This corrects text normalization only; no acoustic model, weights, runtime or speaker asset changed.


## ASSET-007 R5 archive audit — 2026-12-26

Implemented a local-only ZIP preflight and synthetic fixture tests. It separates the archive CRC/checksum list from the R5 internal file inventory and the downstream rights/transcript/session gates. The actual private Library R5 ZIP passed CRC and 23/23 checksum entries but failed its declared inventory (28 declared files; 22 archive data files; 15 declared paths missing; 9 unlisted files; one present README size/SHA mismatch). Four VAD WAVs passed technical format checks; 101 word-time values remain estimates with zero verified boundaries; the transcript disagreement file has four rows; 13 Latin tokens conflict with the Devanagari-only training contract; only one source recording/34.29 seconds is present; permission remains user-attested; splits remain quarantined. This source-only validator does not repair the archive or authorize training. The target-voice training milestone remains BLOCKED.


## R5 archive preflight merge and verification — 2026-12-26

PR #77 merged to main as b49141f38affafb10651197fc5977f928a6d3b4a. Post-merge CI run #170 passed package metadata installation, compile and 224/224 tests on Python 3.10 and Python 3.12. The code proves only source/contract behavior on synthetic ZIP fixtures. Actual private R5 remains quarantined with a checksum-valid ZIP but inconsistent package inventory, estimated word timestamps, unresolved transcript rows, Devanagari-only training conflict, user-attested-only rights and insufficient session count. No target-speaker model training or real TTS generation is authorized or claimed.


## 2026-12-27 execution reconciliation

The repository implementation is ready for the next owner-gated execution stage, but the acoustic model is not trained. Sequence: (1) owner accepts Rasa dataset access and keeps the read token local; (2) install-test isolated Python 3.10/3.11 Coqui with matching PyTorch/TorchAudio; (3) import the full pinned Rasa subset privately and pass dataset/tokenizer validation; (4) run a real short Coqui stop/resume smoke test; (5) train/evaluate the separate Rasa baseline; (6) only after independent data/rights remediation, pursue ASSET-007 adaptation; (7) validate real offline WAV inference and human listening before Android work. No token, private recording, transcript, checkpoint or model weight may be pushed to Git.

## 2026-12-27 — CHI-086 three-contributor coordination

**State:** IMPLEMENTED as repository coordination documentation on branch `coordination/three-contributor-control-20261227`; awaiting PR review/merge. This task changes governance and handoff sequencing only. It does not change the Hindi-only TTS architecture, dataset/model selection, training authorization, runtime, voice rights or milestone acceptance criteria.

- Shared channel: [GitHub issue #92](https://github.com/thevloger2024/CHITRA-TTS-MODEL/issues/92).
- Source of truth: `docs/COORDINATION/CONTRIBUTOR_ROSTER.md` and `docs/COORDINATION/WORKSTREAM_BOARD.md`.
- Enforced protocol: claim unique task ID and exact paths before editing; one active owner per path; dedicated branches/PRs; progress/blocker/handoff comments; no simultaneous shared-log writes.
- Observed PR history contains two distinct author logins (`thevloger2024`, `kgsvideo2025-star`). C3 is transparently the ChatGPT coordination role; no separate third GitHub login is invented.
- CHI-085 is now confirmed as C1's draft PR #91. Its path list is recorded in the workstream board; Codex review has an unresolved finding that an epoch over the full dataset is not necessarily a bounded smoke test. C1 owns and must resolve that finding; C2/C3 do not edit its paths.
- Model execution remains gated exactly as before: owner-side Rasa access/import, isolated Coqui environment and real resume smoke, then separate baseline and ASSET-007 rights/data gates, real offline speech acceptance, and only then Android work.

## 2026-12-27 — CHI-087 bounded CPU-only VITS smoke gate

The merged CHI-085 policy required explicit `--allow-cpu --epochs 1 --batch-size 1`, but review correctly noted that one epoch with batch size one can still process the complete training split and create thousands of CPU optimizer steps. CHI-087 adds deterministic sample selection directly to the lists passed to Coqui Trainer: at most 8 training and 2 validation samples when CUDA is unavailable; CUDA runs keep all loaded samples. The code has regression tests for the cap, deterministic selection, empty inputs and unchanged CUDA data. PR #100 run #207 passed package installation, compileall and 265/265 dependency-free tests on both Python 3.10 and 3.12; Codex and owner review remain pending. This is a bounded pipeline-smoke safeguard only; it does not train an acoustic model, remove dataset/rights gates or prove a useful CPU training run.


## CHI-103 — Rasa baseline compute-provider selection (2026-12-27)

The first hardware experiment should be a no-cost, tightly bounded smoke run on a compatible CUDA notebook runtime. CHI-103 recommends Kaggle first and free Colab as fallback based on their official published documentation, while requiring a fresh account-level availability check. Do not purchase compute for this milestone.

Before any Rasa transfer, the owner must accept the gated dataset terms, independently approve the hosted-provider data-handling arrangement, keep HF_TOKEN in the provider's secret facility, verify Python 3.10/3.11 and the exact Coqui/PyTorch/TorchAudio pairing, confirm `nvidia-smi` and `torch.cuda.is_available()`, and measure storage. Kaggle's published 20 GB auto-saved output allocation is not proof that the full filtered Rasa subset fits. The CHI-101 16-train/4-validation cap applies only after the full pinned dataset is loaded and validated.

The sequence remains: synthetic hardware/runtime preflight → owner data/provider approval → complete pinned private Rasa import and integrity review → explicitly approved one-epoch `--gpu-smoke` → local listening of a separate **Rasa baseline (not ASSET-007)**. No training, dataset import, checkpoint, cloud session or audio generation is claimed by this provider decision. CHI-095–CHI-099 custom neural components remain preserved and independently in scope.


## CHI-132 — Hindi female transcript prompt continuity

A separate public documentation handoff, `docs/VOICE/HINDI_FEMALE_TRANSCRIPT_PROMPTS_HANDOFF.md`, preserves the 110 generic prompt texts generated in the 2026-12-31 conversation. It is a recording-script seed only: no audio, speaker transcript, alignment, dataset import or model training is implied. The next contributor/account continues at Batch 12 / ID 111, keeps the current 2–4-word prompt cap, and applies female first-person grammar without incorrectly feminizing masculine nouns or other male subjects. Four earlier first-person masculine forms are explicitly flagged for correction before recording. Private ASSET-007 media/labels remain outside Git; model execution status remains in the handoff ledger.
