"""CHITRA Hindi-only TTS contracts and local inference utilities."""

from .contracts import (
    DEFAULT_VOICE_ASSET_ID, SUPPORTED_LANGUAGES, VoiceAudio, VoiceBackend,
    VoiceRequest, VoiceStatus, VoiceUnavailableError,
)
from .kit import VoiceKit
from .prosody import (
    SUPPORTED_EMOTIONS, PauseEvent, ProsodyPlan, ProsodySegment,
    ProsodySettings, plan_prosody,
)
from .inference import (
    AsyncStreamingLocalInferenceProvider, InferenceAudioChunk, InferenceCapabilities,
    InferenceEngine, InferenceMetrics, InferenceMode, InferenceRequest,
    InferenceResult, InferenceStatus, LocalInferenceProvider, LocalRuntimeInfo,
    StreamingLocalInferenceProvider, VoiceAudioChunk,
)

__all__ = [
    "DEFAULT_VOICE_ASSET_ID", "SUPPORTED_LANGUAGES", "SUPPORTED_EMOTIONS",
    "VoiceAudio", "VoiceBackend", "VoiceRequest", "VoiceStatus",
    "VoiceUnavailableError", "VoiceKit",
    "PauseEvent", "ProsodyPlan", "ProsodySegment", "ProsodySettings", "plan_prosody",
    "InferenceAudioChunk", "InferenceCapabilities", "InferenceEngine",
    "InferenceMetrics", "InferenceMode", "InferenceRequest", "InferenceResult",
    "InferenceStatus", "LocalInferenceProvider", "LocalRuntimeInfo",
    "StreamingLocalInferenceProvider", "AsyncStreamingLocalInferenceProvider",
    "VoiceAudioChunk",
]
