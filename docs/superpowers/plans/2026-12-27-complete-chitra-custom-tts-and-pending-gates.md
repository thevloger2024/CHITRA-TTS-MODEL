# CHITRA Custom TTS Completion & Pending Owner Gates Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Repair the failing `main` CI full-model test suite (`CHI-126`), add end-to-end offline synthesis CLI test coverage, execute and verify the entire Python + CPU PyTorch test & synthetic training/synthesis pipeline locally, and publish an explicit Pending Gates list for hardware/data/rights-blocked items.

**Architecture:** The CHITRA custom VITS-inspired neural model (`DEC-022`: `TextEncoder`, `AudioPosteriorEncoder`, `LatentNormalizingFlow`, `DurationPredictor`, `StochasticDurationModel`, `ChitraWaveformGenerator`, `MultiScaleWaveformDiscriminator`, `ChitraTrainer`, `train_chitra_custom.py`, `synthesize_chitra_custom.py`) is already implemented on `main`. This plan repairs the missing test helpers in `test_chitra_full_model_and_trainer.py` introduced in PR #139 (`CHI-124`), adds subprocess end-to-end synthesis verification, runs the full test suite with CPU PyTorch, and documents all remaining owner-gated work (`docs/PENDING_GATES.md`).

**Tech Stack:** Python 3.12, PyTorch (CPU test profile `requirements-neural-tests.txt`), `unittest`, `gh` CLI.

**Spec:** `docs/MASTER_PLAN.md`, `docs/ROADMAP.md`, `docs/LOGS/CHI-123-REAL-DATA-TRAINING-AUDIT.md`, `PROJECT_RULES.md`.

## Global Constraints

- Hindi Devanagari (`hi-IN`) only; no English/Hinglish/Romanized Hindi in product scope.
- Local/offline inference only; no hosted TTS API, cloud fallback, or silent alternate-speaker substitution.
- Never commit private audio, exact transcripts, `HF_TOKEN`, model weights, checkpoints, or generated WAVs to Git.
- Never run `git pull`, `git pull --rebase`, or force-push (`AGENTS.md`).
- Keep `Rasa` female-neutral baseline separate from `ASSET-007`.

## Review Focus

- `test_exact_resume_matches_uninterrupted_run` and `test_resume_rejects_mismatched_batch_size` must use a deterministic `_tiny_config()` and `_make_samples()` matching `build_default_hindi_vocabulary()`.
- `synthesize_chitra_custom.py` must refuse to overwrite an existing output WAV (exclusive-create), reject non-Devanagari input, and never print private input text to stdout/stderr.
- All 374+ unit tests must pass with zero skipped neural tests when CPU PyTorch is installed.
- `docs/PENDING_GATES.md` must clearly separate verified local software/synthetic execution from owner-gated GPU training, real WAV listening review, ASSET-007 data/rights remediation, and Android/device testing.

---

### Task 1: Fix `ChitraFullModelAndTrainerTests` missing helpers in `test_chitra_full_model_and_trainer.py`

**Files:**
- Modify: `prototype/python/tests/test_chitra_full_model_and_trainer.py`

- [ ] **Step 1: Verify failure with CPU PyTorch**
  Run: `PYTHONPATH=prototype/python /home/antigravity/.chitra_venv/bin/python -m unittest prototype/python/tests/test_chitra_full_model_and_trainer.py -v`
  Expected: FAIL with `AttributeError: 'ChitraFullModelAndTrainerTests' object has no attribute '_tiny_config'`

- [ ] **Step 2: Add `_tiny_config(self)` and `_make_samples(self, vocab, count: int)`**
  Implement `_tiny_config(self)` returning `self._small_config(vocab_size=build_default_hindi_vocabulary().vocab_size, pad_id=build_default_hindi_vocabulary().pad_id)` and `_make_samples(self, vocab, count: int)` returning deterministic `ChitraUtteranceSample` instances with valid Hindi token IDs and synthetic waveforms of lengths aligned to `hop_length=16`.

- [ ] **Step 3: Re-run `test_chitra_full_model_and_trainer.py`**
  Expected: All 7 existing tests PASS.

---

### Task 2: Add end-to-end subprocess test for `synthesize_chitra_custom.py`

**Files:**
- Modify: `prototype/python/tests/test_chitra_full_model_and_trainer.py`

- [ ] **Step 1: Add `test_synthesize_chitra_custom_cli_runs_end_to_end`**
  Train a 2-step synthetic checkpoint using `train_chitra_custom.py --synthetic-smoke`, then invoke `synthesize_chitra_custom.py` with Devanagari text `"नमस्ते भारत"`, verify:
  - exit code 0
  - JSON stdout has `status == "ok"`, `sample_rate_hz == 16000`, `checkpoint_step == 2`
  - private input text `"नमस्ते भारत"` is NOT printed in stdout or stderr
  - output WAV is valid PCM-16 mono WAV with `nframes > 0`
  - re-running with the same `--output-wav` fails (exclusive-create)

- [ ] **Step 2: Run `test_chitra_full_model_and_trainer.py`**
  Expected: All 8 tests PASS.

---

### Task 3: Execute full Python + PyTorch test suite & synthetic pipeline verification

- [ ] **Step 1: Run `compileall` on `prototype/python` and `deployment`**
- [ ] **Step 2: Run full `unittest discover` with `/home/antigravity/.chitra_venv/bin/python` (CPU PyTorch)**
  Expected: 375/375 tests PASS, 0 skipped, 0 errors, 0 failures.
- [ ] **Step 3: Run synthetic CLI train + resume + synthesize + `audio_diagnostics` check in `/tmp`** (never committed to Git).

---

### Task 4: Create `docs/PENDING_GATES.md` and update repository logs/docs

**Files:**
- Create: `docs/PENDING_GATES.md`
- Modify: `README.md`, `docs/MASTER_PLAN.md`, `docs/ROADMAP.md`, `docs/COORDINATION/WORKSTREAM_BOARD.md`, `docs/LOGS/CHANGELOG.md`, `docs/LOGS/CHANGE_AUDIT.md`, `docs/LOGS/TESTING_HISTORY.md`, `docs/LOGS/GIT_SYNC_HISTORY.md`

- [ ] **Step 1: Write `docs/PENDING_GATES.md`** listing all items that cannot be executed in this headless CPU-only VM (GPU training continuation on Kaggle/Colab, held-out Hindi evaluation + human listening, ASSET-007 multi-session data & rights remediation, ASSET-007 adaptation, native Android Kotlin/Compose Liquid Glass app + POCO M6 5G offline test, PR #140 review/merge).
- [ ] **Step 2: Update `README.md`, `docs/MASTER_PLAN.md`, `docs/ROADMAP.md`, `docs/COORDINATION/WORKSTREAM_BOARD.md`, and `docs/LOGS/*`** with `CHI-126` evidence.

---

### Task 5: Commit, push, open PR, and report in Issue #92

- [ ] **Step 1: Verify `git status` has no private files, WAVs, checkpoints, or venvs**
- [ ] **Step 2: Commit and `git push -u origin fix/chi126-full-model-tests-and-pending-gates-20261227`**
- [ ] **Step 3: Create PR via `gh pr create` and verify CI workflows pass**
- [ ] **Step 4: Post `[HANDOFF | CHI-126]` in Issue #92**
