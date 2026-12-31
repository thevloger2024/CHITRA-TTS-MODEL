# CHITRA Execution & Cross-Account Handoff Ledger (`DEC-024`)

This ledger is the single source of truth for **what was executed, what output was observed, where training checkpoints live, and what the next contributor/agent account should do next**.

> **Security Reminder:** Never paste `HF_TOKEN`, Kaggle keys, OAuth tokens, private audio, or `.pt` weights here. Always use placeholders like `$HF_TOKEN` or `<RUN_DIR>`.

---

## 1. Current Repository & Training Snapshot (as of 2026-12-27)

- **Main Branch Head:** `88d196d` (`PR #140`–`#149` merged)
- **Active Training Target:** `CHI-093` Candidate B (`ChitraVitsModel`), `ai4bharat/Rasa` Hindi Female Neutral baseline (`10,694` train / `559` validation utterances, `22,050 Hz` mono PCM-16 WAV, `80` mel channels, `5,466,850` frames in `acoustic_stats.json`)
- **Latest Observed Colab T4 Training State (`run_01`, as of 2026-12-31):**
  - Checkpoints saved on Shared Google Drive (`chitra_training/run_01/checkpoints/`, 57 checkpoints total) through **`step-0016250.pt`** (plus `.meta.json`).
  - Latest `metrics.jsonl` entry: **`step 16350` (`epoch 5`)** — `gen_total: 5.390365`, `disc_loss: 1.695312`, `kl_loss: 0.145391`, `mel_l1_loss: 0.228707` (`0.215297` at `step 16250`), `wav_l1_loss: 0.061766` (`0.040654` at `step 16250`).
  - `amanpandit` Colab GPU session ended after hitting GPU quota; all checkpoints through `step-0016250.pt` are preserved on Google Drive for immediate resume from the owner's main account.
- **Private `ASSET-007` Dataset Prep (Outside Git, Google Drive only):**
  - Prepared `chitra_training/asset007_dataset` (`152` valid clips: `145` train / `7` validation, `288.78` seconds / `4.81` minutes, `22,050 Hz` mono PCM-16 WAV, `0` skipped). Kept strictly outside Git.
- **Important Resume Fix Merged in `main` (`CHI-124` + `CHI-126`):**
  - `ChitraTrainer` saves/restores `batch_cursor`, `batch_size`, and CPU/CUDA/sample RNG states and skips unalignable or >512-token utterances. Always clone `main` fresh in Colab/Kaggle and keep `--batch-size 4`.

---

## 2. Executed Commands & Observed Outputs Log (Newest First)

### 2026-12-27 — `CHI-124` | Exact Checkpoint Resume & Synthetic CLI JSON Fix (Merged PR #139)
- **Branch / Commit:** `main` @ `86753d04879a8340e8b38d2274bc4a7c99f2c8d3`
- **Executed:**
  - Updated `prototype/python/chitra_tts/neural/trainer.py` to persist/restore `batch_cursor`, `batch_size`, `torch_rng_state`, `cuda_rng_state`, and `sample_rng_state`.
  - Updated `prototype/python/tests/test_chitra_full_model_and_trainer.py`.
- **Observed Output:** Unit tests verified exact resume equivalence and batch-size mismatch rejection; merged via PR `#139`.

### 2026-12-27 — Kaggle GPU Training Run (Owner Execution, In Progress / Pending Output)
- **Environment:** Kaggle GPU (`cuda`), working dir `/kaggle/working`
- **Executed Command (Sanitized):**
  ```bash
  export PYTHONPATH="/kaggle/working/chitra/prototype/python:${PYTHONPATH:-}"
  CKPT_DIR="/kaggle/working/run_01/checkpoints"
  LATEST_CKPT=$(ls -1 "$CKPT_DIR"/*.pt | sort | tail -n 1 | xargs -I{} basename {} .pt)
  echo "Resuming from latest checkpoint: $LATEST_CKPT"

  python3 -u /kaggle/working/chitra/prototype/python/scripts/train_chitra_custom.py \
    --output-dir "/kaggle/working/run_01" \
    --dataset-dir "/kaggle/working/rasa_hi_f" \
    --acoustic-stats-json "/kaggle/working/run_01/acoustic_stats.json" \
    --resume-checkpoint "$LATEST_CKPT" \
    --device cuda \
    --amp \
    --batch-size 4 \
    --epochs 100 \
    --checkpoint-every-steps 250 \
    --log-every-steps 10
  ```
