# CHITRA — Three-Contributor Coordination

**Project:** MARK 39 — CHITRA TTS MODEL  
**Coordination issue:** [#92 — register contributors and prevent overlapping work](https://github.com/thevloger2024/CHITRA-TTS-MODEL/issues/92)  
**Started:** 2026-12-27  
**Initial main SHA inspected:** `68bdb1ebc2dd34b3a1ee25f4e2f26f96424e4e30`  
**Latest shared base observed:** `6e4501d1ff8297e118eef31769a649f491de2515`

This directory is the shared source of truth for contributor identity, task claims, file ownership, progress, blockers and handoffs. GitHub issue #92 is the live communication thread; the workstream board is the path-lock register.

## Non-negotiable rule: claim before edit

No contributor may start editing a source file, test, workflow or shared document until all of the following are recorded:
1. A unique task ID and a short intended outcome.
2. Exact owned file/path list and explicit excluded paths.
3. Contributor ID, GitHub login/agent identity and dedicated branch.
4. Current base SHA and relevant active PRs checked.
5. Planned verification and any owner-only gate.

A task claim is made in issue #92 first. The coordinator then records it in `WORKSTREAM_BOARD.md`. A branch existing by itself is not proof of ownership, but it is a stop signal until its creator/claimant is identified.

## One-path / one-owner policy

- One active contributor owns a path at a time. Never allow overlapping path lists.
- Do not edit another contributor's claimed paths, branch, tests or in-progress PR.
- Shared coordination files and the board are maintained by C3 (coordinator) only. Other contributors submit updates in issue #92; C3 transcribes the accepted state into the board.
- Shared audit/log/status/roadmap files are updated by one designated integrator only after checking all active PR file lists. Do not append to the same files simultaneously.
- If a task requires another owner's path, stop and request a handoff in issue #92 rather than editing it.
- If two branches unexpectedly touch the same path, pause the overlapping change and resolve ownership before continuing.

## Required status updates

Each contributor posts in issue #92:
- **START:** task ID, branch, base SHA, exact paths, planned work and tests.
- **PROGRESS:** completed items, current state, changed paths, verification and next step.
- **BLOCKED:** exact missing prerequisite, owner/action required, and files left untouched.
- **HANDOFF:** commit/PR, changed paths, tests/results, limitations and next owner/action.

Update after each meaningful milestone and before handing work to another contributor. Do not report a future intention as an implementation or a contract test as real inference.

## Standard task lifecycle

`PROPOSED → CLAIMED → IN_PROGRESS → REVIEW → MERGED → DONE`

Use `BLOCKED` when a prerequisite is missing and `RELEASED` when the owner intentionally gives up a claim. A claim remains active until the PR is merged or the owner explicitly releases it.

## Branch and PR rules

- Use a fresh task-specific branch based on the latest verified `main`.
- Re-check `main`, all open PRs and the workstream board immediately before editing.
- Use a normal merge/fast-forward workflow. Never force-push, reset, rewrite public history or silently merge another contributor's branch.
- Keep one coherent PR per logically complete task; do not create tiny documentation-only PRs for every status update.
- Every PR must state task ID, exact changed paths, excluded paths, tests/commands, results, known limitations, private-data review and handoff.
- If main moves, synchronize without discarding other contributor changes; re-review the changed-file list before continuing.

## Owner-only and model-safety gates

- The owner alone accepts gated dataset terms and supplies any local authentication. Never request, paste, store or commit an HF token.
- Private Rasa/ASSET-007 audio, transcripts, embeddings, generated samples, manifests containing private content, checkpoints and model weights stay outside Git.
- Rasa is a separate baseline speaker, not ASSET-007. Never route it through the ASSET-007 provider.
- Do not start training until the exact dataset revision, licence, integrity, transcript/split checks, rights and environment gates pass.
- Do not claim training, real inference, voice identity, audio quality, offline cold-start or Android support without corresponding real evidence.
- IndicF5 remains retired; do not restore it or silently choose a replacement model.
- MARK 37 JARVIS and MARK 38 VAANI remain separate repositories. No cross-repository edits or integrations are authorized here.

## Where to look

- [Contributor roster](CONTRIBUTOR_ROSTER.md) — verified handles and declared roles.
- [Workstream board](WORKSTREAM_BOARD.md) — current task ownership and reserved paths.
- [Live handoffs and decisions](https://github.com/thevloger2024/CHITRA-TTS-MODEL/issues/92) — use this for all three-way communication.

**If anything is unclear, do not guess an owner or touch the path. Post the conflict in issue #92 and wait for the board to be updated.**
