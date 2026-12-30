# CHITRA Contributor Roster

**Source of truth:** [coordination issue #92](https://github.com/thevloger2024/CHITRA-TTS-MODEL/issues/92)  
**Last reconciled:** 2026-12-30

This roster distinguishes observed GitHub identities from human/agent identity. A GitHub username does not prove which AI tool or person operated it.

| Contributor ID | Observed / declared identity | Role | Current assignment | Registration state |
|---|---|---|---|---|
| C1 | Repository owner: `thevloger2024` | Project owner; sole authority for owner-only dataset access, private-data handling, voice/data rights decisions and training authorization | CHI-085 CPU-only training safety PR #91; also owns owner-only Rasa data/rights gates | GitHub identity confirmed by open PR #91; pending resolution of its review finding and PR checks |
| C2 | Historical PR author login: `kgsvideo2025-star` | Technical contributor; previously authored PRs in this repository. Human/agent/tool identity and current plan must be self-confirmed | No new task/path is assigned yet. Must post START/registration in issue #92 before editing | GitHub login observed; present identity/plan unconfirmed |
| C3 | ChatGPT repository-coordination agent (this session) | Coordination, path-lock administration, repo-state reconciliation, documentation routing and handoff tracking | CHI-086; coordination docs only. Does not edit CHI-085 owned paths | Role declared; GitHub connector actions use the connected GitHub authorization and may be attributed to its login |

## Mandatory research-first reading gate and contributor roles — CHI-129

Before every task, every contributor/agent must complete the full reading gate in `AGENTS.md` and post `[READ-GATE PASS | CHI-XXX]` in coordination issue #92 before editing. The acknowledgement must identify the task, branch/base SHA and exact exclusive paths. Repeat this process for every new task; a previous acknowledgement is not a blanket approval. The workstream board must record the task and path ownership before implementation.

- **C1 — Project owner:** Read the same complete research/planning set. Retains sole authority for owner-only dataset access, speaker rights/consent, dataset acceptance, training authorization, external model/architecture changes and release approval. Any such decision must be explicit and written.
- **C2 — Technical contributor:** Read the complete set, self-confirm the GitHub and agent/tool identity, claim a unique task and exact paths, implement only that scope, and report tests, limitations and handoff without crossing another contributor's path lock.
- **C3 — Repository coordinator (ChatGPT role):** Read the complete set, verify each READ-GATE PASS and current path ownership, inspect current main/PR state, and maintain the board/index/handoff continuity. C3 does not make owner-only rights, dataset, training or architecture decisions.
- **Any future contributor or agent:** Register its person/agent/tool identity, task ID, branch, base SHA and owned/excluded paths in issue #92 and the roster/board before editing. No unregistered agent may begin work.

Research reports are review inputs, not approvals. Any conflict with an existing owner-approved decision must be escalated to C1 and preserved until a separate written decision is recorded.

## Evidence and limits

- The repository's first 90 pull requests show two distinct PR-author logins: `thevloger2024` (19 PRs) and `kgsvideo2025-star` (71 PRs).
- Open PR #91 identifies the owner login `thevloger2024` as author of CHI-085. Its current state is draft; a Codex review comment flags that batch-size one still processes the whole training set, so the smoke path may not be sufficiently bounded. The owner must review/resolve the finding before the task is considered complete.
- This does not prove that only two tools/people have participated. A third distinct GitHub login is not established by that PR history.
- C3 is explicitly the ChatGPT coordinator, not a claim that ChatGPT has a separate GitHub account. The connector may record GitHub writes under the connected account.
- If the owner intended a different third contributor/agent, that person must add their GitHub login and agent/tool identity as a comment on issue #92. The owner/coordinator will update this roster and workstream board without guessing.

## What each contributor is expected to report

**C1 — Owner**
- Continue CHI-085 in the existing PR #91 only; do not create a duplicate task/branch.
- Review the Codex finding that a one-epoch pass over all training samples can still mean thousands of CPU optimizer steps. Ensure the smoke path is bounded by a subset or an explicit step/sample cap before calling it a smoke test.
- Accept the gated Rasa dataset terms within the owner's own Hugging Face account, if/when proceeding.
- Keep HF_TOKEN private and perform private imports on a local/approved machine.
- Confirm whether the Rasa baseline experiment and any ASSET-007 activity are authorized after their independent gates pass.
- Report sanitized aggregate evidence only. Do not upload audio, exact transcripts, model files or credentials.

**C2 — Technical contributor**
- Confirm the human/agent/tool identity behind `kgsvideo2025-star` and whether this account is one of the three active contributors.
- State current task IDs, exact paths, branches, base SHAs, status, tests and next actions in issue #92.
- Avoid every path currently claimed by C1's PR #91 and C3's CHI-086 PR.
- Claim a new task/path set only after C3 records it in the workstream board.

**C3 — ChatGPT coordinator**
- Maintain the roster, workstream board and coordination protocol.
- Inspect current main, active PR changed-file lists and existing ownership before every task assignment.
- Prevent duplicate task IDs and overlapping path claims; record unclaimed work as unassigned rather than assuming ownership.
- Consolidate contributor progress/verification into the project's canonical records only after checking current PR ownership and review/merge state.
- Do not make private-data, voice-rights, dataset-acceptance or training-authorization decisions for the owner.

## Registration comment template

Each contributor should copy this into issue #92 and fill it in:

```text
Contributor ID:
GitHub login:
Person/agent/tool identity:
Current task ID:
Branch:
Base SHA:
Owned paths:
Excluded paths:
Implemented:
In progress:
Blocked / required owner action:
Next planned work:
Tests/commands and latest results:
Handoff / PR:
```
