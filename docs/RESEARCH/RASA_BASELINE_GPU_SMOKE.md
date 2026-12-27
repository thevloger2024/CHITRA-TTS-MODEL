# CHI-101 — Bounded Rasa CUDA baseline smoke

**Project:** MARK 39 — CHITRA TTS MODEL  
**Status:** Implemented as an opt-in local trainer mode; no Rasa data, GPU session, training run, checkpoint or generated WAV was used by this task.  
**Purpose:** provide a small, reversible path to validate the existing Rasa baseline trainer before considering any longer experiment.

## Why this is a separate path

The existing train_hindi_female_vits.py already performs pinned-dataset integrity checks, tokenizer OOV preflight, random initialization, CPU smoke limits and guarded resume. CHI-101 does not replace that recipe and does not delete or disable any existing CHI-095–CHI-099 neural components. It adds one explicit bounded CUDA mode so the first GPU run cannot accidentally become a full training job.

The Rasa studio voice is a separate baseline speaker. It is not ASSET-007, must not be represented as the owner's voice and must not be routed into an ASSET-007 inference adapter.

## Bounded GPU smoke contract

| Setting | Contract |
|---|---:|
| Epochs | exactly 1 |
| Default batch size | 2 |
| Allowed batch size | 1–4 |
| Maximum train examples | 16 |
| Maximum validation examples | 4 |
| Device | PyTorch-visible CUDA GPU required |
| Mixed precision | disabled for this diagnostic mode |
| New output directory | explicit, absolute, outside the Git checkout |
| Resume | same run folder and --gpu-smoke flag required |

The selected prefix is deterministic and preserves the loader's order after the trainer seeds its random sources. The official test split is not passed to the trainer. Existing CPU smoke policy is unchanged (1 epoch, batch size 1, at most 8 train and 2 validation examples). A CUDA run without --gpu-smoke keeps its existing full-dataset behavior.

## Required order

1. **Dataset terms and rights:** the repository owner personally reviews and accepts the gated AI4Bharat Rasa terms in their own Hugging Face account. Confirm that the intended training use is permitted. CHI-101 does not accept terms or access the gated files.
2. **Private import:** use the existing importer with a private local HF_TOKEN. Never paste the token into chat or commit it. Use the full pinned import; --max-samples partial imports are not eligible for training.
3. **Data gate:** run the existing Rasa validator. Human-review transcript accuracy and coverage, inspect the licence attribution and split counts, and preserve the official held-out test split.
4. **Runtime gate:** use a separate Python 3.10/3.11 environment for pinned TTS==0.22.0; install a matching PyTorch/TorchAudio build using the official PyTorch selector. Do not modify the Python 3.12 contract environment. Native Windows compatibility remains unverified; evaluate an isolated WSL2/Linux environment if needed.
5. **Hardware gate:** run the read-only host preflight and require both nvidia-smi and PyTorch CUDA visibility. Choose a provider only after reviewing current compute availability, billing, session limits and data-handling terms.
6. **Explicit experiment authorization:** the owner approves the exact environment, dataset, output location and one-epoch smoke run. No code path starts this experiment automatically.
7. **First run:** use --gpu-smoke. Review the private trainer log, sample counts, training_result.json and checkpoint integrity. Do not infer voice quality from successful optimization steps.
8. **Listening check:** after a real completed checkpoint exists, run the existing synthesize_rasa_baseline.py with a short Hindi prompt and listen locally. Record the result as Rasa baseline, not ASSET-007.

## Commands

From prototype/python, inside the isolated .venv-vits Python 3.10/3.11 environment:

~~~powershell
python -m chitra_tts.training_preflight --workspace . --require-cuda
python scripts/train_hindi_female_vits.py --dataset-dir private_voice/rasa_hindi_female --output-dir "D:/private/chitra/rasa-gpu-smoke-01" --gpu-smoke
~~~

Choose a unique empty absolute output folder outside the Git checkout. The CLI rejects a missing output folder, a repository-contained output path, CPU override, more than one epoch or batch size above four. When resuming an interrupted smoke run, supply the same --continue-path and --gpu-smoke; the persisted run mode prevents it being resumed as ordinary full-data training.

After the trainer writes a completed result and checkpoint, the existing local listening command is:

~~~powershell
python scripts/synthesize_rasa_baseline.py --run-dir "D:/private/chitra/rasa-gpu-smoke-01/<exact-run-folder>" --text "नमस्ते, आज हम हिंदी में बात करेंगे।" --output "D:/private/chitra/rasa-baseline-sample.wav" --device cpu
~~~

The synthesis utility remains local and does not provide an ASSET-007 provider.

## Colab / Kaggle / hosted GPU privacy gate

CHI-101 does not select, open or pay for a hosted notebook. Before using Colab, Kaggle or another provider, the owner must separately approve:
- The provider account and current usage/billing/session terms.
- Whether the Rasa licence and the owner's data-handling requirements permit the dataset to be stored/processed there.
- Where HF_TOKEN is kept (use the provider's secret facility; never embed it in notebook source or output).
- Whether dataset files, checkpoints and logs are retained after the session and how they are deleted.

Do not upload ASSET-007 audio, transcripts, embeddings, permission evidence or target-speaker checkpoints to a hosted service as part of this baseline task. Use synthetic data for the first platform/runtime check. No cloud spend or upload is authorized by this document.

## Limitations

This mode validates only a tiny trainer/checkpoint path. It is not a statistically meaningful training run, a quality benchmark, proof of convergence or a production voice. It does not establish an adequate dataset, speaker rights, GPU compatibility beyond the actual local probe, or a working listening result. A separate full-training authorization is required after reviewing the smoke evidence.

No existing neural work is removed, reverted, renamed or replaced by CHI-101.
