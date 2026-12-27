# CHI-102 — Isolated Coqui VITS runtime compatibility check

**Base:** main at `26732a23ba36343691608eaca9ac7fe33f70b896`.  
**State:** implementation added; dedicated Python 3.10/3.11 Actions verification pending.  
**Purpose:** close the install/import uncertainty for the existing optional `TTS==0.22.0` adapter dependency without installing it into CHITRA's default package or Python 3.12 contract environment.

## Contract

- Run only in isolated Python 3.10 and 3.11 GitHub Actions jobs.
- Install CPU-only `torch==2.2.2+cpu` and `torchaudio==2.2.2+cpu` from the official PyTorch CPU wheel index, then install the already-pinned `prototype/python/requirements-runtime-coqui-vits.txt` (`TTS==0.22.0`). Existing requirements and base `pyproject.toml` dependencies remain unchanged.
- Run `pip check`, import `TTS.utils.synthesizer.Synthesizer`, verify its constructor exposes `tts_checkpoint`, `tts_config_path`, and `use_cuda`, and confirm CPU-only PyTorch/TorchAudio versions match.
- The read-only `scripts/check_coqui_runtime.py` emits a JSON diagnostic. It does not locate or load model weights/config, access a dataset, download a checkpoint, start training or synthesize audio.
- Optional test cases also validate rejection of unsupported Python, package-version drift, Torch/TorchAudio mismatch, CUDA builds and Synthesizer API drift. The live import test skips in the dependency-free base test environment.

## Boundaries

This milestone establishes only package installation/import/API compatibility on Ubuntu Actions. It does not establish native Windows installability, owner-PC compatibility, training speed, GPU readiness, Rasa import, a trained model, local inference, offline speech generation or Android support. No real ASSET-007 or Rasa assets are supplied to the workflow. No model artifact is loaded.

A failed runtime matrix must be recorded as a compatibility blocker; do not silently change the TTS pin or replace the legacy runtime in this task.
