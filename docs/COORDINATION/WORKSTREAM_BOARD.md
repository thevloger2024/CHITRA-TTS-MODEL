# CHITRA Workstream Board — 3 Contributors

**Coordination issue:** [#92](https://github.com/thevloger2024/CHITRA-TTS-MODEL/issues/92)  
**Last reconciled:** 2026-12-27  
**Initial main head inspected:** `68bdb1ebc2dd34b3a1ee25f4e2f26f96424e4e30`  
**Latest PR base observed:** `6e4501d1ff8297e118eef31769a649f491de2515`  
**Purpose:** one owner per task and one active owner per file path.

## 1. Active claims and reservations

| Task | Contributor | Branch / PR | Exact path reservation | State | Next action |
|---|---|---|---|---|---|
| CHI-085 — CPU-only VITS safety | C1 — `thevloger2024` | `fix/chi085-cpu-smoke-only-guard-20261227`, [draft PR #91](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/91) | `prototype/python/chitra_tts/training_compat.py`, `prototype/python/scripts/train_hindi_female_vits.py`, `prototype/python/tests/test_training_compat.py`, `prototype/python/training/README.md`, `README.md`, `docs/PROJECT_STATUS_2026-12-26.md`, `docs/ROADMAP.md`, `docs/REQUIREMENTS.md`, `docs/LOGS/CHANGELOG.md`, `docs/LOGS/CHANGE_AUDIT.md`, `docs/LOGS/TESTING_HISTORY.md` | **IN PROGRESS / DRAFT REVIEW** | C1 to address Codex review finding: one epoch over the entire training set may still mean thousands of CPU steps; cap the sample subset or training steps. Wait for PR checks/review before merge. |
| CHI-086 — three-contributor coordination | C3 — ChatGPT coordinator | `coordination/three-contributor-control-20261227`, [open PR #96](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/96) | `docs/COORDINATION/README.md`, `docs/COORDINATION/CONTRIBUTOR_ROSTER.md`, `docs/COORDINATION/WORKSTREAM_BOARD.md`, `docs/INDEX.md`, `docs/MASTER_PLAN.md`, `docs/REGISTRIES/DEVELOPMENT_TASK_OWNERSHIP.md`, `docs/TREES/PROJECT_TREE.md`, `docs/LOGS/GIT_SYNC_HISTORY.md` | **OPEN / REVIEWABLE** | PR #96 is open and mergeable; no CI status is reported for docs-only changes. Keep all CHI-085 paths excluded. |
| OWNER-GATE-001 — gated Rasa access/import and private corpus validation | C1 — repository owner | Owner's private local environment only; no Git path reserved | No Git path reserved. Private data and token must remain local. | **BLOCKED / OWNER ACTION** | Owner reviews/accepts Hugging Face terms, keeps HF_TOKEN local and performs complete pinned import privately. Report only sanitized aggregate validator output. |
| C2 registration — confirm contributor identity and plan | C2 — historical login `kgsvideo2025-star` | Not assigned | No paths reserved | **AWAITING SELF-REGISTRATION** | Confirm identity/tool and current work in issue #92; claim only paths not owned by PR #91 or CHI-086. |

**Lock rule:** an active PR's changed-file list reserves those paths until the PR is merged/closed or its owner explicitly hands them off. The workstream board plus a START comment in issue #92 is the ownership record. Claims are released only after a reviewed merge or explicit release.

## 2. Verified repo facts used for planning

- Latest recorded baseline main CI run #181: editable package install and compile passed; 255/255 dependency-free tests passed on Python 3.10 and 3.12. This is historical evidence; it does not test PR #91 or this CHI-086 branch.
- Main contains Hindi-only frontend and normalization, diagnostic G2P, training/data validation tools, a VITS-from-random-initialization recipe, resumable-training guards, a separate Rasa baseline evaluator and a local ASSET-007 Coqui adapter.
- There is no trained acoustic model, real checkpoint, loaded synthesis runtime or verified genuine CHITRA WAV in the public repository.
- Rasa data has not been imported. Its Hugging Face access terms must be accepted by the owner; the local import/token must stay private.
- Real Coqui installation, training, checkpoint restore and baseline listening have not been verified. The last owner-PC preflight lacks NVIDIA/CUDA and PyTorch in the contract environment; Python 3.10/3.11 Coqui testing needs an isolated environment.
- ASSET-007 R5 remains blocked by the declared-file inventory mismatch, unverified transcript/word boundaries, one short source session, absent session-disjoint split and user-attested-only rights evidence.
- Rasa baseline speaker is not ASSET-007. A Rasa baseline must never be routed through the ASSET-007 production adapter.

## 3. Ordered work ahead (not yet claimed)

These are gated milestones, not permission for a contributor to edit the paths now. Each item must be claimed separately after its prerequisite and path list are checked.

| Order | Candidate workstream | Current gate | Candidate owner |
|---|---|---|---|
| 1 | Finish CHI-085 CPU safety | C1 resolves the bounded-sample/step Codex finding in PR #91; PR checks and review pass | C1 — existing PR only |
| 2 | Install-test pinned Coqui TTS 0.22.0 in isolated Python 3.10/3.11; record platform compatibility | Separate disposable environment; matching PyTorch/TorchAudio; do not alter Python 3.12 contract environment | C2 may claim after registration |
| 3 | Import and validate the pinned Rasa Hindi female-neutral subset | Owner accepts gated terms and supplies a local HF_TOKEN; complete data integrity/tokenizer checks | C1 owner executes privately; C2 may review generic output/tooling only after claiming paths |
| 4 | Run short real Coqui stop/resume smoke and verify checkpoint/optimizer restore | Step 2 succeeds; complete Rasa import and experiment approval; suitable compute; bounded smoke run | C2 may claim after gates |
| 5 | Train/evaluate separate Rasa baseline, held-out listening | Full import, dataset review, approved local environment and compute | C1 owner-authorized execution; technical review separately claimed |
| 6 | Remediate ASSET-007 R5 inventory, transcripts, word alignment, rights and multi-session data | Owner-controlled private source material, verified labels, sufficient sessions and purpose-specific rights | C1 owner/data gate; no private data in Git |
| 7 | Train/adapt and validate ASSET-007 offline inference | All separate voice/data/model rights, local pack, compatible backend and real audio acceptance | New task claim required; no automatic start |
| 8 | Native Kotlin + Jetpack Compose Android tester, then physical-device offline test | Real desktop inference and accepted model pack first; no fake audio or system-TTS fallback | New task claim required |

## 4. Path ownership rules for all contributors

- C3 alone edits `docs/COORDINATION/**` and this board while CHI-086 is active.
- C1 alone owns the paths listed for PR #91. C2/C3 must not edit them while that PR is active.
- Each new implementation task must reserve code, tests and task-specific docs as one non-overlapping path set before work starts.
- Shared files such as `README.md`, `docs/INDEX.md`, `docs/ROADMAP.md`, registries and append-only logs must not be edited by multiple contributors at the same time. The designated integrator updates canonical logs only after checking every active PR.
- No direct work on `main`; use a dedicated branch and PR.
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
