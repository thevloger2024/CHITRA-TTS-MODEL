# CHI-104 — Kaggle synthetic-only CUDA preflight

**Project:** MARK 39 — CHITRA TTS MODEL  
**Status:** Notebook and static contract tests added; actual Kaggle execution remains owner-run and pending.  
**Purpose:** confirm a private Kaggle GPU runtime can execute one tiny PyTorch synthetic tensor step before any Rasa dataset transfer is considered.

## What the notebook does

The self-contained notebook is `prototype/python/notebooks/kaggle_synthetic_cuda_preflight.ipynb`. It:
- reports Python, installed Torch/TorchAudio/TTS versions and read-only `/kaggle/working` free space;
- checks `torch.cuda.is_available()` and reports GPU name, total VRAM and free VRAM where supported;
- creates a tiny throwaway MLP with freshly generated random tensors, then performs one forward pass, backward pass and optimizer step on CUDA;
- reports CUDA step success independently from the pinned CHITRA runtime candidate check (Python 3.10/3.11, exact TTS 0.22.0, matching Torch/TorchAudio, CUDA build and Synthesizer constructor API).

It does **not** install packages, connect to a network, read environment variables or secrets, attach/read a dataset, access Rasa or ASSET-007 data, save files/checkpoints, load models, write WAVs or synthesize audio. If CUDA is not visible, it reports `BLOCKED_NO_CUDA`; there is no CPU fallback.

## How the owner runs it

1. Open the notebook file from this repository and upload it to a **private** Kaggle Notebook.
2. In Notebook Settings, select **Accelerator → GPU**. Do not attach any dataset.
3. Run all cells. The notebook has no pip-install or download step.
4. Record the printed JSON report privately. Do not publish outputs or commit them to Git.
5. Compare the two status fields:
   - `synthetic_cuda_step.status = PASS` means this Kaggle session executed the tiny synthetic CUDA step.
   - `trainer_runtime_preflight.status = CANDIDATE_RUNTIME_PASS` means the currently installed packages also passed simple version and Synthesizer API checks. It still is not an end-to-end CHITRA training test.
6. If Python is outside 3.10/3.11, TTS 0.22.0 is absent, Torch/TorchAudio versions differ, or CUDA is unavailable, leave the corresponding gate BLOCKED. Do not start installing or changing packages in this notebook.

The notebook is a preflight only. It does not authorize Rasa terms acceptance, HF_TOKEN use, data transfer, full import, real training, checkpoint creation or voice generation. Those are separate owner approval gates.

## Kaggle resource and data-handling notes

Kaggle's official notebook documentation describes free GPU access, but availability is limited and a busy queue may prevent assignment. The same documentation lists a 20 GB auto-saved `/kaggle/working` area and published P100 / T4 x2 hardware profiles. Kaggle's separate efficient-GPU guidance describes a weekly free GPU quota that may vary with demand/resources. These are published platform descriptions, not a guarantee for an individual account. Check the live UI before selecting a provider.

Official references:
- [Kaggle Notebooks](https://www.kaggle.com/docs/notebooks)
- [Kaggle Efficient GPU Usage](https://www.kaggle.com/docs/efficient-gpu-usage)

The 20 GB output allocation is not evidence that the full filtered Rasa corpus fits. The CHI-101 training cap of 16 train and 4 validation samples is applied only after the complete local dataset is validated and loaded. Measure the full filtered subset's storage requirement, review Rasa/provider data terms and get explicit owner approval before any hosted dataset transfer.

## Runtime evidence already available

CHI-102 verified the pinned Coqui runtime in isolated CPU environments:
- Python 3.10 and 3.11 each installed TTS 0.22.0 and matching CPU Torch/TorchAudio.
- Both passed pip dependency checks and imported the Synthesizer API with the adapter's required constructor parameters.
- The focused compatibility suite passed 8/8 in each environment.

That does not prove Kaggle's installed Python is compatible, that a CUDA Torch/TorchAudio pair will work with TTS, or that the CHI-101 trainer completes. This notebook reports those package/version conditions separately and runs only a generic synthetic CUDA step.

## Scope boundary

No Kaggle account was accessed and no notebook session was started while authoring CHI-104. No package install, internet download, dataset upload, Hugging Face token, private recording, checkpoint, GPU spend, real training or speech synthesis occurred. Rasa remains a separate studio-speaker baseline, not ASSET-007. All CHI-095–CHI-099 neural components and the CHI-101 trainer remain untouched.
