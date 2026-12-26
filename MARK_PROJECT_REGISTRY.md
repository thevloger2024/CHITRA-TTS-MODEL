# MARK Project Registry

## MARK 38 — CHITRA TTS MODEL
- Name: CHITRA TTS MODEL
- Repository: https://github.com/thevloger2024/CHITRA-TTS-MODEL
- Default branch: main
- Created: 2026-12-26
- Visibility: public
- Project type: independent TTS research, prototype and model-engineering repository
- Primary scope: Hindi-first local/offline TTS; later measured multilingual and Android feasibility
- Upstream research source: MARK 37 — JARVIS, thevloger2024/JARVIS, docs/TTS_RESEARCH_2026
- Imported prototype source: JARVIS Voice Kit IndicF5 local desktop path, merged in JARVIS PR #32
- Current state: research captured; Python contract/IndicF5 adapter and minimal Windows ASSET-007 tester UI implemented; 30 automated tests pass on Python 3.10/3.12 CI, including six new reference-helper tests; no CHITRA-trained model, actual IndicF5 inference, verified ASSET-007 output or Android runtime is claimed
- Isolation: only TTS-specific research, contracts and prototype code are carried over; no unrelated JARVIS application, Android, memory, agent or workflow code is included
- Deployment: no application deployment target; Hugging Face publication is gated on tests and owner approval

This entry creates an independent project. It does not modify the MARK 37 JARVIS registry or any other MARK project.
