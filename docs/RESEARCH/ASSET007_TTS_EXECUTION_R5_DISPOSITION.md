# ASSET-007 TTS Execution Pack R5 — Archive Disposition

**Project:** MARK 39 — CHITRA TTS MODEL  
**Reviewed:** 2026-12-26  
**Source:** Owner's private Library archive; it remains outside the public repository.

## Archive integrity

- ZIP integrity test: PASS.
- The separate archive contains an R5 execution plan, README, WAV validation/check scripts, environment preflights, transcript scoring, Maya/Mithi smoke-test scripts, tests, templates and a 55-case Hindi text golden suite.
- No archive code, voice recording or transcript was copied into active CHITRA source by this review.

## Current disposition

This R5 pack is historical execution material, not the selected current training/runtime stack. DEC-019 selects VITS from random initialization for a Hindi-female-neutral baseline using gated Rasa Hindi female-neutral data after owner access acceptance. No outside checkpoint or hosted voice is silently substituted.

- Mithi was a diagnostic/system voice path, not ASSET-007.
- The old Maya smoke script is not an approved CHITRA backend and was not run in this audit.
- The 55 text cases are input tests, not generated speech or pronunciation acceptance results.

Keep this archive private and preserve its provenance. Do not move its scripts into VAANI (MARK 38), and do not treat this old R5 route as overriding DEC-019 or the Hindi-only product contract.

## Verification boundary

Only ZIP integrity and archive contents were checked. No archived smoke script, model download, real inference, ASSET-007 conditioning, training job or voice-listening review was run.
