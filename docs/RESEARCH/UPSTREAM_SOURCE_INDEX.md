# Upstream Research and Code Source Index

## Primary research source
- Repository: https://github.com/thevloger2024/JARVIS
- Branch reviewed: main
- Research directory: docs/TTS_RESEARCH_2026/
- Imported files: README.md and 01–07 research documents.
- Upstream snapshot date: 2026-12-26.
- CHITRA copy path: docs/RESEARCH/JARVIS_TTS_RESEARCH_2026/

The eight files are copied without technical-content edits to preserve the research snapshot and its internal relative links. CHITRA-specific decisions and changes live in new project documents, not by silently rewriting the source pack.

## Prototype source
- Repository: https://github.com/thevloger2024/JARVIS
- Source path: voice-kit/python/
- Relevant work: local IndicF5 reference-audio adapter, provider contracts, fail-closed facade, local demo helpers, Windows setup/download/prepare/run scripts and three contract/backend test files.
- JARVIS PR: #32 — feat(voice): add first local ASSET-007 IndicF5 desktop TTS prototype (merged).
- CHITRA destination: prototype/python/chitra_tts/, examples/, scripts/ and tests/.
- Adaptation: Python namespace and project-facing demo/output labels changed to CHITRA. Core behavior and fail-closed design retained.

## Important boundaries
- No unrelated JARVIS Android, agent, memory, UI, database or workflow implementation was copied.
- No private audio, transcript, embedding, encrypted voice file, unlock key, model weights or generated samples were copied.
- JARVIS remains the upstream research/original integration project. This source index is not permission to modify it.


## Additional provider specification
- Source: voice-kit/PROVIDER_CONTRACT.md in MARK 37 JARVIS main.
- Destination: docs/RESEARCH/JARVIS_SUPPORTING_SOURCE/PROVIDER_CONTRACT.md.
- Copied as a source snapshot to preserve mandatory provider status, identity, offline-only and rights gates. CHITRA's active implementation namespace and files remain under prototype/python/chitra_tts/.
