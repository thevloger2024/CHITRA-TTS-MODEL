# DEC-024: Mandatory Execution Logging and Cross-Account Handoff (CHI-125)

**Status:** ACCEPTED (Owner instruction, 2026-12-27)
**Applies to:** All repository contributors, coding agents, and automated sessions working in `thevloger2024/CHITRA-TTS-MODEL`

## Purpose

The repository owner operates across multiple contributor/agent accounts and multiple external GPU compute accounts (Google Colab and Kaggle). If one Antigravity/agent account exhausts its credits or a Colab/Kaggle account hits its GPU quota, work must resume seamlessly from another account with **zero lost context, zero duplicate work, and zero overlap**.

## Mandatory Rules

1. **Log every meaningful action to Git:**
   - Every contributor or agent must record:
     - Active task ID (`CHI-*`), branch name, base commit SHA, and PR number/link.
     - Sanitized commands executed (both in the repo VM and on Colab/Kaggle GPU sessions).
     - Exact observed outputs, metrics, exit status, and any errors or blockers.
     - Exact checkpoint state (latest checkpoint step, SHA-256 prefix if reported, storage location type such as Shared Google Drive or Private Kaggle Dataset, and `--batch-size` used).
     - Clear "Next Action" instructions so any other account can pick up immediately.
   - Record these updates in `docs/LOGS/HANDOFF_LEDGER.md`, `docs/LOGS/CHANGELOG.md`, and `docs/LOGS/CHANGE_AUDIT.md`, and post concise coordination updates in GitHub Issue `#92` before editing (`[START]`) and after pushing (`[HANDOFF]`).

2. **Cross-account GPU training continuity:**
   - `ChitraTrainer` (`CHI-119` and `CHI-124`) persists full training state in each checkpoint (`checkpoints/step-XXXXXXX.pt` + `.meta.json`): model weights, both AdamW optimizers, `epoch`, `batch_cursor`, `batch_size`, and CPU/CUDA/sample RNG states.
   - Therefore, training **can continue identically across different Google Colab or Kaggle accounts** from the exact step where the previous account stopped, provided:
     - The `run_01/` artifact directory (`checkpoints/`, `acoustic_stats.json`, `vocabulary.json`, `metrics.jsonl`) is shared across accounts via a **Shared Google Drive folder** or a **Private Kaggle Dataset**.
     - The resuming account checks out the same repository commit/branch and passes the **same `--batch-size`** used when the checkpoint was saved (`CHI-124` rejects mismatched batch sizes to protect exact cursor alignment).

3. **Security, privacy, and Git hygiene (unchanged):**
   - **Never** log or commit `HF_TOKEN`, Kaggle API keys, OAuth tokens, passwords, private voice recordings (`ASSET-007`), private transcripts, or `.pt` model weights to Git.
   - Sanitize all logged commands (replace secrets with `<HF_TOKEN>` or `$HF_TOKEN` placeholders).
   - **Strict ban:** Never run `git pull`, `git pull --rebase`, or force-push (`--force` / `--force-with-lease`).
   - **Language rule (`DEC-023`):** All repository files, logs, and issue `#92` updates must remain in **English**; direct conversation with the owner remains in **Hindi (Devanagari)**.
