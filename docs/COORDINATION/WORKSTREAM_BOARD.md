# CHITRA Workstream Board — 3 Contributors

**Coordination issue:** [#92](https://github.com/thevloger2024/CHITRA-TTS-MODEL/issues/92)  
**Last reconciled:** 2026-12-27  
**main baseline reviewed:** `68bdb1ebc2dd34b3a1ee25f4e2f26f96424e4e30`  
**PR state at review:** no open PRs  
**Purpose:** one owner per task and one active owner per file path.

## 1. Active claims and reservations

| Task | Contributor | Branch | Exact path reservation | State | Next action |
|---|---|---|---|---|---|
| CHI-085 — CPU smoke-only guard (branch name only; exact scope not verified) | Unknown — do not infer from branch name | `fix/chi085-cpu-smoke-only-guard-20261227` | No path ownership confirmed. Branch currently points to the inspected `main` SHA (no branch-only commit/diff at review). | **RESERVED / CREATOR UNCONFIRMED** | Creator must register in issue #92 with intended paths and scope. No other contributor duplicates or edits this branch. |
| CHI-086 — three-contributor coordination and no-overlap control | C3 — ChatGPT coordinator | `coordination/three-contributor-control-20261227` | `docs/COORDINATION/README.md`, `docs/COORDINATION/CONTRIBUTOR_ROSTER.md`, `docs/COORDINATION/WORKSTREAM_BOARD.md`; plus the single documentation-integration paths listed in the CHI-086 PR | **IN PROGRESS** | Complete the coordination-only PR, validate links/path inventory, then keep the board as the single task-claim record. |
| OWNER-GATE-001 — gated Rasa access/import and private corpus validation | C1 — repository owner | Owner's private local environment only; no Git path reserved | **BLOCKED / OWNER ACTION** | Owner reviews/accepts Hugging Face terms, keeps HF_TOKEN local and performs a complete pinned import privately. Report only sanitized aggregate validator output. |
| C2 registration — confirm contributor identity and plan | C2 — historical login `kgsvideo2025-star` | Not assigned | No paths reserved | **AWAITING SELF-REGISTRATION** | Confirm person/agent/tool identity and whether this is an active third-party contributor; then claim one new task/path set in issue #92. |

**Lock rule:** a branch name does not grant file ownership. The board path list plus a START comment in issue #92 is the ownership record. Claims are released only after a reviewed merge or explicit release.

## 2. Verified repo facts used for planning

- The last recorded main CI is run #181: editable package install and compile passed; 255/255 dependency-free tests passed on Python 3.10 and 3.12.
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
| 1 | Identify CHI-085 branch creator and close the ownership gap | Creator must self-register; no branch-only diff at review | Existing branch creator |
| 2 | Install-test pinned Coqui TTS 0.22.0 in isolated Python 3.10/3.11; record platform compatibility | Separate disposable environment; matching PyTorch/TorchAudio; do not alter Python 3.12 contract environment | C2 may claim after registration |
| 3 | Import and validate the pinned Rasa Hindi female-neutral subset | Owner accepts gated terms and supplies a local HF_TOKEN; complete data integrity/tokenizer checks | C1 owner executes privately; C2 may review generic output/tooling only after claiming paths |
| 4 | Run short real Coqui stop/resume smoke and verify checkpoint/optimizer restore | Step 2 succeeds; complete Rasa import and experiment approval; suitable compute | C2 may claim after gates |
| 5 | Train/evaluate separate Rasa baseline, held-out listening | Full import, dataset review, approved local environment and compute | C1 owner-authorized execution; technical review separately claimed |
| 6 | Remediate ASSET-007 R5 inventory, transcripts, word alignment, rights and multi-session data | Owner-controlled private source material, verified labels, sufficient sessions and purpose-specific rights | C1 owner/data gate; no private data in Git |
| 7 | Train/adapt and validate ASSET-007 offline inference | All separate voice/data/model rights, local pack, compatible backend and real audio acceptance | New task claim required; no automatic start |
| 8 | Native Kotlin + Jetpack Compose Android tester, then physical-device offline test | Real desktop inference and accepted model pack first; no fake audio or system-TTS fallback | New task claim required |

## 4. Path ownership rules for all contributors

- C3 alone edits `docs/COORDINATION/**` and this board while CHI-086 is active.
- Each implementation task must reserve code, tests and task-specific docs as one non-overlapping path set before work starts.
- Shared files such as `README.md`, `docs/INDEX.md`, `docs/ROADMAP.md`, registries and append-only logs must not be edited by multiple contributors at the same time. The designated integrator updates canonical logs after review/merge.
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