- **Observed Output:**
  - Resumed cleanly from `step-0001250` (`{"event": "resumed", "step": 1250}`, `10694` train / `559` val entries).
  - `step 1260`: `gen_total: 8.06525`, `disc_loss: 1.671875`, `kl_loss: 0.178979`, `mel_l1_loss: 0.354875`, `stoch_dur_nll: 2.92485`.
  - `step 1280`: `stoch_dur_nll` broke down from `2.92` to `1.43194` (`gen_total: 6.536757`).
  - `step 1750`: `checkpoint_saved` (`sha256: c49a79b6d482`), `gen_total: 5.258199`, `kl_loss: 0.152841`, `mel_l1_loss: 0.341012`, `stoch_dur_nll: 0.419997`.
  - `step 1910`: `mel_l1_loss: 0.28576`, `gen_total: 4.763231`.
  - `step 1970`: `gen_total: 5.313472`, `disc_loss: 1.664062`, `kl_loss: 0.148486`, `mel_l1_loss: 0.352256`, `stoch_dur_nll: 0.284891`, `peak_cuda_mib: 1210.33` (max observed `4161.7 MiB` at `step 1940`).
- **Next Action:** Continue training (or inspect/listen to `step-0001750` / `step-0002000` synthesis sample once saved); keep `--batch-size 4`.

### 2026-12-27 — Colab T4 Full Rasa Hindi Female Baseline Training (`run_01`)
- **Environment:** Google Colab Tesla T4 (`Python 3.13.18`, `PyTorch 2.14.1+cu130`, `112.54 GB` free disk)
- **Executed Commands & Observed Outputs:**
  1. `fit_chitra_acoustic_stats.py` (with `CHI-122` lazy disk streaming):
     - `Loaded 10694 training manifest entries; streaming WAVs...`
     - `{"status": "ok", "utterances": 10694, "frames": 5466850}`
     - `Ready: 10694 train entries, 559 validation entries.`
  2. `train_chitra_custom.py` (`--device cuda --amp --batch-size 4 --epochs 50 --checkpoint-every-steps 500 --log-every-steps 25`):
     - `step 25`: `gen_total: 24.697393`, `disc_loss: 2.03125`, `mel_l1_loss: 2.003385`, `kl_loss: 1.005677`
     - `step 500`: `gen_total: 8.269138`, `disc_loss: 1.320312`, `mel_l1_loss: 0.355183`, `kl_loss: 0.261821` (`checkpoint_saved`, `sha256: 5320eb56d14a`, `51M` `.pt` + `1.3K` `.meta.json` in Google Drive)
     - `step 600`: `gen_total: 8.462396`, `disc_loss: 1.3125`, `mel_l1_loss: 0.353449`, `kl_loss: 0.247857`
  - **Outcome:** Stopped when Colab GPU quota exhausted; checkpoints preserved on Google Drive.

### 2026-12-27 — Smoke Test & Pipeline Fixes (`CHI-119`, `CHI-120`, `CHI-121`, `CHI-122`, `CHI-123`)
- **Colab Smoke Results:**
  - Synthetic smoke (5 steps): `parameters.total: 4362951`, `gen_total: 45.711361`, `mel_l1_loss: 3.607943`, `peak_cuda_mib: 505.57`.
  - 100-utterance Rasa smoke (20 steps): `parameters.total: 4363719`, `gen_total: 25.714127`, `mel_l1_loss: 2.040818`, `peak_cuda_mib: 1152.18`.
  - `synthesize_chitra_custom.py` (`step-0000020`): `{"status": "ok", "output_wav": "sample_smoke.wav", "sample_rate_hz": 22050, "duration_seconds": 0.685, "checkpoint_step": 20}`.
- **Merged Fixes:** `CHI-120` (Rasa uppercase style filter), `CHI-121` (AMP float32 acoustic frontend cast + Devanagari candra vowel `ऍ`/`ऑ` support + device-matched RNG), `CHI-122` (lazy disk-streaming dataset & stats loader), `CHI-123` (training status docs).

---

## 3. Cross-Account GPU Training Continuity Playbook

**Yes — the exact same model can be trained across multiple Google Colab and Kaggle accounts without starting over.**

### How it works
`train_chitra_custom.py` stores all state needed for exact resumption inside `<RUN_DIR>`:
- `<RUN_DIR>/checkpoints/step-XXXXXXX.pt` + `.meta.json` (model weights, optimizers, `epoch`, `batch_cursor`, `batch_size`, RNG states, SHA-256)
- `<RUN_DIR>/acoustic_stats.json`
- `<RUN_DIR>/vocabulary.json`
- `<RUN_DIR>/metrics.jsonl`

