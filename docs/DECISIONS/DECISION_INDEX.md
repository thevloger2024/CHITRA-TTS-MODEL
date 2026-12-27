# CHITRA Decision Index

**Project:** MARK 39 — CHITRA TTS MODEL

## Current decisions

| Title | Current interpretation |
|---|---|
| Correct canonical project number to MARK 39 | CHITRA is MARK 39; MARK 38 is the separate VAANI S2S repository. |
| Local/offline inference only | No hosted TTS, cloud fallback or online runtime inference. |
| No automatic replacement model | IndicF5 remains retired; no substitute model/provider is silently selected. |
| Strict Hindi-only product scope | Active input is hi-IN Devanagari; English, Hinglish, Romanized Hindi and other languages are deferred. |
| CHITRA-owned Hindi-only model direction | In-house Hindi model is the product goal; no third-party checkpoint import. |
| First Hindi-female-neutral VITS training recipe | DEC-019 selects VITS from random initialization using gated Rasa data; no checkpoint exists. |
| Model-neutral inference orchestration | Interface/contract only; no active provider. |
| Maya 2 Native research-only evaluation | Documentation screen only; no download, integration or fallback. |
| Local-only private voice dataset intake | Private prep only; word-level QA, multi-session data and purpose-specific rights remain gates. |
| EthioDeploy status-only control surface | DEC-021 permits health/status hosting only; no speech input, uploads, hosted synthesis or inference. |
| Hindi for direct conversation only | DEC-023 (clarified by CHI-117): direct conversation/chat with the owner is always in Hindi (Devanagari); all repository docs, instructions, rules, logs, code, commits, PRs, and technical updates stay in English. |
| Mandatory execution logging & handoff | DEC-024 (CHI-125): every contributor/agent must log sanitized commands, outputs, checkpoints, and next actions in `docs/LOGS/HANDOFF_LEDGER.md` and push to Git; cross-account GPU training resumes via Shared Drive or Private Kaggle Dataset. |

## Historical ID collision

The append-only DECISION_LOG.md reuses numeric headers DEC-014 and DEC-015 for different same-day decision titles. Historical text is retained unchanged. Use full decision titles and scope rather than a bare numeric ID. Do not reuse a legacy number for a new decision; allocate the next unused unique ID and add it to this index.

## Conversation traceability
- `../CHAT_HISTORY/INDEX.md` indexes the dated CHITRA conversation/evidence archive. This is an archival documentation pointer, not a new technical decision and does not supersede the decision log.
