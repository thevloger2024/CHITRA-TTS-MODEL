# CHITRA Development Task Ownership

This register assigns bounded implementation work and records final PR/CI evidence. Completed entries remain for traceability.

## Completed task register

| Task ID | Responsibility | Branch | Status | Scope | Recorded |
|---|---|---|---|---|---|
| CHI-079 | Fail-closed validation of pinned Coqui 0.22.0 Hindi tokenizer | `fix/chi079-token-count-and-blank-guard-20261226` | DONE — PR #62; CI #157/#158 passed 210 tests on Python 3.10/3.12 | Tokenizer validator, tests and trainer integration | 2026-12-26 |
| CHI-080 | Normalize INR currency, numeric identifiers, leading zeroes and padded date/time values | `improve/hindi-number-and-currency-pronunciation` | DONE — PR #63; CI #159/#160 passed 214 tests on Python 3.10/3.12 | Hindi normalization, frontend tests and guide | 2026-12-26 |
| CHI-081 | Correct duplicate negative marker for high-precision INR values | `fix/negative-inr-decimal-sign-20261226` | DONE — PR #72; CI #161/#163 passed 216 tests on Python 3.10/3.12; audit PR #75 | INR normalizer and regression tests | 2026-12-26 |
| CHI-082 | Add private ASSET-007 R5 ZIP integrity and training-readiness preflight | `feat/asset007-r5-integrity-preflight-20261226` | DONE — PR #77; CI #166/#170 passed 224 tests on Python 3.10/3.12. Actual R5 remains BLOCKED. | Archive checker, CLI and synthetic ZIP tests | 2026-12-26 |
| CHI-083 | Add dataset-bound VITS resume, Hindi text fixes and separate local Rasa baseline evaluator | `feat/chi083-resume-hindi-review-and-rasa-baseline-cli-20261226` | DONE — PR #83; main CI #174 passed 241 tests on Python 3.10/3.12. Real runtime remains unverified. | Trainer/resume guards, normalization, Rasa CLI, tests and runbooks | 2026-12-26 |
| CHI-084 | Prevent private evaluation text leaking into Coqui logs and repair R5 checksum fixture newline/test discovery | `fix/chi083-ci-fixture-newlines-and-test-discovery-20261226` | DONE — PR #87/#89; main CI #181 passed 255 tests on Python 3.10/3.12 | stdout/stderr capture, regression test, synthetic R5 fixtures | 2026-12-26 |

## Ownership rules

1. Inspect current main and active PR file lists before reserving paths.
2. Avoid editing paths owned by another active PR; synchronize using normal merge commits, never force-push.
3. Update canonical requirements, ownership and append-only logs with final PR and CI evidence.
4. Distinguish source/contract tests from real model load, checkpoint training, speaker identity and audio quality.

## Completed coordination tasks

