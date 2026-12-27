# CHI-120 — Rasa Hindi female neutral-style filter fix

Date: 2026-12-27  
Base: `origin/main` at `f92e63d0bc97d8a7c7594495cba037e246ff6358`  
Branch: `fix/chi120-rasa-style-filter-20261227`

## Root cause

Live inspection of `ai4bharat/Rasa` (`Hindi`, revision `632f55c7ac590219d41cd7adffce5b440e4604f5`) showed that:
- `style` uses domain labels (`CONV`, `WIKI`, `PROPER NOUN`, `BOOK`, `NEWS`, `INDIC`, `ALEXA`, `BB`, `DIGI`, etc.) and emotional labels (`HAPPY`, `ANGER`, `SURPRISE`, `FEAR`, `SAD`, `DISGUST`), never the literal string `"neutral"`.
- `filtered()` previously checked `style in {"neutral", "normal", "plain"}`, rejecting all 28,571 rows.
- `Audio(sampling_rate=SAMPLE_RATE)` previously decoded audio for every skipped Male/emotional row before filtering.

## Fix

- Updated `filtered()` in `prototype/python/scripts/import_rasa_hindi_female.py` to accept non-empty styles outside `_EMOTIONAL_STYLES` (`happy`, `anger`, `angry`, `surprise`, `fear`, `sad`, `disgust`) for Female Hindi rows.
- Switched streaming `cast_column` to `Audio(decode=False)` and decoded audio bytes via `soundfile` only after `filtered(row)` passes.
- Kept `manifest.jsonl` (`"style": "neutral"`) and `import_summary.json` (`"style_filter": "neutral"`) compatible with `chitra_tts/rasa_dataset.py`.
