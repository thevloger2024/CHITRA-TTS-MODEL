"""Compatibility guard for the pinned Coqui TTS 0.22.0 training recipe."""
from __future__ import annotations

from collections.abc import Sequence
from typing import TypeVar


SUPPORTED_TTS_022_PYTHON = {(3, 10), (3, 11)}


def require_tts_022_python(version_info: Sequence[int]) -> None:
    """Reject unsupported interpreters before loading training dependencies.

    The dependency-free CHITRA contract suite supports Python 3.12, but the
    legacy Coqui TTS 0.22.0 training recipe requires its own Python 3.10/3.11
    environment. Keep that environment separate from .venv-training.
    """
    if len(version_info) < 2 or tuple(version_info[:2]) not in SUPPORTED_TTS_022_PYTHON:
        raise RuntimeError(
            "The pinned TTS==0.22.0 training recipe requires Python 3.10 or 3.11. "
            "Create a separate .venv-vits; keep the Python 3.12 .venv-training "
            "for contract tests and preparation tools."
        )


def require_cpu_smoke_settings(
    cuda_available: bool,
    allow_cpu: bool,
    epochs: int,
    batch_size: int,
) -> None:
    """Limit CPU-only VITS execution to a deliberate one-epoch smoke test.

    Full training requires a compatible CUDA device. The CPU path exists only
    to check that the installed training pipeline can execute one tiny run.
    """
    if cuda_available:
        return
    if not allow_cpu:
        raise RuntimeError(
            "CUDA GPU not found. Run on a CUDA workstation or explicitly use --allow-cpu."
        )
    if epochs != 1 or batch_size != 1:
        raise RuntimeError(
            "CPU-only CHITRA training is limited to a one-epoch, batch-size-one smoke test. "
            "Pass --epochs 1 --batch-size 1; full training requires a compatible CUDA GPU."
        )


CPU_SMOKE_MAX_TRAIN_SAMPLES = 8
CPU_SMOKE_MAX_EVAL_SAMPLES = 2


_T = TypeVar("_T")


def limit_cpu_smoke_samples(
    train_samples: Sequence[_T],
    eval_samples: Sequence[_T],
    *,
    cuda_available: bool,
) -> tuple[list[_T], list[_T]]:
    """Bound CPU smoke work while leaving CUDA training data unchanged.

    The selected prefix is deterministic and contains references to existing
    samples only. The helper does not copy, mutate, infer or invent examples.
    """
    if cuda_available:
        return list(train_samples), list(eval_samples)
    return (
        list(train_samples[:CPU_SMOKE_MAX_TRAIN_SAMPLES]),
        list(eval_samples[:CPU_SMOKE_MAX_EVAL_SAMPLES]),
    )



# A CUDA smoke run checks the local training loop on a tiny, deterministic
# prefix. It is deliberately separate from normal full-dataset CUDA training.
GPU_SMOKE_DEFAULT_BATCH_SIZE = 2
GPU_SMOKE_MAX_BATCH_SIZE = 4
GPU_SMOKE_MAX_TRAIN_SAMPLES = 16
GPU_SMOKE_MAX_EVAL_SAMPLES = 4


def require_gpu_smoke_settings(
    *,
    cuda_available: bool,
    allow_cpu: bool,
    epochs: int,
    batch_size: int,
) -> None:
    """Require an explicitly visible CUDA device and a tightly bounded smoke run."""
    if allow_cpu:
        raise RuntimeError("--gpu-smoke and --allow-cpu cannot be combined.")
    if not cuda_available:
        raise RuntimeError(
            "--gpu-smoke requires PyTorch to see a compatible CUDA GPU. "
            "Check nvidia-smi, the driver and the matching CUDA PyTorch build."
        )
    if isinstance(epochs, bool) or not isinstance(epochs, int) or epochs != 1:
        raise RuntimeError("--gpu-smoke is limited to exactly one epoch.")
    if (
        isinstance(batch_size, bool)
        or not isinstance(batch_size, int)
        or not 1 <= batch_size <= GPU_SMOKE_MAX_BATCH_SIZE
    ):
        raise RuntimeError(
            f"--gpu-smoke batch size must be between 1 and {GPU_SMOKE_MAX_BATCH_SIZE}."
        )


_TSmoke = TypeVar("_TSmoke")


def limit_gpu_smoke_samples(
    train_samples: Sequence[_TSmoke],
    eval_samples: Sequence[_TSmoke],
) -> tuple[list[_TSmoke], list[_TSmoke]]:
    """Return deterministic bounded prefixes for the explicit CUDA smoke mode."""
    return (
        list(train_samples[:GPU_SMOKE_MAX_TRAIN_SAMPLES]),
        list(eval_samples[:GPU_SMOKE_MAX_EVAL_SAMPLES]),
    )



def require_resume_experiment_mode(recorded_mode: object, gpu_smoke: bool) -> None:
    """Prevent a bounded GPU-smoke run from resuming as standard full training."""
    requested_mode = "gpu_smoke" if gpu_smoke else "standard"
    if recorded_mode != requested_mode:
        raise RuntimeError(
            "Resume experiment mode mismatch. A GPU-smoke run must be resumed "
            "with --gpu-smoke; a standard run must be resumed without it."
        )
