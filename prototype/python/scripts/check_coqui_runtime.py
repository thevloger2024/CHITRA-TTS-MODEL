#!/usr/bin/env python3
"""Read-only compatibility probe for CHITRA's optional Coqui VITS runtime.

This checks package installation/import contracts only. It does not locate,
load, download, or execute a TTS checkpoint and never accesses user data.
"""
from __future__ import annotations

import inspect
import json
import sys
from importlib import metadata
from typing import Any

EXPECTED_TTS_VERSION = "0.22.0"
SUPPORTED_PYTHON = {(3, 10), (3, 11)}
REQUIRED_SYNTHESIZER_PARAMETERS = {
    "tts_checkpoint",
    "tts_config_path",
    "use_cuda",
}


def _public_version(value: str) -> str:
    """Strip a local build suffix, e.g. 2.2.2+cpu -> 2.2.2."""
    return value.split("+", 1)[0]


def validate_runtime_contract(
    *,
    python_version: tuple[int, int],
    tts_version: str,
    torch_version: str,
    torchaudio_version: str,
    cuda_build: bool,
    cuda_available: bool,
    synthesizer_parameters: set[str],
) -> None:
    """Validate the pinned runtime and exact adapter API without importing it."""
    if python_version not in SUPPORTED_PYTHON:
        raise RuntimeError("Coqui TTS 0.22.0 requires the isolated Python 3.10/3.11 profile.")
    if tts_version != EXPECTED_TTS_VERSION:
        raise RuntimeError(
            f"Expected TTS=={EXPECTED_TTS_VERSION}; found {tts_version!r}."
        )
    if not torch_version or _public_version(torch_version) != _public_version(torchaudio_version):
        raise RuntimeError(
            "PyTorch and TorchAudio versions must match exactly, including the public version."
        )
    if cuda_build or cuda_available:
        raise RuntimeError("This compatibility workflow requires a CPU-only PyTorch runtime.")
    missing = REQUIRED_SYNTHESIZER_PARAMETERS - synthesizer_parameters
    if missing:
        raise RuntimeError(
            "Installed Coqui Synthesizer API is missing CHITRA adapter parameters: "
            + ", ".join(sorted(missing))
        )


def inspect_runtime() -> dict[str, Any]:
    """Import the actual runtime and return a JSON-safe diagnostic snapshot."""
    if sys.version_info[:2] not in SUPPORTED_PYTHON:
        raise RuntimeError(
            "Unsupported Python version. Use a separate Python 3.10 or 3.11 environment; "
            "do not replace CHITRA's Python 3.12 contract environment."
        )

    tts_version = metadata.version("TTS")
    import torch
    import torchaudio
    from TTS.utils.synthesizer import Synthesizer

    parameters = set(inspect.signature(Synthesizer.__init__).parameters)
    cuda_build = torch.version.cuda is not None
    cuda_available = bool(torch.cuda.is_available())
    validate_runtime_contract(
        python_version=(sys.version_info.major, sys.version_info.minor),
        tts_version=tts_version,
        torch_version=str(torch.__version__),
        torchaudio_version=str(torchaudio.__version__),
        cuda_build=cuda_build,
        cuda_available=cuda_available,
        synthesizer_parameters=parameters,
    )

    return {
        "python": f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}",
        "tts": tts_version,
        "torch": str(torch.__version__),
        "torchaudio": str(torchaudio.__version__),
        "device_profile": "cpu-only",
        "cuda_build": cuda_build,
        "cuda_available": cuda_available,
        "synthesizer_import": "PASS",
        "adapter_parameters": sorted(REQUIRED_SYNTHESIZER_PARAMETERS),
        "model_loaded": False,
        "training_started": False,
    }


def main() -> int:
    try:
        report = inspect_runtime()
    except Exception as exc:  # report installation/import incompatibility verbatim, no secret inputs
        print(f"Coqui runtime compatibility check FAILED: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
