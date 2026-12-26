# CHITRA Provenance

## Initial baseline provenance (2026-12-26)
CHITRA's first research and implementation foundation was carried forward from the owner-controlled MARK 37 JARVIS repository.

- Research pack: JARVIS docs/TTS_RESEARCH_2026/ (eight files).
- Initial Python prototype source: JARVIS voice-kit/python/ (provider contracts, fail-closed facade, IndicF5 adapter, demo helpers, local scripts and tests).
- Initial implementation merge reference: JARVIS PR #32.
- CHITRA adaptation: namespace changed from jarvis_voice to chitra_tts; JARVIS-specific demo/output labels changed to CHITRA; unrelated application layers and generic Piper adapter were excluded.

## Active-source status (2026-12-26)
The model-specific IndicF5 adapter, pinned model-integrity module, model setup/download scripts, synthesis example, candidate-bound Windows GUI and related tests were subsequently removed from active CHITRA source by owner instruction. Generic contracts, VoiceKit, local reference-audio handling, WAV diagnostics, Hindi evaluation inputs and fake-backend tests remain.

The original research and historical reassessment are retained as provenance only. They do not approve a current model. No replacement model is selected, and no model weights are committed. A provenance entry does not itself approve third-party code, model use, licences, training data or speaker-likeness distribution.
