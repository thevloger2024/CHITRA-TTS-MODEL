# CHI-105 — Kaggle synthetic-only CUDA preflight notebook

**Date:** 2026-12-27  
**Base:** main at aba0fc2776f743c18fc426bde6275c77c4a3af49  
**Branch:** feat/chi105-kaggle-synthetic-preflight-20261227  
**Status:** Notebook implementation and static safety tests; owner-run hosted preflight remains pending.

## Purpose

Provide a self-contained notebook to determine whether a private Kaggle notebook runtime can see a CUDA GPU and execute one tiny synthetic optimizer step. Separately inspect whether the installed environment matches CHITRA's pinned Coqui trainer requirements.

This is an environment preflight only. It is not a CHITRA model, training run, dataset test or speech-generation task.

## What the notebook reports

- Python, PyTorch, TorchAudio and Coqui TTS package versions.
- PyTorch CUDA runtime version and whether PyTorch can see a CUDA device.
- Each visible CUDA device's name and total/free VRAM where the driver exposes it.
- Current free bytes under /kaggle/working; it does not scan the directory or estimate corpus size.
- cuda_synthetic_step: one small random-tensor forward/backward/SGD optimizer step on cuda:0, or BLOCKED.
- pinned_chitra_trainer_stack: separate status requiring Python 3.10/3.11, exact TTS 0.22.0, identical Torch/TorchAudio version and build strings, a CUDA-enabled PyTorch build, visible CUDA and the adapter's Synthesizer constructor API.

The two status fields must be read independently. A CUDA pass does not imply the pinned trainer stack is compatible.

## Safety and side-effect boundary

The notebook:
- does not install or upgrade packages;
- does not access the network or read environment variables/secrets;
- does not read any Rasa, ASSET-007, transcript, manifest or audio path;
- does not import or use HF_TOKEN;
- does not save model/optimizer state, checkpoints, WAV files or other output files;
- does not generate audio or instantiate the CHITRA TTS model;
- does not fall back to CPU when CUDA is absent.

It reports BLOCKED rather than changing the environment when dependencies or hardware are missing. No Kaggle account is created or accessed by this repository task, and no hosted notebook is executed by CI.

## Owner-run procedure

1. Import prototype/python/notebooks/kaggle_synthetic_cuda_preflight.ipynb into a private Kaggle notebook.
2. Explicitly select the GPU accelerator and run the notebook cells.
3. Preserve the result privately. Do not publish notebook output if it contains account or environment metadata.
4. Stop if either relevant gate is BLOCKED. Do not transfer a dataset or start training as a response to this preflight.

A successful result is not permission to import the gated Rasa dataset. The owner must separately review dataset terms, provider data handling, privacy, storage/retention and explicitly authorize any subsequent data transfer or training. CHI-101's 16-train/4-validation sample cap applies after the complete pinned dataset has been imported and validated; it does not limit the import itself.

## CI interpretation

The Python 3.10/3.12 GitHub Actions workflow validates only notebook JSON, Python syntax, required report fields and static side-effect constraints. It does not install PyTorch, allocate a GPU, access Kaggle or prove CUDA availability.

## References

- Kaggle Notebooks documentation: https://www.kaggle.com/docs/notebooks
- Kaggle efficient GPU usage: https://www.kaggle.com/docs/efficient-gpu-usage
- CHI-103 provider decision: docs/RESEARCH/CHI-103-GPU-PROVIDER-DECISION.md
