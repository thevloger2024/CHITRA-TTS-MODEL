# CHITRA Team Coordination Charter

**Project:** MARK 39 — CHITRA TTS MODEL  
**Coordination issue:** [#94 — contributor status, task claims and non-overlap](https://github.com/thevloger2024/CHITRA-TTS-MODEL/issues/94)  
**Started:** 2026-12-27

## Purpose

This is the single repository-visible coordination guide for the three CHITRA workstreams. Use it with [DEVELOPMENT_TASK_OWNERSHIP.md](REGISTRIES/DEVELOPMENT_TASK_OWNERSHIP.md) for task reservations and issue #94 for contributor status updates, blockers and handoffs.

The assistant is invoked on demand. It does not continuously monitor GitHub or message contributors in the background. Every new task must begin with a fresh check of the issue, current main, branches and open PRs.

## Verified contributor picture

The repository's latest 100 commit records showed two GitHub accounts: `thevloger2024` and `kgsvideo2025-star`. The third workstream is the ChatGPT assistant operating in the owner's conversation; it is not a separate GitHub identity. If there is a third human contributor, the owner must confirm their exact GitHub handle before assigning them.

Historical commit activity is not proof of a contributor's current active task. Each contributor must confirm their current branch, task ID and exclusive file scope in issue #94.

## Three workstreams

### 1. Owner — `thevloger2024`

**Authority:** final architecture/model decisions, approvals, private local data access, Hugging Face gated access, speaker-rights/provenance decisions, hardware/runtime setup, and explicit authorization for real training, adaptation or release.

**Must remain owner-controlled:** Hugging Face tokens, private recordings, exact private transcripts, permission documents, embeddings, model checkpoints and generated private voice samples. Never paste or commit these.

### 2. Repository contributor — `kgsvideo2025-star`

**Observed historical focus:** R5 archive integrity/readiness validation, safe path and metadata handling, consent/readiness gates, and regression/security tests.

**Current assignment:** not assumed. Confirm the active task, branch, path allowlist, blockers and next steps in issue #94 before beginning another change. Do not infer current ownership from past commits.

### 3. ChatGPT assistant workstream

**Scope:** repository coordination, architecture and contract review, Hindi frontend quality, documentation/index/tree synchronization, test coverage and small software improvements only when the exact paths are unowned.

**Current reserved task:** CHI-085 — establish this charter, the shared issue protocol and task ownership synchronization. The assistant may take a later implementation task only after checking for concurrent claims and reserving a non-overlapping file allowlist.

**Explicit exclusions:** model training, private dataset access, speaker-rights decisions, selecting a replacement model, modifying model weights, publishing voice likenesses, and changing MARK 37 JARVIS or MARK 38 VAANI. These require owner action/approval or are outside this repository.

## Shared task status vocabulary

Use only these states and update them in issue #94 and the ownership register:

- **PLANNED** — proposed, not yet reserved.
- **ACTIVE** — task ID, branch and exact file allowlist are claimed.
- **BLOCKED** — work cannot proceed; state the exact missing prerequisite.
- **REVIEW** — implementation is complete and a PR is open.
- **DONE** — merged and required CI/evidence recorded.
- **RETIRED** — explicitly stopped by owner decision; preserve history.

Do not call an item DONE because code exists or a fake-provider test passes.

## Required task claim / status update

Every contributor posts this template in issue #94 before starting and at each meaningful transition:

```text
Contributor / GitHub handle:
Task ID:
Status:
Branch:
Base commit:
Exact files/directories owned:
Files explicitly out of scope:
What changed since last update:
Next planned work:
Dependencies / blockers:
Latest commit or PR:
Tests / evidence:
```

For a handoff, the outgoing owner marks the task BLOCKED or REVIEW, lists unfinished work and explicitly releases the path allowlist. The incoming owner acknowledges the handoff before editing.

## Non-overlap protocol

1. Read this charter and the ownership register.
2. Check issue #94 comments, open issues, open PRs, branch heads and PR changed-file lists.
3. Reserve a unique CHI task ID, a fresh branch and exact file/directory allowlist in issue #94 and the ownership register.
4. One contributor owns a given path at a time. If any file overlaps, do not edit it until both contributors agree on a handoff or split the scope.
5. Keep PRs small and logically complete. Do not push directly to main, force-push, reset, rewrite another contributor's branch or silently overwrite concurrent work.
6. Before a PR, compare against the latest main and inspect the full diff for unrelated changes, private assets and generated artifacts.
7. Update requirements/plans only when the implementation or approved decision changes. Append dated changelog, audit, testing and Git-sync evidence; do not rewrite historical entries.
8. Record exact commands, interpreter versions, test counts, CI run URLs and commit SHAs. Separate dependency-free contract tests from real Coqui runtime, actual training, real WAV generation and human listening.
9. If a contributor discovers an unexpected commit or changed file on main, pause and re-read the latest state before continuing. Never assume the original branch snapshot is still current.

## Current technical gates — do not duplicate work

- **Training:** no acoustic model/checkpoint is recorded as trained; gated Rasa import, isolated Coqui/PyTorch runtime and an actual training run remain pending.
- **Rasa baseline:** a separate baseline speaker; never label it ASSET-007.
- **ASSET-007:** the private R5 archive/readiness, transcript/alignment, multi-session sufficiency and purpose-specific rights gates remain blocked.
- **Inference:** adapter contracts and fake-synthesizer tests do not prove a real checkpoint/runtime or genuine CHITRA speech.
- **Android:** native Kotlin/Compose tester remains downstream of accepted real offline inference.
- **Model selection:** do not restore retired IndicF5 or silently select another model/voice.

## Recent coordination event

During the 2026-12-27 audit, the assistant found the CI documentation path-filter change had already landed on main in commit `6e4501d1ff8297e118eef31769a649f491de2515`, authored by `kgsvideo2025-star`. The assistant did not duplicate or overwrite that change. The current workflow includes documentation paths for push events. The pull_request path filter still covers Python source and the workflow file; any broader PR-trigger change must be a separate, reviewed task.

## Change log

- 2026-12-27: Charter established; issue #94 created as the shared contributor communication thread. Third human contributor identity remains unconfirmed.

## Strict Git operating rule — no pull

This is the team's required workflow:

- **Do not run `git pull` or `git pull --rebase` in this project.** This rule applies to all contributors and all CHITRA branches.
- Contributors publish work with `git push` to their own named feature/coordination branch, for example `git push -u origin feat/chi-XXX-short-description`.
- **Do not push directly to shared `main`** and do not force-push. "Push-only" means push your own branch, not overwrite the shared release branch.
- Before starting, inspect the latest `main`, open PRs and changed-file lists in GitHub. This is a read-only coordination check; it is not a pull.
- If `main` moves while a task is active, do not pull or overwrite. Pause, comment in issue #94, and agree a safe handoff. When necessary, create a fresh branch from the latest `main` and replay only your own commits after reviewing the diff; never copy stale files over newer main content.
- Merge to `main` only through a reviewed PR after checks and owner approval. A green CI result is not permission to bypass review.
- Never use `git push --force`, `--force-with-lease`, `git reset --hard` or destructive history rewrites on shared work.
- Contributors must acknowledge this policy in issue #94. The repository owner retains final control of merges.

This rule avoids the pull workflow that has caused friction while preserving isolated work, review and protection from overwriting another contributor's commits.

## Connected developer tools — assistant workstream

Use an available connected tool only where it matches the task and the owner has authorized the relevant project action. Do not claim every contributor has the same ChatGPT connections; availability is account/session-specific.

- **GitHub connector:** inspect CHITRA branches, commits, files, Actions, issues and PRs; create/update files on a named branch; review and manage PRs. For this assistant workstream, repository edits may create remote GitHub commits through the connector. Do not claim a local `git push` command was executed unless a real Git client confirms it.
- **Context7:** resolve and read current official library/framework/API documentation before implementing code against an unfamiliar or changing SDK/API.
- **Replit:** inspect or modify a Replit App only after resolving the exact existing app ID. It is not automatically a direct editor for this GitHub repository; do not create a second source of truth or duplicate CHITRA code into Replit without owner approval.
- **Coder:** provides an optional external app-builder handoff/link; it does not itself edit or push this GitHub repository. Do not treat a generated build brief as a committed code change.
- Use specialist tools only when relevant; report exactly which tool was used and what it changed. Keep one canonical CHITRA source of truth in this repository unless the owner approves another target.
