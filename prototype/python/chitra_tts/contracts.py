"""Stable, dependency-free contracts for pluggable AI voice providers."""
from __future__ import annotations
from dataclasses import dataclass, field

from .prosody import ProsodySettings
from typing import Protocol, runtime_checkable

DEFAULT_VOICE_ASSET_ID = "ASSET-007"
SUPPORTED_LANGUAGES = frozenset({"auto", "hi-IN"})

@dataclass(frozen=True, slots=True)
class VoiceRequest:
    text: str
    language: str = "hi-IN"
    rate: float = 1.0
    pitch: float = 1.0
    output_format: str = "wav"
    prosody: ProsodySettings = field(default_factory=ProsodySettings)

@dataclass(frozen=True, slots=True)
class VoiceAudio:
    data: bytes
    mime_type: str = "audio/wav"
    sample_rate_hz: int = 24_000
    channels: int = 1

@dataclass(frozen=True, slots=True)
class VoiceStatus:
    ready: bool
    voice_asset_id: str
    offline_only: bool
    rights_verified: bool
    message: str = ""

class VoiceUnavailableError(RuntimeError):
    """No permitted, ready provider can synthesize the selected voice."""

@runtime_checkable
class VoiceBackend(Protocol):
    def status(self) -> VoiceStatus: ...
    def synthesize(self, request: VoiceRequest) -> VoiceAudio: ...
    def stop(self) -> None: ...
    def close(self) -> None: ...