### Option A: Continuing across different Google Colab accounts (Shared Google Drive)
1. On **Account #1**, share the Drive folder `MyDrive/chitra_training/run_01` (Editor access) with **Account #2** / **Account #3**.
2. On **Account #2**, add a shortcut of that shared folder into `MyDrive/chitra_training/run_01` (or pass the shared folder path directly).
3. Clone `main` fresh (`git clone https://github.com/thevloger2024/CHITRA-TTS-MODEL.git /content/chitra`), install `pip install -q --no-deps -e /content/chitra/prototype/python`, import/reuse `/content/rasa_hi_f`, and run `train_chitra_custom.py` with `--resume-checkpoint <LATEST_CKPT>` and the **exact same `--batch-size 4`**.

### Option B: Continuing between Colab and Kaggle (or across Kaggle accounts)
1. Upload `<RUN_DIR>` (`run_01/`) as a **Private Kaggle Dataset** (or download the latest `step-XXXXXXX.pt`, `step-XXXXXXX.meta.json`, `acoustic_stats.json`, `vocabulary.json`, `metrics.jsonl` into the next account's working dir).
2. Always keep `--batch-size 4` identical to the checkpoint metadata.
3. After each GPU session ends, record the latest `step-XXXXXXX`, final loss metrics, and storage location in Section 2 of this file and push to Git.

---

## 4. Template for Future Entries

```markdown
### YYYY-MM-DD — <CHI-XXX> | <Short Title> (Account / Environment)
- **Branch / PR / Commit:** `<branch>` | PR `#<num>` | `<sha>`
- **Executed Command (Sanitized):**
  ```bash
  <command without secrets>
  ```
- **Observed Output / Metrics:**
  - `<exit code, step, loss values, test counts>`
- **Checkpoint State & Location:** `<e.g. step-0001000 in Shared Drive run_01, batch_size=4>`
- **Next Action:** `<exact next step for the next contributor/agent>`
```

## 2026-12-30 — CHI-129 research intake and contributor gate

- **Contributor:** C3 — ChatGPT repository coordinator.
- **Branch:** `docs/chi129-research-first-governance-20261230` (based on `ba633e8c4d6a3552f2ca631c51bca604be46a152`).
- **Purpose:** Preserve owner-supplied local Hindi TTS/voice-cloning research as a review-only digest and enforce the per-task research-first reading gate for every contributor/agent.
- **Changed areas:** research intake, agent/project rules, documentation index/master-plan note, contributor roster/workstream board, and project logs.
- **Execution:** No dataset access/import, audio processing, training, checkpoint operation, model download, inference, speaker adaptation, cloud compute or release action was performed.
- **Privacy:** No private audio, transcripts, credentials, embeddings or model weights were accessed or committed.
- **Next action:** Review the CHI-129 PR, verify reading-gate and path-ownership requirements, and require each contributor to post a task-specific READ-GATE PASS before their next edit.


## 2026-12-31 — CHI-132 Hindi female transcript prompt handoff

- **Contributor:** C3 — ChatGPT repository coordinator.
- **Branch / base:** `docs/chi132-hindi-female-transcript-prompt-handoff-20261231` from `49c46b8a2bce650f0bb8f6a5723ca84ea46b848d`.
- **Initial prompt-file commit:** `bec6bea77c255d41d3620ea0a570fdef3be0290b`; documentation/index/coordination/log synchronization commits follow on this branch.
- **Purpose:** allow another ChatGPT/contributor account to continue generic Hindi female-speaker prompt generation without depending on this conversation.
- **Canonical prompt file:** `docs/VOICE/HINDI_FEMALE_TRANSCRIPT_PROMPTS_HANDOFF.md`.
- **Prompt state:** 11 batches / 110 generic written prompts / IDs 001–110. Four first-person masculine lines (IDs 008, 021, 025, 030) are flagged with recommended feminine forms before recording. Future prompts remain 10 per batch and 2–4 words per line unless the owner changes the rule.
- **Audio state for this prompt collection:** 0 recordings and 0 verified audio/text pairs observed in this conversation. No checkpoint or training step was created from these 110 prompt texts.
- **Privacy:** all private recordings, ASSET-007 labels, embeddings, permission evidence, credentials, checkpoints and model weights remain outside Git.
- **Next account action:** read the prompt handoff fully; continue with Batch 12 / IDs 111–120; record any approved audio locally under the private data workflow; update prompt count, recording count and verification count separately.
- **Separate model-training continuity:** consult the training snapshot and resume procedure already recorded above in this ledger. The latest recorded Colab T4 Rasa-baseline state is separate from the 110 prompt collection; use the recorded checkpoint location and matching `--batch-size` when resuming, and never put checkpoint files in Git.
- **PR:** [#149](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/149), open and mergeable at last inspection; owner review is required before integration into `main`. The head at PR creation was `af6d511937dcad2da9758177fe3e433d9a54522d`; see the PR for any later head updates. Codex review was running and no CI status checks were reported at last inspection.
