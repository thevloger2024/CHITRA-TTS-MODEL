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

## Active coordination and reservation register — 2026-12-27

| Task | Contributor | Branch | Scope / exclusive paths | Status |
|---|---|---|---|---|
| CHI-085 — CPU-only VITS safety | C1 — `thevloger2024` | `fix/chi085-cpu-smoke-only-guard-20261227` / [draft PR #91](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/91) | CPU policy helper, trainer guard, regression tests and CHI-085 runbook/status/docs paths claimed in PR #91 | IN PROGRESS — Codex review has an unresolved finding that a full-dataset epoch is not necessarily a bounded CPU smoke; owner to address and pass CI |
| CHI-086 — three-contributor coordination | C3 — ChatGPT coordinator | `coordination/three-contributor-control-20261227` / [open PR #96](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/96) | `docs/COORDINATION/**`, `docs/INDEX.md`, `docs/MASTER_PLAN.md`, `docs/REGISTRIES/DEVELOPMENT_TASK_OWNERSHIP.md`, `docs/TREES/PROJECT_TREE.md`, `docs/LOGS/GIT_SYNC_HISTORY.md` | OPEN / REVIEWABLE — zero changed-path overlap with PR #91 |
| OWNER-GATE-001 — gated Rasa access/import | C1 — repository owner | Owner private local environment; no Git path reservation | Owner accepts dataset terms, keeps HF_TOKEN local, imports and validates privately | BLOCKED / owner action |
| C2 registration | `kgsvideo2025-star` historical PR login | Not assigned | No paths reserved | Awaiting identity, tool and next-task confirmation in issue #92 |

The workstream board in [COORDINATION/WORKSTREAM_BOARD.md](../COORDINATION/WORKSTREAM_BOARD.md) is authoritative for current claims. These active entries do not change or supersede completed CHI-079–CHI-084 records.
