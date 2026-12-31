# CHI-129 — Incoming research and mandatory research-first gate (2026-12-30)

**Base main:** `ba633e8c4d6a3552f2ca631c51bca604be46a152`  
**Contributor:** C3 — ChatGPT repository coordinator  
**Branch:** `docs/chi129-research-first-governance-20261230`  
**State:** Documentation-only change proposed in [PR #146](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/146).

- Added an owner-supplied local Hindi TTS/voice-cloning research digest as non-authoritative research input.
- Added a mandatory per-task pre-work reading/acknowledgement gate for all current and future contributors/agents.
- Every agent must read the complete indexed research, plans, decisions, registries, project instructions and coordination/handoff records before each task, then post `[READ-GATE PASS | CHI-XXX]` in issue #92 with the exact task, branch/base SHA and owned paths before editing.
- Preserved DEC-022, Hindi-only/local-offline scope, ASSET-007 rights/identity gates, private-data boundaries and MARK 38/39 separation.
- No source, tests, workflow, model selection, data, training, voice, dependency, Android or deployment change is included.
- Original workstream history below is retained without replacement.

---

# Latest main reconciliation — CHI-123 — 2026-12-27

**Main baseline:** 147544fd86b4da52f9210577a1c13657f4b85a16. The following PRs are merged: #134 / CHI-119, #135 / CHI-120, #136 / CHI-121 and #137 / CHI-122. No open PRs were found at the CHI-123 claim checkpoint.

## Latest training execution evidence

- Owner-provided Colab output: 10,694 training manifest entries; 559 validation entries; acoustic stats contain 5,466,850 train-only frames, 22,050 Hz and 80 mel channels.
- One integrity-verified private checkpoint at step 500 (50.16 MiB; SHA-256 5320eb56d14a9b58d8478fe2e97424886bd3215e2d8c56c9ffa02c3948980d28); safe load passed, all seven model modules and both optimizer states present.
- Metrics continue through step 675, but there is no later checkpoint. The audit found no active training process and a Tesla T4 at 0% utilization.
- Current resume support restores step/epoch and model/optimizer state but not batch position, batch size or RNG state; fit starts that epoch's batch iteration again. Exact step-675 continuation is not yet supported.
- Model quality, real WAV synthesis, ASSET-007 identity and production inference are not verified. All private artifacts remain outside Git.

## Main CI at the CHI-122 merge commit

- Python contract run #305: PASS, Python 3.10/3.12.
- Neural component run #34: PASS, Python 3.11/3.12.
- Full custom model/trainer run #8: FAIL, Python 3.11/3.12; synthetic smoke CLI test parses mixed progress/final stdout as one JSON document and raises JSONDecodeError: Extra data.

## Recent merged work and path-lock status

| Task | Contributor | PR | Status |
|---|---|---:|---|
| CHI-119 — custom model/trainer pipeline | Antigravity (PR author) | #134 | MERGED; historical paths released |
| CHI-120 — Rasa style filter/data loading | Antigravity (PR author) | #135 | MERGED; historical paths released |
| CHI-121 — AMP frontend and Hindi candra vowels | Antigravity (PR author) | #136 | MERGED; historical paths released |
| CHI-122 — lazy disk streaming and progress | Antigravity (PR author) | #137 | MERGED; historical paths released |
| CHI-123 — Colab training audit and documentation reconciliation | C3 — ChatGPT coordinator | #138 | MERGED; historical paths released |
| CHI-124 — exact checkpoint resume and CLI JSON test fix | C2 — `kgsvideo2025-star` | `fix/chi124-exact-resume-and-cli-json-20261227` / #139 | MERGED; historical paths released |
| CHI-126 — full-model test helpers, synthesize CLI test, and pending gates | Antigravity | `fix/chi126-full-model-tests-and-pending-gates-20261227` | IN PROGRESS / PR pending |

**CHI-123 exclusive paths:** AGENTS.md; README.md; docs/INDEX.md; docs/MASTER_PLAN.md; docs/ROADMAP.md; docs/COORDINATION/WORKSTREAM_BOARD.md; docs/REGISTRIES/DEVELOPMENT_TASK_OWNERSHIP.md; docs/TREES/PROJECT_TREE.md; docs/LOGS/CHI-123-REAL-DATA-TRAINING-AUDIT.md; docs/LOGS/CHANGELOG.md; docs/LOGS/CHANGE_AUDIT.md; docs/LOGS/TESTING_HISTORY.md; docs/LOGS/GIT_SYNC_HISTORY.md.

**CHI-123 excluded:** all source/tests/workflows; CHI-105 owner paths; C2-reserved latent-flow/training-objective and variable-length batching paths; private data, WAVs, manifests, checkpoints, optimizer states, credentials and model weights; every other MARK repository.

**Existing C2 path reservations are not released by this documentation task.** The absence of open PRs does not by itself transfer a task claim. Refer to the relevant contributor handoff in issue #92 before touching any reserved path.

## Required next tasks

1. A new source/test task must implement and verify exact resume semantics before another long run is described as a continuation.
2. A separate task must fix the synthetic smoke CLI stdout/JSON test mismatch.
3. Keep all private training artifacts in owner-controlled storage; do not commit them.

---
# CHITRA post-merge state — 2026-12-27

**Current main:** `bab565aaa4da9bae667166eb33f0fc021fa41f19`.

**Merged milestones:**
- PR #120 / CHI-106 configurable log-mel frontend merged at 2026-12-27T05:19:31Z; merge commit 25bbf1d7c1cf1c18aef07c8e417f76a400537023.
- PR #122 / CHI-107 caller-configurable Hindi token-ID bridge merged at 2026-12-27T05:19:19Z; merge commit 410cc27cf700ee58a9670e1062263f5a4f6821b4.
- PR #123 / CHI-108 Hindi token-ID workflow matrix correction merged at 2026-12-27T05:48:06Z; merge commit 77c210f7edc75d14fc65e5e7dbde1da3511d6f32.
- PR #124 / CHI-109 streaming acoustic feature normalization merged at 2026-12-27T05:48:32Z; merge commit aa6e84ad742342347860e69297ccb18961680106.
- PR #125 / CHI-110 Hindi text-tokenizer bridge merged at 2026-12-27T05:48:20Z; merge commit 4194d026f0c6ba2f21c83153ad854aabe7df54c3.
- PR #126 / CHI-111 integrated log-mel acoustic pipeline merged at 2026-12-27T05:56:25Z; merge commit bab565aaa4da9bae667166eb33f0fc021fa41f19.

**Latest main verification:**
- Acoustic pipeline run #3 [52065660152](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52065660152): Python 3.11 and 3.12 each passed 11/11.
- Neural component run #24 [52065660127](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52065660127): Python 3.11 and 3.12 each passed 19/19.
- Base Python contract run #286 [52065660131](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52065660131): Python 3.10 and 3.12 both stopped at compileall before tests because CHI-105's Kaggle preflight test has an unclosed NOTEBOOK assignment.

**Outstanding owner blocker:** CHI-105 paths still need a separate C1/owner repair. The Kaggle preflight test file fails Python compilation; the notebook is invalid JSON; the workflow contains duplicate top-level keys and an empty step. C3 has not edited these owner-owned paths.

**Model boundary:** CHI-095–CHI-111 neural/frontend components have synthetic software tests only. No CHITRA model training, checkpoint, genuine WAV, speaker evaluation or production inference is established. No Rasa/ASSET-007 data has been imported or used.

---

# CHITRA Workstream Board — 3 Contributors

**Coordination issue:** [#92](https://github.com/thevloger2024/CHITRA-TTS-MODEL/issues/92)  
**Last reconciled:** 2026-12-27 — CHI-112 post-merge CHI-106–CHI-111 status reconciliation  
**Current main head inspected:** `bab565aaa4da9bae667166eb33f0fc021fa41f19` (after PR #126 / CHI-111).
**Latest main CI:** base run #286 currently fails at compileall on the CHI-105 test; neural run #24 and acoustic pipeline run #3 pass on their Python 3.11/3.12 matrices.
**Purpose:** one owner per task and one active owner per file path.

## 1. Current claims and recent completed tasks

| Task | Contributor | Branch / PR | Exact path reservation | State | Next action |
|---|---|---|---|---|---|
| CHI-087 — bounded CPU-only VITS smoke | C3 — ChatGPT coordinator | `fix/chi087-bounded-cpu-smoke-sample-main-20261227` / [merged PR #100](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/100) | Historical 15-file scope from PR #100; reservation released at merge | **MERGED 2026-12-26 20:35:48Z** — merge commit `fbb9920497e89afd1abb588995c3f62e9d6b3f1f`; Codex reviewed source commit `39891aa` with no major/unresolved findings; run #208 passed 265/265 on Python 3.10 and 3.12; merge CI #216 succeeded on both versions. |
| CHI-088 — strict private dataset manifest validation | C2 — `kgsvideo2025-star` | `workstream/chi087-strict-private-manifest-validation-20261227` / [merged PR #99](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/99) | `prototype/python/chitra_tts/private_dataset.py`, `prototype/python/tests/test_private_dataset.py`; reservation released at merge | **MERGED 2026-12-26 20:36:02Z** — merge commit `a465d0de77f73218dbc3d2c37a1f00397463724c`; PR #99 CI #195 passed 264/264 on Python 3.10 and 3.12; merge CI #217 succeeded on both. |
| CHI-085 — CPU-only VITS safety guard | C1 — `thevloger2024` | [merged PR #91](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/91) | Historical 11 paths; reservation released | **MERGED** | Its full-dataset CPU-sample-count review finding was resolved by the follow-up CHI-087 / PR #100. |
| CHI-086 — three-contributor coordination | C3 — ChatGPT coordinator | [merged PR #96](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/96) | Historical 8 paths; reservation released | **MERGED** | Coordination documents are present on main. |
| CHI-090 — strict Rasa import-summary count validation | C2 — `kgsvideo2025-star` | `fix/chi090-rasa-summary-strict-counts-followup-20261227` / [merged PR #103](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/103) | `prototype/python/chitra_tts/rasa_dataset.py`, `prototype/python/tests/test_rasa_dataset_validation.py` only | **MERGED — reservation released** | Main CI run #228 passed after the strict-count validator was merged; no current C2 claim remains on these paths. |
| CHI-091 — redact private Rasa importer rejection details | C2 — `kgsvideo2025-star` | `fix/chi091-rasa-import-rejection-redaction-20261227` / [merged PR #104](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/104) | `prototype/python/scripts/import_rasa_hindi_female.py`, `prototype/python/chitra_tts/rasa_import_safety.py`, `prototype/python/tests/test_rasa_import_safety.py` | **MERGED — reservation released** | Main CI run #228 passed after the privacy-safe rejection categories were merged; no private corpus was used in CI. |
| CHI-092 — post-merge coordination reconciliation | C3 — ChatGPT coordinator | `docs/chi092-postmerge-coordination-reconcile-20261227` / [merged PR #105](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/105) | Historical documentation paths recorded in the merged PR | **MERGED — reservation released** | Historical task is complete; current C3 claim is CHI-094 on PR #107. |
| OWNER-GATE-001 — gated Rasa access/import and private corpus validation | C1 — repository owner | Owner's private local environment only; no Git path reserved | No public Git path; private data/token remain local | **BLOCKED / OWNER ACTION** | Owner accepts the gated Hugging Face terms in their account and performs the private import/verification. Keep HF_TOKEN and all private data out of chat/Git. |
| C2 contributor | C2 — `kgsvideo2025-star` | CHI-090 / PR #103 and CHI-091 / PR #104 | Previous paths are merged and released; no new path reservation is implied here | **REGISTERED — PRIOR CLAIMS COMPLETE** | Do not edit C2's next paths unless a new claim is recorded in issue #92. |

**Lock rule:** an active PR's changed-file list reserves those paths until the PR is merged/closed or its owner explicitly hands them off. The workstream board plus a START comment in issue #92 is the ownership record. Merged PR claims are historical, not active reservations.

## 2. Verified repo facts used for planning

- Current main head at CHI-092 branch creation: `760e4882d0cdf3deb2b7c3851af14b2a5b41deda`.
- Latest main run at CHI-092 branch creation: [run #220](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52005334810) failed because test-first CHI-090 cases had merged before their production validator. C2 follow-up [PR #103 run #221](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52005498353) passed 269 tests on both Python versions.
- C2's [PR #104 run #224](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52005853710) passed editable install, compile and both new privacy tests on Python 3.10/3.12; its full suite has eight failures only from the separate CHI-090 cases on main. C2 will rerun from fresh main after PR #103 is merged.
- PR #91's full-dataset CPU sample-count review finding was resolved by CHI-087 / PR #100; the merged CPU path caps the actual lists sent to Coqui Trainer at 8 train and 2 validation samples while CUDA keeps all loaded samples.
- Main contains Hindi-only frontend and normalization, training/data validation tools, a VITS-from-random-initialization recipe, resume guards, a separate Rasa baseline evaluator and a local ASSET-007 Coqui adapter.
- There is no trained acoustic model, checkpoint, loaded synthesis runtime or genuine CHITRA WAV in the public repository.
- Rasa data has not been imported. The owner must accept its Hugging Face access terms and perform local import; no token may be shared or committed.
- The last owner-PC preflight found no NVIDIA/CUDA or PyTorch in the contract environment. Real Coqui runtime/training remains unverified.
- ASSET-007 R5 is still blocked by archive inventory, transcript/word alignment, one-session data, session-disjoint split and rights evidence issues.
- Rasa is a separate baseline speaker, never ASSET-007.

## 3. Ordered work ahead (not yet claimed)

These are gated milestones, not permission for a contributor to edit the paths. Each item must be claimed separately after its prerequisite and path list are checked.

| Order | Candidate workstream | Current gate | Candidate owner |
|---|---|---|---|
| 1 | Complete CHI-090 Rasa summary-count follow-up | Merged in PR #103; main CI #228 passed after integration. | COMPLETE |
| 2 | Complete CHI-091 Rasa importer rejection-message redaction | Merged in PR #104; main CI #228 passed after integration. | COMPLETE |
| 3 | Complete CHI-092 post-merge documentation reconciliation | Merged in PR #105; documentation reservation released. | COMPLETE |
| 4 | Design a CHITRA-owned Hindi acoustic model and vocoder feasibility prototype | The blueprint marks neural acoustic model/vocoder NOT IMPLEMENTED. First create a separately claimed, reproducible architecture/compute/data/licence feasibility prototype; preserve the from-scratch direction and avoid third-party pretrained weights/source. | New claim required |
| 5 | Install-test existing pinned Coqui runtime in isolated Python 3.10/3.11 only if still needed for separately approved baseline tooling | Separate disposable environment; matching PyTorch/TorchAudio; do not alter Python 3.12 contract environment | New claim required |
| 6 | Import and validate pinned Rasa baseline subset | Owner accepts gated terms, keeps HF_TOKEN private, imports full pinned data locally and passes all integrity/tokenizer checks | C1 owner executes privately |
| 7 | Train/evaluate separate Rasa baseline only if owner authorizes this baseline experiment | Accepted dataset, reviewed split, compatible runtime and suitable compute; Rasa speaker must remain distinct from ASSET-007 | New authorization/task required |
| 8 | Remediate ASSET-007 inventory, transcripts, word alignment, rights and multi-session data | Owner-controlled private source material, verified labels, sufficient sessions and purpose-specific rights | C1 owner/data gate |
| 9 | Train/adapt and validate ASSET-007 offline inference | All separate voice/data/model rights, local pack, compatible backend and real audio acceptance | New task claim required |
| 10 | Native Kotlin + Jetpack Compose Android tester and physical-device offline test | Approved trained model and real desktop inference first; no fake audio or system-TTS fallback | New task claim required |

## 4. Path ownership rules for all contributors

- CHI-092 is merged and its historical documentation reservation is released. CHI-094 / PR #107 is merged; its historical path reservation is released. CHI-098 / PR #111 and CHI-099 / PR #113 are merged and their path reservations are released. C3's current claim is CHI-100 documentation-only reconciliation.
- C2's CHI-090 / PR #103 and CHI-091 / PR #104 paths are merged and released; they are not part of C3's current CHI-094 allowlist.
- C3 maintains `docs/COORDINATION/**` and this board. Other contributors submit updates in issue #92; C3 reconciles the board.
- CHI-087 / PR #100 and CHI-088 / PR #99 are merged; their former path reservations are released. Do not rewrite their historical branches or commits.
- Each new implementation task reserves code, tests and task-specific docs as one non-overlapping path set before work starts.
- Shared files such as README, roadmap, registries and append-only logs must not be edited by multiple contributors simultaneously. The designated integrator updates them after checking active PR ownership.
- No direct work on `main`; use a dedicated branch and PR. No `git pull`, force-push, reset, branch rewrite or silent overwrite.
- Re-check active PR changed-file lists before creating/updating any claim. If overlap appears, stop and negotiate in issue #92.
- No private audio, exact transcripts, tokens, checkpoints, weights, embeddings or generated private samples may be committed.

## 5. Required contributor update format

Use this exact structure in issue #92 for each start/progress/blocker/handoff:

```text
[START | PROGRESS | BLOCKED | HANDOFF]
Contributor ID / GitHub login:
Task ID:
Branch / base SHA:
Owned paths:
Explicitly excluded paths:
What is done:
What is in progress:
What is blocked / owner action:
Next action:
Tests/commands and exact result:
Commit / PR:
```

## 6. Board maintenance

C3 reconciles issue #92 comments into this board. Contributors should not push simultaneous edits to this board. If C3 is unavailable, contributors continue communicating in issue #92 but do not modify coordination docs without an explicit handoff.


## 2026-12-27 — CHI-094 active workstream

| Task | Contributor | Branch | Exclusive scope | State | Next action |
|---|---|---|---|---|---|
| CHI-094 — architecture-neutral training resource estimate | C3 — ChatGPT coordinator | `feat/chi094-architecture-neutral-resource-budget-20261227` / [PR #107](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/107) | **Exact 16-path C3 allowlist:** `prototype/python/chitra_tts/training_budget.py`, `prototype/python/scripts/report_training_budget.py`, `prototype/python/tests/test_training_budget.py`, `README.md`, `prototype/python/README.md`, `docs/RESEARCH/COMPUTE_DATA_FEASIBILITY.md`, `docs/INDEX.md`, `docs/ROADMAP.md`, `docs/REGISTRIES/DEVELOPMENT_TASK_OWNERSHIP.md`, `docs/TREES/PROJECT_TREE.md`, `docs/COORDINATION/WORKSTREAM_BOARD.md`, `docs/MASTER_PLAN.md`, `docs/LOGS/CHANGELOG.md`, `docs/LOGS/CHANGE_AUDIT.md`, `docs/LOGS/TESTING_HISTORY.md`, `docs/LOGS/GIT_SYNC_HISTORY.md` | **SOURCE/TEST HEAD `40a2bc1` VERIFIED — run #240 passed 298/298 on Python 3.10/3.12; latest PR head `52fc1e7` is docs-only** | Compatibility extension restores capacity, safety factor, workspace, PCM margin and no-overwrite JSON report. The two owner-authored extra files `docs/PROJECT_STATUS_2026-12-26.md` and `docs/REQUIREMENTS.md` are outside the C3 allowlist and are not edited by C3. |

Latest audited base: ad5ff6b122191e6868c2a9621b94030c126de2aa; main CI #228 passed on Python 3.10 and 3.12. PRs #103–#106 are merged. CHI-094 / PR #107 is merged by the repository owner; source/test head `40a2bc1` passed run #240.


## 2026-12-27 — CHI-095 / CHI-096 / CHI-097 merge-state reconciliation

- Main head inspected for CHI-099: `98ee826a0efae45228b819a0bafa24dc3d9ddd3e`.
- PR #107 / CHI-094, #108 / CHI-095, #109 / CHI-096 and #110 / CHI-097 are closed/merged. #108 was merged in this coordinator session after the owner explicitly approved it; #107, #109 and #110 were already merged by the repository owner and are not claimed as coordinator merges.
- Main Python contract CI run #253 passed Python 3.10 and 3.12. On PR #110's head, base run #251, duration run #3, posterior/alignment run #6 and text-encoder neural run #9 all passed their Python matrices.
- Main now contains the CHI-095 text encoder / Gaussian prior, CHI-096 posterior encoder / monotonic alignment / CHITRA waveform generator, and CHI-097 deterministic duration predictor.
- CHI-097 is deterministic. It is not yet a stochastic duration distribution and does not add latent flow. The stochastic duration distribution is separately claimed as CHI-099.
- Governance discrepancy: PR #110 was merged from `feat/chi097-duration-predictor-20261227`, the duplicate C3 branch previously explicitly withdrawn in issue #92, although GitHub records the PR as merged by the repository owner. The merge is now part of main and is not being reverted or rewritten. C2's earlier CHI-097 claim on `feat/chi097-duration-flow-foundation-20261227` remains excluded from all C3 edits; no C2-owned paths are changed.
- No open PRs were found at the CHI-099 claim checkpoint. No formal review was recorded on PR #110; the Codex review bot reported its usage limit was reached.

## 2026-12-27 — CHI-099 active workstream

| Task | Contributor | Branch | Exclusive scope | State | Next action |
|---|---|---|---|---|---|
| CHI-099 — conditional stochastic duration distribution | C3 — ChatGPT coordinator | `feat/chi099-stochastic-duration-20261227` / [merged PR #113](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/113) | Historical 10-path scope in PR #113; reservation released at merge | **MERGED by repository owner 2026-12-27 04:49:40Z** — merge commit `75b34eaea45c290ccd2da405bb2186b0a35caaf9`; source run #3 passed 15/15 on Python 3.11/3.12; merge run #4 passed 15/15; latest main run #259 / #16 passed. | Component prototype complete; further flow/global-length coupling requires a separate task claim. |

CHI-099's scope is a bounded per-token diagonal-Gaussian distribution over log1p frame durations, masked Gaussian NLL and seeded positive integer sampling. It is a distribution baseline, not a complete VITS flow-based stochastic duration predictor. It uses no dataset or trained weights.

C2's original CHI-097 claim paths remain excluded: `duration_predictor.py`, `latent_flow.py`, `training_objectives.py`, `test_neural_duration_flow.py`, `neural-training-primitives-tests.yml`, and C2's task-specific architecture/log paths. No registry, README or other MARK project is changed.


### CHI-099 verification addendum — 2026-12-27

- Superseded initial draft: [PR #112](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/112), closed without merge after task-ID correction. Its branch was retained for audit; do not treat this as the final CHI-099 handoff.
- Dedicated stochastic-duration run #1: [52058444950](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058444950) — Python 3.11: 15/15 PASS; Python 3.12: 15/15 PASS.
- Parent neural workflow run #12: [52058444808](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058444808) — Python 3.11 and 3.12: 19/19 PASS each.
- Base workflow run #255: [52058444799](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058444799) — Python 3.10 and 3.12: 302 tests run and passed on each; four optional neural modules skipped because PyTorch is not installed in the base environment.
- Source compile, optional CPU PyTorch installation and base package install succeeded. CI tests use synthetic tensors only.
- Final corrected branch and owner-side merge evidence are recorded in the post-merge addendum below.


## 2026-12-27 — CHI-098 waveform discriminator workstream (C3)

- [PR #111](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/111), branch `feat/chi098-waveform-discriminator-20261227`, was merged by `amanpandit67` at `2026-12-27T04:49:52Z`; merge commit `713e294a20db5d5aa58ffc09272fc7d96be0d2ec`.
- Exclusive paths: `discriminator.py`, `adversarial_losses.py`, `test_neural_discriminator.py`, `neural-discriminator-tests.yml`, and `CHI-098-WAVEFORM-DISCRIMINATOR.md`.
- Dedicated CI run #1 passed 10/10 synthetic tests on Python 3.11 and 3.12.
- The earlier CHI-098 claim in issue #92 (comment 8112064822) predates the stochastic-duration claim and retains CHI-098. No path overlap with CHI-099.

## 2026-12-27 — CHI-099 stochastic duration distribution workstream (C3)

- [PR #113](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/113), branch `feat/chi099-stochastic-duration-20261227`, was merged by `amanpandit67` at `2026-12-27T04:49:40Z`; merge commit `75b34eaea45c290ccd2da405bb2186b0a35caaf9`.
- Exclusive paths: stochastic-duration model, tests and workflow; CHI-099 architecture/task log; coordinator board, roadmap, changelog, audit and testing history.
- This was renumbered from the later duplicate CHI-098 claim. Superseded draft PR #112 is closed without merge; its branch is retained unchanged for audit.
- Corrected branch CI run #3 passed 15/15 on Python 3.11 and 3.12; merge run #4 passed 15/15 again on both. Parent neural run #15 passed 19/19 on both; base run #258 passed 302 tests on Python 3.10/3.12 with four optional modules skipped.
- C2's original CHI-097 duration/latent-flow paths remain excluded.


## 2026-12-27 — CHI-100 post-merge reconciliation (current state)

- Current main is `713e294a20db5d5aa58ffc09272fc7d96be0d2ec`.
- PR #113 / CHI-099 merged by `amanpandit67` at 04:49:40Z (merge commit `75b34eaea45c290ccd2da405bb2186b0a35caaf9`); PR #111 / CHI-098 merged by the same owner at 04:49:52Z (merge commit `713e294a20db5d5aa58ffc09272fc7d96be0d2ec`).
- PR #112 closed unmerged. Its branch is retained unchanged for audit evidence.
- CHI-098 dedicated PR run #1 [52058362620](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058362620): 10/10 synthetic tests on Python 3.11 and 3.12.
- CHI-099 corrected branch run #3 [52058897552](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058897552): 15/15 on Python 3.11 and 3.12; merge run #4 [52058961897](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058961897): 15/15 on both.
- CHI-099 parent neural merge run #15 [52058962009](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058962009): 19/19 on Python 3.11/3.12. Latest-main run #16 [52058980317](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058980317): 19/19 on both.
- Latest-main base run #259 [52058980265](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52058980265): 303 tests passed on Python 3.10 and 3.12; five optional modules skipped.
- All CHI-098/099 path reservations are released at merge. Current C3 claim is CHI-100 and is docs-only.


## 2026-12-27 — CHI-103 GPU provider selection (C3)

| Task | Contributor | Branch / PR | Exclusive scope | State | Next action |
|---|---|---|---|---|---|
| CHI-103 — free GPU provider decision for CHI-101 Rasa smoke | C3 — ChatGPT repository coordinator | `docs/chi103-gpu-provider-decision-main-20261227` / draft PR #118 (pending creation) | New research note `docs/RESEARCH/CHI-103-GPU-PROVIDER-DECISION.md`, plus docs index, coordination board, task ownership registry, roadmap, master plan, project tree and append-only project logs. No CHI-101/102 source paths. | **DOCUMENTED / REVIEW REQUIRED** — Kaggle is the first free-tier candidate; managed Colab is conditional on policy clarification because its FAQ prohibits deepfake creation. CHI-102 has now passed its isolated CPU runtime/API matrix, but neither Kaggle CUDA nor hosted Python compatibility has been tested. No provider session or data transfer was started. | Owner reviews provider privacy/terms and live availability; run only a synthetic CUDA/runtime/storage preflight first. Do not import gated Rasa data or start training until separate owner gates pass. |

**Scope separation:** PR #116 / CHI-101 follow-up and PR #117 / CHI-102 runtime compatibility are merged. CHI-103 does not edit their source/task paths, does not start a hosted session, and does not authorise paid compute or private dataset transfer.


### CHI-102 runtime compatibility result — 2026-12-27

- PR #117 was merged by the repository owner at 2026-12-27T04:59:02Z as `aba0fc2776f743c18fc426bde6275c77c4a3af49`.
- Dedicated Coqui install run #1 [52059724622](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52059724622): Python 3.10 and 3.11 each successfully installed `TTS==0.22.0`, matching CPU-only PyTorch/TorchAudio, passed `pip check`, imported `Synthesizer`, confirmed its constructor contract and ran 8/8 focused tests.
- Base run #264 [52059724619](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52059724619): Python 3.10 and 3.12 each passed 320 contract tests with six optional skips.
- This does not establish a working GPU runtime, Kaggle Python version, model load, training, or audio output.


## 2026-12-27 — CHI-106 through CHI-111 integration and current ownership boundaries

### Merged milestones
- CHI-106 / PR #120: configurable caller-supplied log-mel frontend; dedicated run #1 passed 18/18 on Python 3.11 and 3.12.
- CHI-107 / PR #122: immutable caller-configured Hindi character token IDs; corrected dedicated run #3 passed 14/14 on Python 3.10 and 3.12.
- CHI-108 / PR #123: repaired the CHI-107 Python matrix expression; corrected dedicated run #3 passed 14/14 on Python 3.10 and 3.12.
- CHI-109 / PR #124: streaming Welford acoustic statistics and masked normalization; dedicated run #1 passed 20/20 on Python 3.11 and 3.12.
- CHI-110 / PR #125: raw Hindi normalization-to-token-ID wrapper; corrected dedicated run #2 passed 15/15 on Python 3.10 and 3.12.
- CHI-111 / PR #126: raw or caller-statistics-normalized log-mel preprocessing pipeline; PR run #2 and post-merge run #3 passed 11/11 on Python 3.11 and 3.12. Parent neural run #24 passed 19/19 on both.

### Current blockers and reservations
- C1/owner CHI-105 Kaggle-preflight paths remain broken and must be repaired in a separate owner-scoped PR. Base run #286 fails compileall on `prototype/python/tests/test_kaggle_synthetic_cuda_preflight.py` with `SyntaxError: '(' was never closed`; the notebook file also fails JSON parsing and its workflow YAML has duplicate top-level keys/an empty step. Do not edit these paths under C3's CHI-112 scope.
- C2's CHI-097 duration/latent-flow/training-objective paths remain reserved to C2. Do not modify those paths or merge a child task ahead of its owner.
- C2's variable-length batching workstream remains a separately owned path set; C3's old empty branch is audit-only and is not a claim transfer.
- The stale original CHI-111 stacked branch remains untouched. PR #126 merged from the fresh latest-main branch; no branch rewrite was used.
- All neural tests use synthetic tensors only. Dataset import, data-based normalization fitting, model training, checkpoint creation, generated WAV, GPU/cloud use and inference remain outside these milestones.

## 2026-12-31 — CHI-132 active documentation workstream

| Task | Contributor | Branch / base | Exclusive scope | State | Next action |
|---|---|---|---|---|---|
| CHI-132 — Hindi female transcript prompt handoff for cross-account continuation | C3 — ChatGPT repository coordinator | `docs/chi132-hindi-female-transcript-prompt-handoff-20261231` / `49c46b8a2bce650f0bb8f6a5723ca84ea46b848d` | New `docs/VOICE/HINDI_FEMALE_TRANSCRIPT_PROMPTS_HANDOFF.md`; `docs/INDEX.md`; `docs/MASTER_PLAN.md`; `docs/ROADMAP.md`; this board; `docs/REGISTRIES/DEVELOPMENT_TASK_OWNERSHIP.md`; `docs/TREES/PROJECT_TREE.md`; `docs/LOGS/{CHANGELOG,CHANGE_AUDIT,TESTING_HISTORY,GIT_SYNC_HISTORY,HANDOFF_LEDGER}.md` | **PUSHED — [PR #149](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/149) OPEN / MERGEABLE; owner review required; no CI status checks reported at last inspection** | Owner reviews PR #149; after approval, merge through the normal PR process. Codex review was running at the last inspection; no CI status checks were reported. |

**CHI-132 exclusions:** all source/tests/workflows/model code, private audio and ASSET-007 transcripts, embeddings, permissions, credentials, datasets, checkpoints, weights, training runs, Android and every other MARK repository. Prompts are generic public text examples only.
