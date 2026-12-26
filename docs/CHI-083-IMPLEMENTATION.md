# CHI-083 — Training recovery, Hindi frontend review and Rasa baseline evaluation

**Project:** MARK 39 — CHITRA TTS MODEL  
**Date:** 2026-12-26  
**Implementation PR:** #83  
**Branch:** \`feat/chi083-resume-hindi-review-and-rasa-baseline-cli-20261226\`

## What changed

### Resumable VITS training

The Hindi-female VITS trainer accepts \`--continue-path\` (alias \`--resume-from\`) and uses Coqui Trainer's \`TrainerArgs.continue_path\`. A new run stores a private \`chitra_training_state.json\` beside the Coqui config/checkpoints. It records the pinned Rasa dataset revision/licence, SHA-256 fingerprint over the import summary, manifest and train/validation/test metadata, training settings, seed and explicit voice identity: "Rasa baseline; not ASSET-007".

Resume is fail-closed. It requires the exact run directory, config, CHITRA state manifest and a saved checkpoint. The dataset fingerprint, epochs, batch size and training seed must match. A finalized run containing \`training_result.json\` cannot be resumed in place. The owner should preserve the imported dataset unchanged; changing metadata or re-importing a different revision means starting a new run.

The code uses the documented Coqui Trainer API and its own configuration checks. **The real Coqui resume/optimizer restore has not been run on the owner's machine**; CI validates the pure-Python fingerprint and guard functions with temporary test fixtures.

### Hindi text-normalization regressions

The frontend now handles the review examples:

| Input | Expected spoken form |
|---|---|
| \`₹1.5 लाख\` | डेढ़ लाख रुपये |
| \`10:00 बजे\` | दस बजे |
| \`25/12/2026\` | पच्चीस दिसंबर दो हज़ार छब्बीस |
| \`5वीं\` | पाँचवीं |
| \`100ग्रा\` | एक सौ ग्राम |
| \`हाँ\` in a training transcript | remains valid Hindi text |

The currency parser consumes an optional written "रुपये" suffix so it does not duplicate the unit. The numeric-time parser consumes an optional trailing "बजे" and omits a zero-minute phrase. Slash dates are interpreted as valid day/month/year dates; invalid dates remain explicit numeric speech with a warning. Hindi ordinals and attached measurement units are expanded before the generic number parser.

The "हाँ" test confirms that a one-word Devanagari answer is accepted by the training text normalizer; it does not weaken the strict Hindi-only or tokenizer vocabulary gates.

### Separate Rasa baseline WAV evaluator

\`scripts/synthesize_rasa_baseline.py\` is an offline listening utility for a completed local Rasa VITS run. It checks the dataset ID, pinned revision/licence, run manifest, identity label, config and local checkpoint. It creates a new mono PCM-16 WAV and will not overwrite an existing file. It rejects unsafe checkpoint paths, unsupported text, sample-rate mismatch and unavailable requested CUDA.

Its output is explicitly labelled **Rasa baseline (not ASSET-007)**. It is not registered as a production voice provider, is not connected to VoiceKit/JARVIS and does not relax the ASSET-007-only inference adapter.

## CI evidence

GitHub Actions run #171: editable package metadata installation and source compilation passed; the dependency-free suite passed:

- Python 3.10: **241/241 tests**
- Python 3.12: **241/241 tests**

The added baseline tests use temporary run folders, synthetic checkpoint bytes and an injected fake Synthesizer. These tests verify metadata gates, path safety, WAV container format and no-overwrite behavior. They are not evidence of a real acoustic model load or audible speech quality.

## Dependency decision: do not swap Coqui packages blindly

CHITRA retains its pinned legacy \`TTS==0.22.0\` training profile for now. The original package and the \`coqui-tts\` fork are distinct distributions; changing the package name alone does not prove API, model/config or checkpoint compatibility. Evaluate the fork in a separate environment and explicitly test the tokenizer, VITS model, Trainer resume and Synthesizer APIs before changing the pin.

References:
- [Original TTS 0.22.0 on PyPI](https://pypi.org/project/TTS/0.22.0/)
- [coqui-tts on PyPI](https://pypi.org/project/coqui-tts/)
- [coqui-tts FAQ](https://coqui-tts.readthedocs.io/en/latest/faq.html)
- [Coqui Trainer resume API](https://github.com/coqui-ai/Trainer/blob/main/trainer/trainer.py)

## Still blocked — no model was trained

This implementation does **not** import the gated Rasa corpus, start training, create a checkpoint or generate a real WAV. The Rasa corpus still requires the owner to accept the Hugging Face access conditions and run the local import with a private token. Training still requires a compatible isolated Coqui/PyTorch environment and a suitable GPU/cloud session or a measured CPU smoke run. The ASSET-007 path has separate, stronger prerequisites: a corrected private archive, exact human-verified word alignment, sufficient clean multi-session audio, and independently reviewed training/inference permission.

No private recording, transcript, access token, checkpoint, model weight or generated audio was committed.

### Private-text output handling

The baseline evaluator redirects the pinned Coqui Synthesizer's stdout/stderr during the synthesis call. Coqui TTS 0.22.0 prints its sentence list from `Synthesizer.tts()`; this guard prevents private evaluation text and third-party diagnostics from entering terminal/CI logs. A regression test injects a deliberately noisy fake synthesizer and asserts that the sentence and diagnostic are not emitted.
