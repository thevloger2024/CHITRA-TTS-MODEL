# CHI-103 — Free GPU provider decision for the CHI-101 Rasa baseline smoke

**Date:** 2026-12-27  
**State:** Research recommendation; owner approval and live preflight still required.  
**Scope:** Compute-provider selection for the separate, one-epoch Rasa female-neutral VITS baseline smoke only. This is not a replacement for CHITRA's custom from-scratch neural architecture.

## Recommendation

**Try Kaggle first on its free tier; keep free Colab as the fallback. Do not buy a GPU plan for this milestone.**

Kaggle is the first candidate because its official notebook documentation publishes concrete session and storage specifications and documents free GPU availability. Its current notebook documentation lists up to 12 hours per CPU/GPU editing session, 20 GB of auto-saved notebook output under `/kaggle/working`, and P100 / T4 x2 hardware specifications. Its GPU guidance describes a weekly free GPU quota of 30 hours, sometimes higher depending on demand and available resources. Free GPU availability is limited and may queue; none of these figures guarantees that a particular account receives a specific device or session.

Official references:
- Kaggle Notebooks and technical specifications: https://www.kaggle.com/docs/notebooks
- Kaggle efficient GPU usage and quota guidance: https://www.kaggle.com/docs/efficient-gpu-usage

Colab is not an unconditional fallback. Google explicitly says free GPU availability, GPU type, usage limits and VM lifetime vary dynamically and are not guaranteed or published as fixed quotas. Its FAQ also lists "creating deepfakes" among activities prohibited on all managed runtimes. The FAQ does not define whether every form of TTS training falls into that category. Because this project trains a voice-synthesis baseline, do not choose managed Colab unless Google clarifies that the proposed Rasa baseline work is permitted. Its FAQ says free notebooks can run for at most 12 hours, depending on availability and usage patterns.

Official reference:
- Google Colab FAQ — restricted activities and resource limits: https://research.google.com/colaboratory/faq.html

This selection is an operational preference, not a claim that Kaggle is currently available, that its GPU supports the pinned runtime, or that the corpus fits its storage. Check the actual account/session UI immediately before use. If neither free provider offers a compatible GPU, stop rather than enabling paid compute.

## Important data-size distinction

The CHI-101 `--gpu-smoke` cap limits the samples passed to the Coqui trainer (at most 16 training and 4 validation samples). It does **not** make the complete Rasa import a 20-sample download.

The existing importer and dataset validator require a complete, pinned Rasa import with non-empty train, validation and held-out test splits before training. The trainer validates the complete dataset before the selected training/validation lists are capped. The exact on-disk size of the filtered Hindi/female/neutral subset has not been measured in this repository. Do not assume it fits within Kaggle's 20 GB auto-saved output allocation. The additional scratch area described by Kaggle is not auto-saved and must not be treated as durable checkpoint storage.

Before importing any corpus:
1. Confirm the exact filtered subset's expected/actual storage requirement through an owner-approved, non-sensitive measurement.
2. Check available persistent and temporary disk space in the live session.
3. Ensure there is enough room for WAV files, manifest/metadata, temporary extraction, logs and any diagnostic checkpoint, with a safety margin.
4. If capacity or retention is unclear, do not start the full import. A partial `--max-samples` import is only a diagnostic and is not eligible for training.

## Required preflight order

1. **Terms and data rights:** the repository owner reviews and accepts the gated AI4Bharat Rasa terms in the owner's own Hugging Face account. The owner separately confirms that processing the corpus on the selected hosted provider is compatible with the dataset terms and the owner's data-handling requirements. Acceptance of Hugging Face terms alone is not blanket approval for every cloud-storage or processing arrangement.
2. **Private notebook:** use a private notebook/workspace. Keep notebook source, outputs, logs and temporary files private. Do not publish notebook versions or outputs containing dataset-derived material, credentials or checkpoints.
3. **Secret handling:** expose `HF_TOKEN` only through the provider's supported secret facility at runtime. Never type the token into a notebook cell, source file, command line, output, GitHub issue, chat or Git commit.
4. **Hardware check before corpus transfer:** run `nvidia-smi`; verify that PyTorch reports `torch.cuda.is_available() == True`; record GPU model and available VRAM in a private experiment note. A GPU shown by `nvidia-smi` but unavailable to PyTorch is a blocker.
5. **Python/runtime check:** the repository's pinned Coqui `TTS==0.22.0` training recipe is restricted to a separate Python 3.10/3.11 environment. Do not alter the Python 3.12 contract-test environment. Verify the exact TTS, PyTorch and TorchAudio compatibility in an isolated environment before importing the full corpus. Kaggle/Colab default Python versions and installed packages may change; do not assume compatibility.
6. **Storage and retention check:** verify available disk and the provider's current retention/deletion controls before any download. Keep private checkpoint outputs out of public Git and public notebook outputs. Do not upload any ASSET-007 material to a hosted notebook as part of this baseline work.
7. **Explicit run approval:** the owner approves the exact provider, notebook privacy, dataset location, output location and one-epoch experiment before training begins.
8. **Bounded run and listening:** use the existing CHI-101 `--gpu-smoke` mode only after every gate passes. A completed checkpoint can then be evaluated with the existing local `synthesize_rasa_baseline.py` evaluator, labelled **Rasa baseline (not ASSET-007)**.

## Preflight commands

Run these in the selected notebook environment before any gated corpus transfer:

```bash
nvidia-smi
python --version
python -c "import torch; print('torch', torch.__version__); print('cuda_available', torch.cuda.is_available()); print('cuda_runtime', torch.version.cuda); print('gpu', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'NONE')"
df -h
```

