# Current repository and training status — 2026-12-27 (CHI-123)

**Audited main:** 147544fd86b4da52f9210577a1c13657f4b85a16.

## Merged software milestones

- PR #134 / CHI-119: custom model composition, trainer and training/synthesis CLIs.
- PR #135 / CHI-120: real Rasa schema/style-filter correction and data-loading improvements.
- PR #136 / CHI-121: AMP float32 frontend correction and Devanagari candra vowel support.
- PR #137 / CHI-122: lazy disk-streaming manifest loader and live training progress.

## Actual training evidence

- Owner-provided Colab output reports 10,694 training manifest entries, 559 validation entries, and successful train-only acoustic statistics over 5,466,850 frames at 22,050 Hz with 80 mel channels.
- One private step-500 checkpoint exists (50.16 MiB). Its SHA-256 and size match the sidecar, safe load passes, and generator/discriminator optimizer states are present.
- The metrics log reaches step 675, but no checkpoint after step 500 exists. There is no active training process at the time of the latest audit.
- Current trainer resume does not preserve the batch cursor, batch size or RNG state and restarts batch iteration at the saved epoch. A step-675 exact continuation is not supported yet.

## Current CI

- Main Python contract run #305: PASS on Python 3.10 and 3.12.
- Main neural component run #34: PASS on Python 3.11 and 3.12.
- Main full custom model/trainer run #8: FAIL on Python 3.11 and 3.12 at test_synthetic_smoke_cli_runs_end_to_end. The test expects one JSON document from stdout but receives progress JSON lines before the final JSON payload.

## Next work, in order

