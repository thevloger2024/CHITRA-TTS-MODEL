# CHI-111 — Integrated log-mel acoustic pipeline implementation log

Date: 2026-12-27  
Contributor: C3 — CHITRA repository coordinator

## Base refresh

- Original stacked branch `feat/chi111-logmel-acoustic-pipeline-20261227` remains unchanged at parent commit `5bff53486a4b9077d2e1a66c09f2db42215d7e81`; it contains no CHI-111 implementation commit and is 7 commits behind the then-current main.
- CHI-109 / PR #124 and CHI-110 / PR #125 are now merged. A fresh branch was created from main `aa6e84ad742342347860e69297ccb18961680106`: `feat/chi111-logmel-acoustic-pipeline-main-20261227`.
- Exact five-path CHI-111 allowlist was retained. All five paths were absent on the refreshed base.

## Implementation

- Compose `ConfigurableLogMelFrontend` with optional `AcousticFeatureNormalizer`.
- Preserve frontend frame lengths and valid-frame masks.
- Without caller-supplied stats, expose the raw log-mel values unchanged.
- With caller-supplied `AcousticFeatureStats`, normalize valid frames and retain exact zero padding.
- Validate statistics type and mel-channel compatibility.
- Do not fit or update statistics from any data; the caller must use training-split-only statistics.

## Validation boundary

- Synthetic tests and dedicated optional CPU PyTorch CI are defined for Python 3.11/3.12.
- The initial dedicated run #1 / 52065432821 stopped at setup-python on both interpreters because the workflow matrix value included a literal backslash; no tests ran in that attempt.
- Corrected dedicated run #2 / 52065572826 passed 11/11 tests on Python 3.11 and 3.12.
- Parent neural run #23 / 52065572786 passed 19/19 on Python 3.11 and 3.12.
- The current main full-suite workflow is separately affected by the previously documented CHI-105 Kaggle preflight syntax error in `test_kaggle_synthetic_cuda_preflight.py`; CHI-111 does not change or claim to repair that owner-owned path.
- No dataset, private transcript/audio, checkpoint, weights, training, GPU/cloud run, WAV generation or inference was used.


## Merge and post-merge verification

- PR #126 merged into main at 2026-12-27T05:56:25Z as bab565aaa4da9bae667166eb33f0fc021fa41f19.
- Main acoustic pipeline run #3 / 52065660152 passed 11/11 on Python 3.11 and 3.12; main neural run #24 / 52065660127 passed 19/19 on both.
- Main Python base run #286 / 52065660131 failed both Python 3.10 and 3.12 before unit tests at compileall because the separate CHI-105 Kaggle preflight test has an unclosed NOTEBOOK assignment. This does not invalidate the focused CHI-111 results, but full-suite CI is not green.
- No real audio, private dataset, statistics fitting from data, checkpoint, training or GPU/cloud session was used.