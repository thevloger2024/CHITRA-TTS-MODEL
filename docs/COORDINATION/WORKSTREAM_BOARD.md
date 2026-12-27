# CHITRA Workstream Board — 3 Contributors

**Coordination issue:** [#92](https://github.com/thevloger2024/CHITRA-TTS-MODEL/issues/92)  
**Last reconciled:** 2026-12-27  
**Current main head inspected:** `ad5ff6b122191e6868c2a9621b94030c126de2aa`  
**Latest main CI at claim time:** [run #228](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52050332608) — successful on Python 3.10 and 3.12 after PRs #103–#106 merged.
**Purpose:** one owner per task and one active owner per file path.

## 1. Current claims and recent completed tasks

| Task | Contributor | Branch / PR | Exact path reservation | State | Next action |
|---|---|---|---|---|---|
| CHI-087 — bounded CPU-only VITS smoke | C3 — ChatGPT coordinator | `fix/chi087-bounded-cpu-smoke-sample-main-20261227` / [merged PR #100](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/100) | Historical 15-file scope from PR #100; reservation released at merge | **MERGED 2026-12-26 20:35:48Z** — merge commit `fbb9920497e89afd1abb588995c3f62e9d6b3f1f`; Codex reviewed source commit `39891aa` with no major/unresolved findings; run #208 passed 265/265 on Python 3.10 and 3.12; merge CI #216 succeeded on both versions. |
| CHI-088 — strict private dataset manifest validation | C2 — `kgsvideo2025-star` | `workstream/chi087-strict-private-manifest-validation-20261227` / [merged PR #99](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/99) | `prototype/python/chitra_tts/private_dataset.py`, `prototype/python/tests/test_private_dataset.py`; reservation released at merge | **MERGED 2026-12-26 20:36:02Z** — merge commit `a465d0de77f73218dbc3d2c37a1f00397463724c`; PR #99 CI #195 passed 264/264 on Python 3.10 and 3.12; merge CI #217 succeeded on both. |
| CHI-085 — CPU-only VITS safety guard | C1 — `thevloger2024` | [merged PR #91](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/91) | Historical 11 paths; reservation released | **MERGED** | Its full-dataset CPU-sample-count review finding was resolved by the follow-up CHI-087 / PR #100. |
| CHI-086 — three-contributor coordination | C3 — ChatGPT coordinator | [merged PR #96](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/96) | Historical 8 paths; reservation released | **MERGED** | Coordination documents are present on main. |
| CHI-090 — strict Rasa import-summary count validation | C2 — `kgsvideo2025-star` | `fix/chi090-rasa-summary-strict-counts-followup-20261227` / [open PR #103](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/103) | `prototype/python/chitra_tts/rasa_dataset.py`, `prototype/python/tests/test_rasa_dataset_validation.py` only | **IMPLEMENTED / CI #221 GREEN — owner review pending** | Follow-up production validator fixes the test-first CHI-090 merge; 269/269 tests passed on Python 3.10 and 3.12. Main #220 remains at the prior failed state until PR #103 is merged. |
| CHI-091 — redact private Rasa importer rejection details | C2 — `kgsvideo2025-star` | `fix/chi091-rasa-import-rejection-redaction-20261227` / [open PR #104](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/104) | `prototype/python/scripts/import_rasa_hindi_female.py`, `prototype/python/chitra_tts/rasa_import_safety.py`, `prototype/python/tests/test_rasa_import_safety.py` | **IMPLEMENTED / FOCUSED TESTS PASS; FULL SUITE BLOCKED BY CHI-090** | PR #104 run #224: both privacy regression tests passed on Python 3.10/3.12; full suite fails only 8 CHI-090 summary-count cases still on main. After PR #103 merge, C2 must replay on fresh main and rerun full CI. |
| CHI-092 — post-merge coordination reconciliation | C3 — ChatGPT coordinator | `docs/chi092-postmerge-coordination-reconcile-20261227` / [draft PR #105](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/105) | `docs/COORDINATION/WORKSTREAM_BOARD.md`, `docs/REGISTRIES/DEVELOPMENT_TASK_OWNERSHIP.md`, `docs/MASTER_PLAN.md`, `docs/LOGS/CHANGELOG.md`, `docs/LOGS/CHANGE_AUDIT.md`, `docs/LOGS/GIT_SYNC_HISTORY.md`, `README.md`, `docs/PROJECT_STATUS_2026-12-26.md`, `docs/ROADMAP.md`, `docs/REQUIREMENTS.md` | **DRAFT PR #105 / OWNER REVIEW PENDING** | Ten docs-only files; no overlap with PR #103/#104 code/tests. Added dated current CI/model-gate addenda; historical entries preserved. No Python CI workflow is expected for this documentation-only diff; base main still has the known CHI-090 failure until PR #103 merges. |
| OWNER-GATE-001 — gated Rasa access/import and private corpus validation | C1 — repository owner | Owner's private local environment only; no Git path reserved | No public Git path; private data/token remain local | **BLOCKED / OWNER ACTION** | Owner accepts the gated Hugging Face terms in their account and performs the private import/verification. Keep HF_TOKEN and all private data out of chat/Git. |
| C2 active contributor | C2 — `kgsvideo2025-star` | PR #103 / CHI-090 and PR #104 / CHI-091 | Exact code/test paths are recorded in their respective active claim rows | **ACTIVE** | C2 owns both current code tasks; C3 does not modify those source/test paths. |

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
| 1 | Complete CHI-090 Rasa summary-count follow-up | PR #103 production validator is implemented and Python 3.10/3.12 CI #221 is green; owner review/merge remains | C2 — current claim |
| 2 | Complete CHI-091 Rasa importer rejection-message redaction | PR #104 production redaction is implemented; run #224 passed install/compile and both focused privacy tests on Python 3.10/3.12. Full suite is blocked by 8 CHI-090 failures still on main; replay on fresh main and rerun after PR #103 merges. | C2 — current claim |
| 3 | Complete CHI-092 post-merge documentation reconciliation | Draft PR #105 contains six docs-only files; hold merge until the CHI-090 fix is integrated and main CI is green | C3 — current claim |
| 4 | Design a CHITRA-owned Hindi acoustic model and vocoder feasibility prototype | The blueprint marks neural acoustic model/vocoder NOT IMPLEMENTED. First create a separately claimed, reproducible architecture/compute/data/licence feasibility prototype; preserve the from-scratch direction and avoid third-party pretrained weights/source. | New claim required |
| 5 | Install-test existing pinned Coqui runtime in isolated Python 3.10/3.11 only if still needed for separately approved baseline tooling | Separate disposable environment; matching PyTorch/TorchAudio; do not alter Python 3.12 contract environment | New claim required |
| 6 | Import and validate pinned Rasa baseline subset | Owner accepts gated terms, keeps HF_TOKEN private, imports full pinned data locally and passes all integrity/tokenizer checks | C1 owner executes privately |
| 7 | Train/evaluate separate Rasa baseline only if owner authorizes this baseline experiment | Accepted dataset, reviewed split, compatible runtime and suitable compute; Rasa speaker must remain distinct from ASSET-007 | New authorization/task required |
| 8 | Remediate ASSET-007 inventory, transcripts, word alignment, rights and multi-session data | Owner-controlled private source material, verified labels, sufficient sessions and purpose-specific rights | C1 owner/data gate |
| 9 | Train/adapt and validate ASSET-007 offline inference | All separate voice/data/model rights, local pack, compatible backend and real audio acceptance | New task claim required |
| 10 | Native Kotlin + Jetpack Compose Android tester and physical-device offline test | Approved trained model and real desktop inference first; no fake audio or system-TTS fallback | New task claim required |

## 4. Path ownership rules for all contributors

- C3 owns only the six CHI-092 documentation paths listed in the current claim row until its PR is merged/closed or explicitly released.
- C2's CHI-090 PR #103 is limited to `rasa_dataset.py` and `test_rasa_dataset_validation.py`; C2's CHI-091 PR #104 is limited to `import_rasa_hindi_female.py`, `rasa_import_safety.py` and `test_rasa_import_safety.py`. None of those paths is part of CHI-092.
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
| CHI-094 — architecture-neutral training resource estimate | C3 — ChatGPT coordinator | feat/chi094-architecture-neutral-resource-budget-20261227 | training_budget.py, report_training_budget.py, test_training_budget.py, Python/root README, compute feasibility note, docs index/roadmap/requirements/status/registry/tree/master plan and append-only logs | TESTED — PR #107 run #232 passed 292/292 on Python 3.10/3.12; open for owner review | Verify Python 3.10/3.12 CI. Does not select/implement CHI-093 model architecture or access private data. |

Latest audited base: ad5ff6b122191e6868c2a9621b94030c126de2aa; main CI run #228 passed on Python 3.10 and 3.12. PRs #103–#106 are merged. CHI-093 architecture selection is still owner-gated.