| Task ID | Responsibility | Owner | Branch / PR | Status | Scope | Recorded |
|---|---|---|---|---|---|---|
| CHI-085 | Establish three-workstream coordination charter and repository navigation links | C3 — ChatGPT coordinator | `coordination/chi085-team-charter-ci-coverage-20261227` / [merged PR #95](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/95) | DONE — merged 2026-12-26 | Coordination charter, ownership register, shared issue and CI/tool boundaries | 2026-12-27 |
| CHI-086 | Establish three-contributor workstream ownership and no-overlap controls | C3 — ChatGPT coordinator | `coordination/three-contributor-control-20261227` / [merged PR #96](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/96) | DONE — merged 2026-12-26 | Contributor roster, path reservation board, coordination protocol and navigation | 2026-12-27 |

## Active coordination tasks

| Task ID | Responsibility | Owner | Branch | Status | Exclusive scope | Recorded |
|---|---|---|---|---|---|---|
| CHI-087 | Bound CPU-only VITS smoke to at most 8 train and 2 validation samples; preserve full CUDA dataset | C3 — ChatGPT coordinator | `fix/chi087-bounded-cpu-smoke-sample-main-20261227` / [merged PR #100](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/100) | MERGED — owner merged 2026-12-26; run #208 passed 265/265 dependency-free tests on Python 3.10/3.12 and merge CI #216 passed both matrix jobs; Codex review found no major/unresolved issues | Training helper, trainer integration, four regression tests, runbook and project records; historical scope only, no active reservation | 2026-12-27 |
| CHI-088 | Strict private dataset manifest value validation | C2 — `kgsvideo2025-star` | `workstream/chi087-strict-private-manifest-validation-20261227` / [merged PR #99](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/99) | MERGED — owner merged 2026-12-26; PR CI #195 passed 264/264 dependency-free tests on Python 3.10/3.12; merge CI #217 passed both matrix jobs | `prototype/python/chitra_tts/private_dataset.py`, `prototype/python/tests/test_private_dataset.py`; historical scope only, no active reservation | 2026-12-27 |
| CHI-090 | Strict JSON integer validation for Rasa import-summary split counts | C2 — `kgsvideo2025-star` | `fix/chi090-rasa-summary-strict-counts-followup-20261227` / [merged PR #103](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/103) | MERGED — main CI #228 passed after integration; historical path reservation released | `prototype/python/chitra_tts/rasa_dataset.py`, `prototype/python/tests/test_rasa_dataset_validation.py` only | 2026-12-27 |
| CHI-091 | Redact rejected transcript details from Rasa importer summaries | C2 — `kgsvideo2025-star` | `fix/chi091-rasa-import-rejection-redaction-20261227` / [merged PR #104](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/104) | MERGED — main CI #228 passed after integration; historical path reservation released | `prototype/python/scripts/import_rasa_hindi_female.py`, `prototype/python/chitra_tts/rasa_import_safety.py`, `prototype/python/tests/test_rasa_import_safety.py` only | 2026-12-27 |
| CHI-092 | Reconcile merged CHI-087/088 status and append-only audit records | C3 — ChatGPT coordinator | `docs/chi092-postmerge-coordination-reconcile-20261227` / [merged PR #105](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/105) | MERGED — task complete; historical path reservation released | Original CHI-092 documentation allowlist; no current reservation | 2026-12-27 |

## Contributor confirmation required

- `thevloger2024`: owner/approver; confirm the exact third human contributor's GitHub handle if separate from the two accounts visible in recent commit history.
- `kgsvideo2025-star`: confirmed C2 owner of CHI-090 PR #103 (`rasa_dataset.py`, `test_rasa_dataset_validation.py`) and CHI-091 PR #104 (`import_rasa_hindi_female.py`, `rasa_import_safety.py`, `test_rasa_import_safety.py`); do not edit those reserved paths.
- ChatGPT assistant: coordination/documentation and unowned contract/test work only; invoked on demand, not a background GitHub monitor.

## Additional ownership protocol

5. Every new task must be claimed in issue #92 with a unique CHI ID, branch, base commit, exact owned paths, excluded paths, next work and test evidence.
6. A path is exclusively owned until an explicit handoff is acknowledged; overlapping changes stop until the owners agree on a split or handoff.
7. Re-check main, open PRs and changed-file lists immediately before implementation and before PR creation. A newer main commit supersedes an old snapshot; preserve it rather than copying stale files.
8. Do not represent a historical contributor focus as a current assignment. Contributor status must be confirmed by that contributor.
9. See [TEAM_COORDINATION.md](../TEAM_COORDINATION.md) and [shared issue #92](https://github.com/thevloger2024/CHITRA-TTS-MODEL/issues/92).

## Strict no-pull / branch-push policy — all contributors

- `git pull` and `git pull --rebase` are prohibited for CHITRA work.
- Push commits only to the contributor's own isolated branch with `git push -u origin <own-branch>`.
- Direct pushes to `main`, force-pushes, shared-branch rewrites and destructive resets are prohibited.
- Check latest main, PRs and changed-file lists through GitHub before starting; this is a read-only coordination check, not a pull.
- If main advances during work, stop and coordinate in issue #92. Do not pull or overwrite. Rebase/replay only your own work on a fresh branch from latest main after checking the diff, or ask the owner for a handoff.
- Merge to main only by reviewed PR and owner approval.
- Required acknowledgement: every contributor confirms the rule in [issue #92](https://github.com/thevloger2024/CHITRA-TTS-MODEL/issues/92).
## Active coordination and reservation register — 2026-12-27

| Task | Contributor | Branch | Scope / exclusive paths | Status |
|---|---|---|---|---|
| CHI-085 — CPU-only VITS safety | C1 — `thevloger2024` | [merged PR #91](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/91) | CPU opt-in and one-epoch/batch-size-one guard; historical 11 paths | MERGED — its full-dataset sample-count finding was resolved by CHI-087 / PR #100 |
| CHI-086 — three-contributor coordination | C3 — ChatGPT coordinator | `coordination/three-contributor-control-20261227` / [merged PR #96](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/96) | `docs/COORDINATION/**`, `docs/INDEX.md`, `docs/MASTER_PLAN.md`, `docs/REGISTRIES/DEVELOPMENT_TASK_OWNERSHIP.md`, `docs/TREES/PROJECT_TREE.md`, `docs/LOGS/GIT_SYNC_HISTORY.md` | MERGED — coordination source now on main |
| CHI-087 — bounded CPU-only VITS smoke | C3 — ChatGPT coordinator | [merged PR #100](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/100) | Training helper, trainer integration, tests and runbook | MERGED — 265/265 tests on Python 3.10/3.12; Codex review found no major issues; reservation released |
| CHI-088 — strict private dataset manifest validation | C2 — `kgsvideo2025-star` | [merged PR #99](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/99) | `private_dataset.py`, `test_private_dataset.py` | MERGED — 264/264 tests on Python 3.10/3.12; reservation released |
| CHI-090 — strict Rasa import-summary counts | C2 — `kgsvideo2025-star` | `fix/chi090-rasa-summary-strict-counts-followup-20261227` / [open PR #103](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/103) | `rasa_dataset.py`, `test_rasa_dataset_validation.py` only | IMPLEMENTED / TESTED — run #221 passed 269/269 on Python 3.10 and 3.12; owner review/merge pending |
| CHI-091 — Rasa importer rejection privacy | C2 — `kgsvideo2025-star` | `fix/chi091-rasa-import-rejection-redaction-20261227` / [PR #104](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/104) | `import_rasa_hindi_female.py`, `rasa_import_safety.py`, `test_rasa_import_safety.py` | IMPLEMENTED; both focused privacy tests pass on Python 3.10/3.12; full suite waits for CHI-090 PR #103 integration |
| CHI-092 — post-merge coordination reconciliation | C3 — ChatGPT coordinator | `docs/chi092-postmerge-coordination-reconcile-20261227` / [draft PR #105](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/105) | Ten docs paths: README, project status, roadmap, requirements, workstream board, ownership registry, master plan and three audit logs | DRAFT / OWNER REVIEW PENDING — keep unmerged until CHI-090 main CI is green |
| OWNER-GATE-001 — gated Rasa access/import | C1 — repository owner | Owner private local environment; no Git path reservation | Owner accepts dataset terms, keeps HF_TOKEN local, imports and validates privately | BLOCKED / owner action |
| C2 contributor registration | `kgsvideo2025-star` — confirmed C2 | Completed claims: CHI-090 / PR #103 and CHI-091 / PR #104 | Historical exact allowlists recorded above; new work requires a new claim | REGISTERED / PRIOR CLAIMS COMPLETE |

The workstream board in [COORDINATION/WORKSTREAM_BOARD.md](../COORDINATION/WORKSTREAM_BOARD.md) is authoritative for current claims. These active entries do not change or supersede completed CHI-079–CHI-084 records.


## 2026-12-27 — CHI-094 active claim

| Task ID | Responsibility | Owner | Branch / PR | Status | Exact path scope |
|---|---|---|---|---|---|
| CHI-094 | Architecture-neutral training memory and PCM storage estimator | C3 — ChatGPT coordinator | `feat/chi094-architecture-neutral-resource-budget-20261227` / [PR #107](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/107) | Source/test head `40a2bc1` passed run #240 with 298/298 on Python 3.10 and 3.12; latest PR head `52fc1e7` is documentation-only. Intermediate runs #235–#237 remain recorded failures. Compatibility updates restore safety factor, workspace, capacity checks, PCM margin and no-overwrite JSON output. | Exact 16-path C3 allowlist: the three training_budget source/script/test files; root and Python READMEs; compute feasibility, docs index, roadmap, workstream board, ownership registry, master plan, project tree, changelog, change audit, testing history and Git sync history. `docs/PROJECT_STATUS_2026-12-26.md` and `docs/REQUIREMENTS.md` are owner-authored additions, outside C3's edits. | 2026-12-27 |


## 2026-12-27 — CHI-103 claim

| Task ID | Responsibility | Owner | Branch / PR | Status | Exact path scope |
|---|---|---|---|---|---|
| CHI-103 | Compare no-cost Kaggle/Colab suitability for the CHI-101 Rasa baseline smoke and record safe preflight/data-storage gates | C3 — ChatGPT repository coordinator | `docs/chi103-gpu-provider-decision-main-20261227` / draft PR #118 (pending creation) | Research/documentation only; owner review required; no provider account, corpus or GPU session used. | `docs/RESEARCH/CHI-103-GPU-PROVIDER-DECISION.md`, `docs/INDEX.md`, `docs/COORDINATION/WORKSTREAM_BOARD.md`, this registry, `docs/ROADMAP.md`, `docs/MASTER_PLAN.md`, `docs/TREES/PROJECT_TREE.md`, and `docs/LOGS/{CHANGELOG,CHANGE_AUDIT,TESTING_HISTORY,GIT_SYNC_HISTORY}.md`. CHI-101/102 code and task paths are explicitly excluded. |

## 2026-12-27 — CHI-123 current documentation claim

| Task ID | Responsibility | Owner | Branch / PR | Status | Exact path scope |
|---|---|---|---|---|---|
| CHI-123 | Record owner-provided Colab training audit, checkpoint integrity and exact-resume limitations; reconcile current CI and project status | C3 — ChatGPT coordinator | docs/chi123-colab-training-audit-20261227 / draft PR #138 | DRAFT — documentation-only; awaiting owner review | AGENTS.md; README.md; docs/INDEX.md; docs/MASTER_PLAN.md; docs/ROADMAP.md; docs/COORDINATION/WORKSTREAM_BOARD.md; docs/REGISTRIES/DEVELOPMENT_TASK_OWNERSHIP.md; docs/TREES/PROJECT_TREE.md; docs/LOGS/CHI-123-REAL-DATA-TRAINING-AUDIT.md; docs/LOGS/CHANGELOG.md; docs/LOGS/CHANGE_AUDIT.md; docs/LOGS/TESTING_HISTORY.md; docs/LOGS/GIT_SYNC_HISTORY.md |

CHI-123 source boundary: no Python source, test, workflow, model, private dataset or artifact path is included. It does not release any C1/C2 claim. The step-500 checkpoint and all private training data remain in the owner's Drive, outside Git.

### CHI-123 next-owner handoff

- Exact resume support needs a separate source/test task with persisted batch position and the required sampler/RNG/config state. Do not promise an exact continuation from the current step-500 checkpoint.
- The full custom model/trainer CI failure is a separate synthetic CLI stdout/JSON contract issue; it was not changed by CHI-123.
- Owner review is required before merging the documentation PR. The C3 role remains coordination, documentation routing and unowned contract/test work only.

## 2026-12-27 — CHI-124 active claim

| Task ID | Responsibility | Owner | Branch / PR | Status | Exact path scope |
|---|---|---|---|---|---|
| CHI-124 | Implement exact checkpoint resume (`batch_cursor`, `batch_size`, RNG states) and fix synthetic CLI stdout/JSON test | C2 — `kgsvideo2025-star` | `fix/chi124-exact-resume-and-cli-json-20261227` / PR pending | IMPLEMENTED / local dependency-free tests passed; PyTorch CI pending | `prototype/python/chitra_tts/neural/trainer.py`, `prototype/python/tests/test_chitra_full_model_and_trainer.py`, `README.md`, `docs/MASTER_PLAN.md`, `docs/ROADMAP.md`, `docs/COORDINATION/WORKSTREAM_BOARD.md`, `docs/REGISTRIES/DEVELOPMENT_TASK_OWNERSHIP.md`, `docs/LOGS/{CHANGELOG,CHANGE_AUDIT,TESTING_HISTORY,GIT_SYNC_HISTORY}.md` |


## CHI-132 — Hindi female transcript prompt continuity (2026-12-31)

| Task ID | Responsibility | Owner | Branch / PR | Status | Exact path scope |
|---|---|---|---|---|---|
| CHI-132 | Publish a self-contained, cross-account handoff for 110 generic Hindi female voice prompts; record grammar QA, sentence-length rule, recording standard and next-batch instructions | C3 — ChatGPT repository coordinator | `docs/chi132-hindi-female-transcript-prompt-handoff-20261231` (base `49c46b8a2bce650f0bb8f6a5723ca84ea46b848d`; [PR #149](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/149)) | PUSHED / PR #149 OPEN, MERGEABLE / OWNER REVIEW REQUIRED | `docs/VOICE/HINDI_FEMALE_TRANSCRIPT_PROMPTS_HANDOFF.md`, `docs/INDEX.md`, `docs/MASTER_PLAN.md`, `docs/ROADMAP.md`, `docs/COORDINATION/WORKSTREAM_BOARD.md`, this ownership register, `docs/TREES/PROJECT_TREE.md`, and `docs/LOGS/{CHANGELOG,CHANGE_AUDIT,TESTING_HISTORY,GIT_SYNC_HISTORY,HANDOFF_LEDGER}.md` |

The prompt file is a generic recording-script seed, not private ASSET-007 transcript data, a verified corpus or training evidence. Historical masculine first-person lines are preserved and separately flagged for female-speaker correction before recording. The latest owner length rule remains 2–4 words for future batches.
