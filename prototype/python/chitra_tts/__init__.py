"""CHITRA Hindi-only TTS contracts, prosody and local inference utilities."""
from .contracts import (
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
    SUPPORTED_EMOTIONS,
    PauseEvent,
    ProsodyPlan,
    ProsodySegment,
    ProsodySettings,
    plan_prosody,
)
from .inference import (
    AsyncStreamingLocalInferenceProvider,
    InferenceAudioChunk,
    InferenceEngine,
    InferenceMetrics,
    InferenceMode,
    InferenceRequest,
    InferenceResult,
    InferenceStatus,
    LocalInferenceProvider,
    LocalRuntimeInfo,
    ManagedLocalInferenceProvider,
    StreamingLocalInferenceProvider,
    VoiceAudioChunk,
)

__all__ = [
    "DEFAULT_VOICE_ASSET_ID", "SUPPORTED_LANGUAGES", "PreparedHindiRequest",
    "VoiceAudio", "VoiceBackend", "VoiceRequest", "VoiceStatus",
    "VoiceUnavailableError", "VoiceKit", "SUPPORTED_EMOTIONS",
    "PauseEvent", "ProsodyPlan", "ProsodySegment", "ProsodySettings", "plan_prosody",
    "InferenceAudioChunk", "InferenceEngine", "InferenceMetrics", "InferenceMode",
    "InferenceRequest", "InferenceResult", "InferenceStatus",
    "LocalInferenceProvider", "LocalRuntimeInfo", "ManagedLocalInferenceProvider",
    "StreamingLocalInferenceProvider", "AsyncStreamingLocalInferenceProvider",
    "VoiceAudioChunk",
]