1. **CHI-124 (merged in PR #139):** Exact checkpoint resume (`batch_cursor`, `batch_size`, and deterministic `torch`/CUDA/sample-generator RNG states, backward-compatible with older checkpoints like `step-0000500.pt`) and the synthetic trainer CLI stdout/JSON test fix.
2. **CHI-126 (this branch, pending PR/CI):** Repair missing `_tiny_config`/`_make_samples` helpers in `test_chitra_full_model_and_trainer.py`, add end-to-end `synthesize_chitra_custom.py` CLI test, verify full PyTorch suite locally, and track all remaining owner-gated milestones in `docs/PENDING_GATES.md`.
3. Continue GPU training only with the preserved owner-controlled Drive dataset and checkpoint; do not commit private data or weights.
4. After a completed run, synthesize a real local WAV, evaluate held-out Hindi text, and conduct a documented human listening review.
5. Keep the Rasa female-neutral baseline separate from ASSET-007. No ASSET-007 adaptation, model-pack release or Android inference is authorized by this training audit.

**Quality/release status:** NOT VERIFIED. The existence of an experimental step-500 checkpoint and falling KL/mel-related metrics does not establish natural speech, pronunciation quality, speaker identity, a complete model or release readiness.

**Detailed evidence:** docs/LOGS/CHI-123-REAL-DATA-TRAINING-AUDIT.md. Earlier roadmap snapshots below are retained for history.

---

---

## Historical execution snapshot — main at 98ee826a0efae45228b819a0bafa24dc3d9ddd3e

**Historical main at this snapshot:** `98ee826a0efae45228b819a0bafa24dc3d9ddd3e`. Run #253 is historical, not current-main verification.

- PR #107 / CHI-094, PR #108 / CHI-095, PR #109 / CHI-096 and PR #110 / CHI-097 are merged. PR #108 was merged after the owner's explicit approval in this coordinator session; the other merges were already reflected in GitHub and are not attributed to the coordinator.
- CHI-095 provides the configurable CHITRA text encoder and conditional Gaussian prior. CHI-096 provides the posterior encoder, deterministic monotonic alignment and separately tested CHITRA waveform generator. CHI-097 provides deterministic duration prediction and alignment-derived duration counts.
- PR #110 CI evidence: base Python 3.10/3.12 run #251, duration component Python 3.11/3.12 run #3, posterior/alignment/vocoder Python 3.11/3.12 run #6, and CHI-095 neural tests Python 3.11/3.12 run #9 — all passed.
- CHI-097 is a deterministic duration baseline only. It is not stochastic duration modelling and does not include latent flow. CHI-099 is a separate stochastic duration distribution task.
- PR #110's merged head branch was the earlier duplicate C3 branch that issue #92 recorded as withdrawn; GitHub records the repository owner account as the PR merger. This governance discrepancy is documented in issue #92 and the workstream board. The merged source remains on main; no history rewrite or revert is proposed.
- The CHITRA neural components remain untrained prototypes. No dataset access/import, real-data training, checkpoint, generated WAV, speaker evaluation, production inference, Android integration or release has occurred.

**Historical duplicate-ID stochastic-duration draft:** The initial stochastic-duration work was temporarily posted with the duplicate CHI-098 task ID and opened as PR #112. Its first dedicated run #1 passed 15/15 synthetic tests on Python 3.11 and 3.12; parent run #12 passed 19/19; base run #255 passed 302 tests on Python 3.10 and 3.12 with four optional skips. PR #112 was later closed unmerged as part of the task-ID correction. The final corrected implementation is CHI-099 in merged PR #113; see the current repository status at the start of this roadmap.

The earlier 2026-12-27 execution snapshots below are retained as historical records and are not the latest main status.

## Current execution update — 2026-12-27 after CHI-094 compatibility correction

**Audited main base:** `ad5ff6b122191e6868c2a9621b94030c126de2aa`. Main CI [run #228](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52050332608) passed on Python 3.10 and 3.12. PRs #103–#106 are merged; CHI-093 remains a proposal only.

- **CHI-094 / PR #107:** open on `feat/chi094-architecture-neutral-resource-budget-20261227`. The earlier branch head `0b87fc907564716384ef919be6de2b81c32a7a64` passed [run #234](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52051336622), 292/292 tests on both supported CI Python versions. Subsequent updates restore capacity assessment, safety factor, workspace accounting, PCM storage margin and exclusive-create JSON report support. The source/test head `40a2bc1831d08971beb256137a838dab219146f3` passed [run #240](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52052023915) with 298/298 tests on Python 3.10 and 3.12. Latest PR head `52fc1e7561b2415a8df12656d174f46fb1f1230c` is a documentation-only follow-up; no source/test paths changed after the verified source head.
- Intermediate runs #235–#237 failed while compatibility contracts and regression tests were being reconciled; these remain recorded as failures. Source/test verification is green at the head above; the later PR commit changes documentation only.
- The utility remains architecture-neutral and input-driven. It does not choose or implement CHI-093, probe hardware, read private data, install training dependencies or execute training.
- Actual CHITRA neural model, checkpoint, loaded inference runtime and genuine audio remain NOT IMPLEMENTED / NOT TRAINED.

# CHITRA Incremental Roadmap — Current State

## Authoritative current execution state — 2026-12-27

Current main and CI are summarized in the dated execution update at the top; the following milestone table is the retained 2026-12-26 roadmap snapshot.

**Snapshot:** 2026-12-26  
**Project:** MARK 39 — CHITRA TTS MODEL  
**Product contract:** Devanagari Hindi (`hi-IN`) only; local/offline inference.  
**Last successful CI before CHI-090 test-first merge:** [run #181](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51985000446) — editable install and compile passed; 255/255 dependency-free tests on Python 3.10 and 3.12. This is historical baseline evidence, not current main status.

| Milestone | Scope | Current state | Remaining acceptance gate |
|---|---|---|---|
| M0 | Governance, privacy, provenance, requirements and CI | IMPLEMENTED / TESTED | Keep current docs and MARK 37/38/39 separation. |
| M1 | Hindi frontend, G2P, VoiceKit, WAV helpers and inference contracts | TESTED / PARTIAL | Native-speaker pronunciation review, held-out language tests and real audio evaluation. |
| M1.5 | Private ASSET-007 recording intake | PARTIAL / BLOCKED | Fix R5 archive inventory; resolve transcripts/Latin tokens; human-verify word boundaries and rights; obtain multi-session data and session-disjoint splits. |
| M2 | Rasa female-neutral baseline recipe and importer | IMPLEMENTED; DATA NOT IMPORTED | Owner accepts gated Hugging Face terms and imports/verifies corpus privately. |
| M2.1 | Resumable VITS training | IMPLEMENTED / CONTRACT TESTED | Run a real short Coqui job, stop it and verify `--continue-path` restores checkpoint and optimizer state. |
| M2.2 | Separate Rasa baseline listening CLI | IMPLEMENTED / FAKE-SYNTH TESTED | Requires a real completed Rasa checkpoint and compatible Coqui runtime; output remains `Rasa baseline (not ASSET-007)`. |
| M3 | Rasa baseline VITS training | BLOCKED | Accepted dataset, verified splits, compatible isolated Python 3.10/3.11 runtime and suitable GPU/cloud environment. |
| M4 | Local ASSET-007 inference adapter software | IMPLEMENTED / FAKE-SYNTH TESTED | Supply a permitted ASSET-007 checkpoint/model pack and verify real local Coqui load. |
| M5 | ASSET-007 training/adaptation | BLOCKED | More clean multi-session recordings, exact human-reviewed alignment and purpose-specific independently reviewed rights. |
| M6 | Real offline Hindi speech and quality evaluation | BLOCKED | Generate genuine WAV from an approved checkpoint, test offline cold start and perform human listening/identity review. |
| M7 | Naturalness, pronunciation, prosody and long-form audio | PARTIAL | Held-out G2P review and audible evaluation; pitch/emotion/breath/streaming remain unsupported by the current adapter. |
| M8 | Native Android Kotlin/Jetpack Compose tester | PLANNED / BLOCKED | Build only after desktop training and real inference are accepted; physical-device offline tests required. |
| M9 | Packaging, publication and JARVIS integration | PLANNED | Provenance, privacy, licensing, release rights, reproducibility and owner approval. |

## Compute and runtime

The last recorded owner-PC preflight reports Windows 11, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM, no NVIDIA GPU/`nvidia-smi`, and no PyTorch/CUDA in the tools environment. Coqui TTS 0.22.0 requires a separate Python 3.10/3.11 environment; native Windows installation and CPU training remain unverified. A CPU flag is not evidence of useful training speed.

The original `TTS==0.22.0` package remains the pinned legacy profile. The `coqui-tts` fork is a distinct distribution; do not replace the package in place without a separate compatibility check for tokenizer, VITS, Trainer resume and Synthesizer APIs.

## Privacy, rights and model separation

- Rasa is a baseline speaker and must never be represented as ASSET-007.
- Permission flags/evidence hashes are owner-attested software inputs, not independent legal or biometric verification.
- No private audio, exact transcript, Hugging Face token, embedding, model weight or checkpoint may enter public Git.
- No training or adaptation until dataset licence/access, transcript, split, data sufficiency and speaker-rights gates pass.
- EthioDeploy remains health/status only; it is not a speech-generation host.

## 2026-12-27 execution reconciliation

The repository implementation is ready for the next owner-gated execution stage, but the acoustic model is not trained. Sequence: (1) owner accepts Rasa dataset access and keeps the read token local; (2) install-test isolated Python 3.10/3.11 Coqui with matching PyTorch/TorchAudio; (3) import the full pinned Rasa subset privately and pass dataset/tokenizer validation; (4) run a real short Coqui stop/resume smoke test; (5) train/evaluate the separate Rasa baseline; (6) only after independent data/rights remediation, pursue ASSET-007 adaptation; (7) validate real offline WAV inference and human listening before Android work. No token, private recording, transcript, checkpoint or model weight may be pushed to Git.

## 2026-12-27 — CHI-085 training safety update

CHI-085 adds a fail-closed CPU policy: without CUDA, only an explicit one-epoch, batch-size-one smoke test is accepted with `--allow-cpu`. Full baseline training remains dependent on a suitable compute environment, accepted/imported corpus, verified split metadata and runtime preflight. PR CI is pending.

## 2026-12-27 — CHI-087 bounded CPU smoke

The CPU-only VITS pipeline smoke path is now capped at 8 training and 2 validation samples in addition to the existing explicit one-epoch/batch-size-one opt-in. CUDA runs keep the full loaded splits. PR #100 run #207 passed package installation, compileall and 265/265 dependency-free tests on Python 3.10 and 3.12. This does not remove owner-side dataset acceptance, speaker-rights or suitable-compute gates, and does not claim that VITS training has run.


## CHI-094 — architecture-neutral resource planning

A standard-library-only training-budget utility estimates parameter/gradient/optimizer-state memory and optional activation-inclusive peak memory from explicit inputs, plus uncompressed PCM storage. It does not choose a model graph or imply model training. CHI-093 remains a proposal pending owner approval.


## CHI-103 — choose a no-cost GPU environment before the first Rasa smoke

- **Recommendation:** test Kaggle's free GPU environment first; keep free Colab as fallback. Do not purchase compute for the bounded smoke milestone.
- **Before data transfer:** verify dataset terms and provider data-handling suitability, a private notebook and secret facility, a supported Python 3.10/3.11 + Coqui/Torch/TorchAudio environment, actual PyTorch CUDA visibility, and sufficient persistent/temporary storage.
- **Storage caveat:** Kaggle documents 20 GB of auto-saved notebook output, but the exact size of CHITRA's complete filtered Rasa corpus has not been measured. CHI-101's 16/4 training sample cap does not cap the complete dataset import. Stop when capacity or retention is uncertain.
- **Next stage:** only after an owner-approved environment and data gate, run the existing one-epoch `--gpu-smoke` and inspect the private checkpoint. Evaluate any resulting WAV with the separate Rasa baseline listener; never label it ASSET-007.
- CHI-103 is a provider-selection note only. It does not start a provider session, transfer data, authorize spend, or change the custom CHITRA neural-model track.


## 2026-12-31 — CHI-132: Hindi female transcript prompt handoff

- Added `docs/VOICE/HINDI_FEMALE_TRANSCRIPT_PROMPTS_HANDOFF.md` with 110 generic written prompts across 11 sequential batches.
- Recorded the owner's active limit: future prompt batches remain at 2–4 words per line (until explicitly changed), with 10 prompts per batch.
- Added female-speaker first-person grammar checks and four correction recommendations; original generated lines remain traceable.
- The 110 texts are not recordings, verified transcript/audio pairs, a training-ready corpus, or evidence of training. See the separate execution handoff ledger for the Rasa baseline run state.
