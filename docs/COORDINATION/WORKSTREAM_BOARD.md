# CHITRA Workstream Board — 3 Contributors

**Coordination issue:** [#92](https://github.com/thevloger2024/CHITRA-TTS-MODEL/issues/92)  
**Last reconciled:** 2026-12-27  
**Current main head inspected:** `be10be07d658ffa6bb6966082330b17817b18d71`  
**Latest main CI at claim time:** [run #194](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52004069841) — success, Python 3.10 and 3.12  
**Purpose:** one owner per task and one active owner per file path.

## 1. Active claims and reservations

| Task | Contributor | Branch / PR | Exact path reservation | State | Next action |
|---|---|---|---|---|---|
| CHI-087 — bound CPU-only VITS smoke sample count | C3 — ChatGPT coordinator | `fix/chi087-bounded-cpu-smoke-sample-main-20261227`, [draft PR #100](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/100) | `prototype/python/chitra_tts/training_compat.py`, `prototype/python/scripts/train_hindi_female_vits.py`, `prototype/python/tests/test_training_compat.py`, `prototype/python/training/README.md`, `README.md`, `docs/PROJECT_STATUS_2026-12-26.md`, `docs/ROADMAP.md`, `docs/MASTER_PLAN.md`, `docs/REQUIREMENTS.md`, `docs/REGISTRIES/DEVELOPMENT_TASK_OWNERSHIP.md`, `docs/COORDINATION/WORKSTREAM_BOARD.md`, `docs/LOGS/CHANGELOG.md`, `docs/LOGS/CHANGE_AUDIT.md`, `docs/LOGS/TESTING_HISTORY.md`, `docs/LOGS/GIT_SYNC_HISTORY.md` | **TESTED / REVIEW PENDING** | PR #100 run #207 passed package installation, compileall and 265/265 dependency-free tests on Python 3.10/3.12. Codex review completed with no major issues or unresolved findings on source commit `39891aa`; owner review remains. PR is ready for review; no merge performed. |
| CHI-088 — strict private dataset manifest numeric validation | C2 — ChatGPT assistant workstream (connected GitHub actor `kgsvideo2025-star`) | `workstream/chi087-strict-private-manifest-validation-20261227`, [open PR #99](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/99) | `prototype/python/chitra_tts/private_dataset.py`, `prototype/python/tests/test_private_dataset.py` | **OPEN / CI #195 SUCCESS** | Separate private-manifest validation task; 264/264 dependency-free tests on Python 3.10 and 3.12 per PR progress report; no overlap with CHI-087. |
| CHI-085 — CPU-only VITS safety guard | C1 — `thevloger2024` | `fix/chi085-cpu-smoke-only-guard-20261227`, [merged PR #91](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/91) | Historical 11 paths in PR #91; reservation released on merge | **MERGED; FOLLOW-UP FOUND** | PR #91 CI passed, but its Codex P2 finding remains valid: one epoch/batch-size-one still processes the full corpus. CHI-087 addresses this gap without editing the merged branch. |
| CHI-086 — three-contributor coordination | C3 — ChatGPT coordinator | `coordination/three-contributor-control-20261227`, [merged PR #96](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/96) | Historical 8 coordination/documentation paths in PR #96; reservation released on merge | **MERGED** | Coordination documents are present on main; this board is now reconciled to merged PR state. |
| OWNER-GATE-001 — gated Rasa access/import and private corpus validation | C1 — repository owner | Owner's private local environment only; no Git path reserved | No public Git path; private data/token remain local | **BLOCKED / OWNER ACTION** | Owner accepts the gated Hugging Face terms in their account and performs the private import/verification. Keep HF_TOKEN and all private data out of chat/Git. |
| C2 registration — confirm contributor identity and plan | C2 — historical login `kgsvideo2025-star` | Not assigned | No paths reserved | **AWAITING SELF-REGISTRATION** | Confirm human/agent/tool identity and current task in issue #92 before claiming paths. |

**Lock rule:** an active PR's changed-file list reserves those paths until the PR is merged/closed or its owner explicitly hands them off. The workstream board plus a START comment in issue #92 is the ownership record. Merged PR claims are historical, not active reservations.

## 2. Verified repo facts used for planning

- Current main head at the clean CHI-087 branch creation: `be10be07d658ffa6bb6966082330b17817b18d71`.
- Latest main workflow run at branch creation: [run #194](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52004069841) — successful on Python 3.10 and 3.12, with 255 dependency-free contract tests per interpreter. This is baseline evidence, not proof of the CHI-087 change.
- PR #91 is merged and its PR CI/main CI succeeded. Its automated review still correctly noted that the accepted CPU mode can train over every item in the full training split; batch size one does not bound the number of optimizer steps.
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
| 1 | Complete CHI-087 bounded CPU smoke correction | Current claim in progress; fixed 8-train / 2-validation sample cap must be tested by Python 3.10/3.12 CI | C3 — current claim |
| 2 | Reassess and implement a genuinely CHITRA-owned Hindi acoustic model and vocoder | Existing CHITRA blueprint marks neural acoustic model/vocoder NOT IMPLEMENTED. Architecture must obey the owner's from-scratch direction and avoid third-party pretrained weights/source implementation; create a separate scoped design/implementation task after CHI-087. | New claim required |
| 3 | Install-test existing pinned Coqui runtime in isolated Python 3.10/3.11 only if still needed for separately approved baseline tooling | Separate disposable environment; matching PyTorch/TorchAudio; do not alter Python 3.12 contract environment | New claim required |
| 4 | Import and validate pinned Rasa baseline subset | Owner accepts gated terms, keeps HF_TOKEN private, imports full pinned data locally and passes all integrity/tokenizer checks | C1 owner executes privately |
| 5 | Train/evaluate separate Rasa baseline only if owner authorizes this baseline experiment | Accepted dataset, reviewed split, compatible runtime and suitable compute; Rasa speaker must remain distinct from ASSET-007 | New authorization/task required |
| 6 | Remediate ASSET-007 inventory, transcripts, word alignment, rights and multi-session data | Owner-controlled private source material, verified labels, sufficient sessions and purpose-specific rights | C1 owner/data gate |
| 7 | Train/adapt and validate ASSET-007 offline inference | All separate voice/data/model rights, local pack, compatible backend and real audio acceptance | New task claim required |
| 8 | Native Kotlin + Jetpack Compose Android tester and physical-device offline test | Approved trained model and real desktop inference first; no fake audio or system-TTS fallback | New task claim required |

## 4. Path ownership rules for all contributors

- C3 owns the exact CHI-087 path list above until the task's PR is merged/closed or explicitly released; this includes `docs/MASTER_PLAN.md` as added in the issue #92 scope update.
- C2's CHI-088 PR #99 is limited to `private_dataset.py` and `test_private_dataset.py`; neither of those paths is part of CHI-087.
- C3 maintains `docs/COORDINATION/**` and this board. Other contributors submit updates in issue #92; C3 reconciles the board.
- C1's merged CHI-085 files are no longer reserved, but do not edit the historical branch or rewrite its commits.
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
