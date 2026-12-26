"""Content-free rejection categories for the private Rasa importer."""
from __future__ import annotations

from collections.abc import MutableMapping


def record_rejection(rejected: MutableMapping[str, int], error: BaseException) -> None:
    """Increment a stable category without retaining exception or transcript text."""
    if isinstance(error, OSError):
        category = "audio_io_error"
    elif isinstance(error, TypeError):
        category = "invalid_sample_type"
    elif isinstance(error, ValueError):
        category = "invalid_sample"
    else:
        category = "sample_processing_error"
    rejected[category] = rejected.get(category, 0) + 1
