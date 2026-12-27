# CHITRA Pending Owner Gates

Last updated: 2026-12-27 (`CHI-126`)

This document tracks every milestone that **cannot** be completed inside a headless, CPU-only, repository-only environment and requires owner hardware, private assets, or explicit owner review.

---

## 1. Real-Data GPU Training Continuation (Rasa Hindi Female-Neutral Baseline)

- **Current state:** Experimental `DEC-022` custom model run has saved checkpoints in owner's private Google Drive / Kaggle workflow (`step-0001750.pt`, `sha256: c49a79b6d482`, metrics logged through `step 1970`; see `docs/LOGS/HANDOFF_LEDGER.md` in PR #140 and `docs/LOGS/CHI-123-REAL-DATA-TRAINING-AUDIT.md`).
- **Why pending here:**
  1. This VM has **no NVIDIA GPU / CUDA** (`4` CPU cores, `15 GiB` RAM). Full training of 10,694 Rasa utterances (5,466,850 frames) requires GPU compute (Kaggle/Colab T4 or similar).
  2. The gated AI4Bharat Rasa dataset, `HF_TOKEN`, and private Drive checkpoints remain outside Git per `PROJECT_RULES.md`.
- **Owner action:** Continue training on Kaggle/Colab GPU from the preserved private checkpoint using exact resume (`CHI-124`, merged in PR #139) until convergence.

---

## 2. Real Held-Out Hindi Evaluation & Human Listening Review

- **Current state:** `scripts/synthesize_chitra_custom.py` and `evaluation/hindi_baseline_corpus.json` are implemented and verified with synthetic checkpoints.
- **Why pending here:** No trained Rasa checkpoint is present in Git.
- **Owner action:**
  1. After GPU training finishes, run `scripts/synthesize_chitra_custom.py` locally (offline) on held-out Hindi sentences.
  2. Complete the human listening scorecard (`docs/TESTING_LISTENING_REVIEW_TEMPLATE.md`) and verify pronunciation, naturalness, and absence of artifacts.

---

## 3. ASSET-007 Target-Speaker Data & Rights Remediation

- **Current state:** `ASSET-007` R5 pilot has only `34.29` seconds across 4 VAD windows from 1 session, `101` estimated (not human-verified) word timings, and user-attested-only permission evidence (`docs/VOICE/PRIVATE_DATASET_PREPARATION.md`).
- **Why pending here:** Private voice recordings and legal/consent evidence are outside Git and cannot be generated or fabricated.
- **Owner action:**
  1. Record additional clean, multi-session `ASSET-007` Hindi speech.
  2. Complete exact human-verified sentence/word alignment and transcript QA.
  3. Record purpose-specific training/inference rights evidence.

---

## 4. ASSET-007 Speaker Adaptation & Local Model Pack

- **Current state:** Fail-closed local adapter (`DEC-020`) and pack/manifest/permission gates are implemented and contract-tested.
- **Why pending here:** Blocked by Gates #1, #2, and #3 above. `Rasa` female-neutral baseline must never be relabeled or substituted as `ASSET-007`.
- **Owner action:** Train/adapt `ASSET-007` only after Gate #3 passes, then build and SHA-256-verify the local model pack.

---

## 5. Native Android App (`Kotlin + Jetpack Compose`, `Liquid Glass` UI) & Physical Device Offline Test

- **Current state:** Specification and `GOOGLE_AI_STUDIO_MASTER_PROMPT.md` exist; no Android source or APK is built yet (`docs/MASTER_PLAN.md`).
- **Why pending here:**
  1. Per `PROJECT_RULES.md` and `docs/MASTER_PLAN.md`, Android build and device inference start only after desktop model training and real offline WAV inference are accepted.
  2. No Android SDK or physical `POCO M6 5G` device is attached in this remote VM.
- **Owner action:** Once Gates #1–#4 pass, build the native Kotlin + Compose (`Liquid Glass` only) app, install the APK on the physical `POCO M6 5G`, and verify airplane-mode cold-start offline synthesis.

---

## 6. Open Pull Request Review / Merge

- **PR #140** (`docs/chi125-mandatory-execution-logging-handoff-20261227`) — `DEC-024` mandatory execution logging & `HANDOFF_LEDGER.md`. Awaits owner review/merge.
- **PR (CHI-126)** — this branch (`fix/chi126-full-model-tests-and-pending-gates-20261227`), awaiting CI and owner review/merge.
