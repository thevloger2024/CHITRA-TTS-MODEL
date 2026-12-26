"""Compatibility guard for the pinned Coqui TTS 0.22.0 training recipe."""
from __future__ import annotations

from collections.abc import Sequence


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
