# DEC-023 — Hindi for Direct Conversation Only; English for Repository Artifacts (2026-12-27)

**Owner approval and clarification:** Directed and clarified by the repository owner (`thevloger2024`) on 2026-12-27.

## Decision

- **Direct conversation/chat language:** All direct conversations and chat replies with the repository owner (and human-facing interactive dialogue) must **always be in Hindi (Devanagari)**.
- **Repository documentation and technical artifact language:** All repository files — including instructions (`AGENTS.md`), rulebooks (`PROJECT_RULES.md`), plans, architecture docs, decisions, registries, README, logs, source code, comments, commit messages, PR descriptions, review notes, and coordination updates in issue #92 — must be written in **English**.

## Scope clarification (CHI-117)

The initial `CHI-114` / PR #129 draft mistakenly applied Hindi to repository rules, docs, PRs, and logs. The owner clarified on 2026-12-27 that **everything written in the repository stays in English; only direct conversation is in Hindi**.

## Non-change confirmation

- This is a communication-language governance rule only.
- It does not modify any model architecture, training status, dataset gate, privacy rule, offline boundary, or `no git pull` / `no force-push` workflow rule.
- It does not modify the Hindi-only product contract (`hi-IN` Devanagari input for the TTS model itself).
- No private audio, transcript, credential, model weight, checkpoint, or source code is changed by this decision.

**Status:** APPROVED AND EFFECTIVE (clarified 2026-12-27).
