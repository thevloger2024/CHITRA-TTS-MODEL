"""Stable Hindi-only contracts for local CHITRA TTS providers."""
from __future__ import annotations
from dataclasses import dataclass, field

from .prosody import ProsodySettings
from typing import Protocol, runtime_checkable

from .prosody import ProsodySettings

DEFAULT_VOICE_ASSET_ID = "ASSET-007"
SUPPORTED_LANGUAGES = frozenset({"auto", "hi-IN"})
SUPPORTED_LANGUAGES = frozenset({"hi-IN"})


@dataclass(frozen=True, slots=True)
class VoiceRequest:
    """Unprepared owner text entering CHITRA's Hindi-only frontend."""
    text: str
    language: str = "hi-IN"
    rate: float = 1.0
    pitch: float = 1.0
    output_format: str = "wav"
    prosody: ProsodySettings = field(default_factory=ProsodySettings)


@dataclass(frozen=True, slots=True)
class PreparedHindiRequest:
    """Normalized Hindi and word-level phone sequence passed to a model backend."""
    text: str
    phoneme_words: tuple[str, ...]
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
    def synthesize(self, request: PreparedHindiRequest) -> VoiceAudio: ...
    def stop(self) -> None: ...
    def close(self) -> None: ...
