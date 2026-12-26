"""Public exports for CHITRA's local Hindi TTS contracts and utilities.

Importing this package does not select, download, or load a speech model.
"""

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
    PreparedHindiText,
    StreamingLocalInferenceProvider,
    VoiceAudioChunk,
)

__all__ = [
    "DEFAULT_VOICE_ASSET_ID",
    "SUPPORTED_LANGUAGES",
    "SUPPORTED_EMOTIONS",
    "PreparedHindiRequest",
    "PreparedHindiText",
    "VoiceAudio",
    "VoiceAudioChunk",
    "VoiceBackend",
    "VoiceKit",
    "VoiceRequest",
    "VoiceStatus",
    "VoiceUnavailableError",
    "PauseEvent",
    "ProsodyPlan",
    "ProsodySegment",
    "ProsodySettings",
    "plan_prosody",
    "AsyncStreamingLocalInferenceProvider",
    "InferenceAudioChunk",
    "InferenceEngine",
    "InferenceMetrics",
    "InferenceMode",
    "InferenceRequest",
    "InferenceResult",
    "InferenceStatus",
    "LocalInferenceProvider",
    "LocalRuntimeInfo",
    "ManagedLocalInferenceProvider",
    "StreamingLocalInferenceProvider",
]
