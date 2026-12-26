# CHITRA Provenance

## Initial baseline provenance (2026-12-26)
CHITRA's first research and implementation foundation was carried forward from the owner-controlled MARK 37 JARVIS repository.

- Research pack: JARVIS docs/TTS_RESEARCH_2026/ (eight files).
- Python prototype: JARVIS voice-kit/python/ (IndicF5 adapter, provider contracts, fail-closed facade, demo helpers, local scripts and tests).
- Implementation merge reference: JARVIS PR #32.
- CHITRA adaptation: namespace changed from jarvis_voice to chitra_tts; JARVIS-specific demo/output labels changed to CHITRA; generic Piper adapter and unrelated application layers were excluded.

The current IndicF5 candidate model is an upstream third-party artifact. No model weights are committed. A provenance entry does not itself approve its use, model code, licence, training data or speaker-likeness distribution.
