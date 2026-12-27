"""Explicitly selected local CHITRA synthesis backends."""
from .chitra_custom import ChitraCustomVitsBackend
from .coqui_vits import CoquiVitsBackend

__all__ = ["ChitraCustomVitsBackend", "CoquiVitsBackend"]
