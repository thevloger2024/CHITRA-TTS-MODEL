# Change Audit

## 2026-12-26 — Initial repository bootstrap

### Before
- CHITRA-TTS-MODEL existed as an empty public GitHub repository.
- No default-branch files or commits were present before the README bootstrap commit.

### Added
- MARK38 project governance, source provenance, plan, architecture, requirements, roadmap and decision records.
- Original eight-file JARVIS TTS research snapshot.
- Model, asset, dependency registries and project tree.
- ASSET-007 source-status reconciliation note.
- CHITRA-namespaced Python provider contracts, IndicF5 adapter prototype, local-only demo helper, scripts and unit tests.
- Privacy-oriented ignore rules and Python CI workflow.

### Preserved
- Existing JARVIS repository contents and history were not modified.
- Imported research documents remain traceable to MARK37 JARVIS.
- Imported implementation is identified as prototype code, not a CHITRA-trained model.

### Explicitly not added
- Private ASSET-007 media or exact reference transcript.
- Encryption keys, credential files or encrypted private voice payloads.
- Model weights, downloaded runtime binaries or generated voice samples.
- Android app integration, APK, fine-tuning or trained checkpoint.
- Hosted TTS/API integration.

### Isolation
Only CHITRA-TTS-MODEL is the target of this change. No other MARK repository was modified.


## Follow-up evidence and source capture
- Added the original TTS provider contract specification as a source snapshot.
- Verified GitHub Actions run #2: compile and 24 unit tests pass on Python 3.10 and 3.12.
- Recorded the first-run workflow matrix error and its correction; the initial failure is not hidden.
