# Upstream Research and Code Source Index

## Primary research source
- Repository: https://github.com/thevloger2024/JARVIS
- Branch reviewed: main
- Research directory: docs/TTS_RESEARCH_2026/
- Imported files: README.md and 01–07 research documents.
- Upstream snapshot date: 2026-12-26.
- CHITRA copy path: docs/RESEARCH/JARVIS_TTS_RESEARCH_2026/

The eight files are copied as a historical source snapshot to preserve research provenance and original relative links. They are not automatically current architecture or model-selection decisions. Current CHITRA decisions live in DECISIONS/DECISION_LOG.md.

## Historical prototype source
- Repository: https://github.com/thevloger2024/JARVIS
- Source path: voice-kit/python/
- Initial imported work included local IndicF5 reference-audio adapter, provider contracts, fail-closed facade, local I/O helpers, setup/download/prepare/run scripts and backend tests.
- JARVIS PR: #32 — feat(voice): add first local ASSET-007 IndicF5 desktop TTS prototype (merged).
- Initial CHITRA destination: prototype/python/chitra_tts/, examples/, scripts/ and tests/.
- CHITRA adapted the namespace and project-facing labels. The model-specific adapter, model integrity helper, download/install flow, synthesis example and candidate-bound Windows GUI were later removed from active CHITRA source by DEC-011.
- Retained active foundations: provider contracts, fail-closed VoiceKit, generic local I/O, reference-audio preparation/fingerprinting, WAV diagnostics, Hindi text corpus and fake-backend evaluation tests.

## Additional provider specification
- Source: voice-kit/PROVIDER_CONTRACT.md in MARK 37 JARVIS main.
- Destination: docs/RESEARCH/JARVIS_SUPPORTING_SOURCE/PROVIDER_CONTRACT.md.
- Copied as a historical source snapshot to preserve provider status, identity, offline-only and rights gates. CHITRA's active implementation namespace remains under prototype/python/chitra_tts/.

## Boundaries
- No unrelated JARVIS Android, agent, memory, UI, database or workflow implementation was copied.
- No private audio, transcript, embedding, encrypted voice file, unlock key, model weights or generated samples were copied.
- JARVIS remains the upstream research/original integration project. This source index is not permission to modify it.
