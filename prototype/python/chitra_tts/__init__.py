"""CHITRA Hindi-only TTS contracts and local inference utilities."""

from .contracts import (
    DEFAULT_VOICE_ASSET_ID, SUPPORTED_LANGUAGES, VoiceAudio, VoiceBackend,
    VoiceRequest, VoiceStatus, VoiceUnavailableError,
"""CHITRA Hindi-only TTS contracts and local utilities; no backend is bundled."""

from .contracts import (
    DEFAULT_VOICE_ASSET_ID, SUPPORTED_LANGUAGES, VoiceAudio, VoiceBackend,
    VoiceRequest, VoiceStatus, VoiceUnavailableError,
    DEFAULT_VOICE_ASSET_ID,
    SUPPORTED_LANGUAGES,
    PreparedHindiRequest,
    VoiceAudio,
    VoiceBackend,
    VoiceRequest,
    VoiceStatus,
    VoiceUnavailableError,
)
from .kit import VoiceKit
from .prosody import (
    SUPPORTED_EMOTIONS, PauseEvent, ProsodyPlan, ProsodySegment,
    ProsodySettings, plan_prosody,
)
from .inference import (
    AsyncStreamingLocalInferenceProvider, InferenceAudioChunk,
    InferenceEngine, InferenceMetrics, InferenceMode, InferenceRequest,
    InferenceResult, InferenceStatus, LocalInferenceProvider, LocalRuntimeInfo,
    StreamingLocalInferenceProvider, VoiceAudioChunk,
)

__all__ = [
    "DEFAULT_VOICE_ASSET_ID", "SUPPORTED_LANGUAGES", "SUPPORTED_EMOTIONS",
    "VoiceAudio", "VoiceBackend", "VoiceRequest", "VoiceStatus",
    "VoiceUnavailableError", "VoiceKit",
    "PauseEvent", "ProsodyPlan", "ProsodySegment", "ProsodySettings", "plan_prosody",
    "InferenceAudioChunk", "InferenceEngine",
    "InferenceMetrics", "InferenceMode", "InferenceRequest", "InferenceResult",
    "InferenceStatus", "LocalInferenceProvider", "LocalRuntimeInfo",
    "StreamingLocalInferenceProvider", "AsyncStreamingLocalInferenceProvider",
    "VoiceAudioChunk",

__all__ = [
    "DEFAULT_VOICE_ASSET_ID", "SUPPORTED_LANGUAGES", "SUPPORTED_EMOTIONS",
    "PauseEvent", "ProsodyPlan", "ProsodySegment", "ProsodySettings",
    "VoiceAudio", "VoiceBackend", "VoiceKit", "VoiceRequest", "VoiceStatus",
    "VoiceUnavailableError", "plan_prosody",
    "DEFAULT_VOICE_ASSET_ID",
    "SUPPORTED_LANGUAGES",
    "PreparedHindiRequest",
    "VoiceAudio",
    "VoiceBackend",
    "VoiceKit",
    "VoiceRequest",
    "VoiceStatus",
    "VoiceUnavailableError",
]