Then, from `prototype/python` in the isolated supported environment, use the existing read-only gate:

```bash
python -m chitra_tts.training_preflight --workspace . --require-cuda
```

Only after terms, rights, runtime, capacity and owner authorization are verified, the existing bounded trainer command is:

```bash
python scripts/train_hindi_female_vits.py --dataset-dir private_voice/rasa_hindi_female --output-dir "/absolute/private/path/chitra/rasa-gpu-smoke-01" --gpu-smoke
```

Use a fresh absolute output path outside the Git checkout. Do not start a standard full-dataset CUDA run by omitting `--gpu-smoke`.

## Provider decision table

| Gate | Kaggle (first candidate) | Colab (fallback) |
|---|---|---|
| Published free GPU information | Free GPU documented; current published specs include P100 and T4 x2 hardware profiles; actual availability may queue | Free GPU access is restricted; available GPU type varies |
| Published session information | Up to 12 hours per CPU/GPU notebook editing session | Free notebook maximum up to 12 hours, depending on availability and usage |
| Published storage information | 20 GB auto-saved notebook output; scratch space is not saved after the session | No fixed free-tier storage quota is assumed by this decision; check the live runtime/storage arrangement |
| Quota transparency | GPU guidance describes 30 hours/week or sometimes higher depending on demand/resources | Usage limits are dynamic and Google does not publish a fixed quota |
| CHITRA decision | Try first only if a compatible free GPU is actually assigned and storage/retention gates pass | Use only if Kaggle is unavailable or incompatible and Colab's live free runtime passes the same gates |

## Next operational step: synthetic-only Kaggle preflight

Before moving any Rasa data, open a private Kaggle notebook, explicitly select its GPU accelerator and run the CHI-105 synthetic-only preflight notebook. That notebook must:
- report Python, PyTorch, CUDA runtime, GPU name and available VRAM without reading account secrets;
- run one small randomly generated tensor forward/backward optimizer step only;
- avoid all corpus paths, HF_TOKEN, network downloads, checkpoint writes and audio generation;
- separately label the GPU test result and the CHITRA trainer-stack result (Python 3.10/3.11 plus TTS==0.22.0); a generic notebook's working CUDA does not prove the pinned trainer is installed.

If the provider's default Python is outside 3.10/3.11, record the CUDA probe separately and keep the trainer-runtime gate BLOCKED until an isolated supported runtime is proven. Do not install packages or upload the corpus in this preflight. No hosted notebook has been started by CHI-103.

## What this decision does not authorize

- It does not accept dataset terms, use the owner's Hugging Face credentials, or import Rasa data.
- It does not authorize upload or processing of Rasa or ASSET-007 material in any cloud account.
- It does not open a notebook, allocate a GPU, purchase compute, or incur charges.
- It does not run training, create a checkpoint or generate a WAV.
- It does not alter or remove CHI-095–CHI-099 custom neural components, the CHI-101 trainer, the CHI-101 follow-up, or any other existing work.
- It does not make the Rasa baseline speaker equivalent to ASSET-007.

## Current evidence state

- CHI-101 bounded CUDA smoke mode is merged; see PR #115.
- The CHI-101 follow-up is merged; see PR #116.
- The separate CHI-102 Coqui runtime compatibility task was merged in PR #117 at 2026-12-27T04:59:02Z (merge commit `aba0fc2776f743c18fc426bde6275c77c4a3af49`). Dedicated workflow run #1 ([52059724622](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52059724622)) completed successfully: Python 3.10 and 3.11 both installed `TTS==0.22.0`, installed a matching CPU-only PyTorch/TorchAudio pair, passed `pip check`, imported `TTS.utils.synthesizer.Synthesizer`, confirmed the CHITRA adapter constructor parameters and passed all 8 focused tests. This is CPU-only packaging/API evidence; it does not establish CUDA availability or Kaggle runtime compatibility.
- CHI-102 base workflow run #264 ([52059724619](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52059724619)) passed 320 contract tests on Python 3.10 and 320 on Python 3.12, with six optional skips in each matrix job.
- No live Kaggle/Colab GPU session, full Rasa import, real training run, checkpoint or genuine CHITRA speech was performed by CHI-103.
- The Kaggle/Colab limits above are published platform specifications, not measurements of this owner's account or a guarantee of current availability.


## Verification addendum — 2026-12-27

The CHI-102 runtime-check evidence became available after the initial provider note was committed:

- PR #117 was merged by the repository owner as `aba0fc2776f743c18fc426bde6275c77c4a3af49`.
- Dedicated Coqui runtime-install run #1 (`52059724622`) completed successfully for Python 3.10 and Python 3.11. Both jobs installed the matching CPU-only PyTorch/TorchAudio pair and pinned `TTS==0.22.0`, passed dependency consistency checks, imported the Coqui Synthesizer API used by the adapter, and passed the focused compatibility tests.
- The main-branch Coqui runtime-install run #2 (`52059849573`) also completed successfully for Python 3.10 and 3.11.
- Main Python contract run #266 (`52059849592`) completed successfully on Python 3.10 and Python 3.12.

This verifies the pinned CPU runtime installation/API contract in GitHub Actions. It does **not** verify a CUDA-enabled wheel, cloud-provider GPU visibility, dataset transfer, the actual trainer, training convergence, checkpoint generation, or speech quality. The Kaggle-first / Colab-fallback decision remains conditional on live preflight and owner approval.
