"""Model-neutral CHITRA inference orchestration; no synthesis model is bundled.

Complete mode returns one validated PCM-16 WAV. Optional low-latency mode forwards
bounded, ordered raw PCM chunks from an explicitly approved local backend. This
module never selects a provider, downloads weights, or supplies a fallback voice.
"""
from __future__ import annotations

import io
import math
import re
import time
import uuid
import wave
from dataclasses import dataclass, field
from enum import Enum
from typing import Iterator, Protocol

from .contracts import SUPPORTED_LANGUAGES, VoiceAudio, VoiceBackend, VoiceRequest, VoiceUnavailableError
from .kit import VoiceKit


class InferenceMode(str, Enum):
    COMPLETE = "complete"
    LOW_LATENCY_STREAM = "low_latency_stream"


@dataclass(frozen=True, slots=True)
class InferenceRequest:
    text: str
    language: str = "auto"
    rate: float = 1.0
    pitch: float = 1.0
    output_format: str = "wav"
    mode: InferenceMode = InferenceMode.COMPLETE
    request_id: str = field(default_factory=lambda: uuid.uuid4().hex)

    def to_voice_request(self) -> VoiceRequest:
        return VoiceRequest(self.text, self.language, self.rate, self.pitch, self.output_format)


@dataclass(frozen=True, slots=True)
class LocalRuntimeInfo:
    """Attestation returned by an explicitly injected local model adapter."""
    model_id: str
    model_revision: str
    runtime_name: str
    device: str
    model_loaded: bool
    artifacts_verified: bool
    network_required: bool
    artifact_manifest_sha256: str

    @property
    def verified_local(self) -> bool:
        required = (self.model_id, self.model_revision, self.runtime_name, self.device)
        return (
            all(isinstance(v, str) and bool(v.strip()) for v in required)
            and self.model_loaded is True
            and self.artifacts_verified is True
            and self.network_required is False
            and isinstance(self.artifact_manifest_sha256, str)
            and re.fullmatch(r"[0-9a-fA-F]{64}", self.artifact_manifest_sha256) is not None
        )


@dataclass(frozen=True, slots=True)
class VoiceAudioChunk:
    """Raw signed 16-bit little-endian PCM; a chunk is not a standalone WAV."""
    sequence_index: int
    pcm_s16le: bytes
    sample_rate_hz: int = 24_000
    channels: int = 1
    encoding: str = "pcm_s16le"


class LocalInferenceProvider(VoiceBackend, Protocol):
    def runtime_info(self) -> LocalRuntimeInfo: ...


class ManagedLocalInferenceProvider(LocalInferenceProvider, Protocol):
    def load(self) -> LocalRuntimeInfo: ...
    def unload(self) -> None: ...


class StreamingLocalInferenceProvider(ManagedLocalInferenceProvider, Protocol):
    def stream(self, request: VoiceRequest) -> Iterator[VoiceAudioChunk]: ...


@dataclass(frozen=True, slots=True)
class InferenceStatus:
    ready: bool
    message: str
    runtime: LocalRuntimeInfo | None = None
    supports_streaming: bool = False


@dataclass(frozen=True, slots=True)
class InferenceMetrics:
    synthesis_ms: float
    audio_duration_ms: float
    real_time_factor: float


@dataclass(frozen=True, slots=True)
class InferenceResult:
    request_id: str
    audio: VoiceAudio
    metrics: InferenceMetrics
    runtime: LocalRuntimeInfo


@dataclass(frozen=True, slots=True)
class InferenceAudioChunk:
    request_id: str
    sequence_index: int
    pcm_s16le: bytes
    sample_rate_hz: int
    channels: int
    elapsed_ms: float


class InferenceEngine:
    """Orchestrate only an injected, rights-approved and verified local backend."""

    def __init__(
        self,
        backend: VoiceBackend | None = None,
        *,
        voice_asset_id: str = "ASSET-007",
        max_chunk_bytes: int = 256 * 1024,
    ) -> None:
        if max_chunk_bytes <= 0:
            raise ValueError("max_chunk_bytes must be positive")
        self._backend = backend
        self._voice = VoiceKit(backend, voice_asset_id=voice_asset_id)
        self._max_chunk_bytes = max_chunk_bytes

    def status(self) -> InferenceStatus:
        voice = self._voice.status()
        if not voice.ready:
            return InferenceStatus(False, voice.message or "Selected voice is unavailable.")
        runtime = self._runtime_info()
        if runtime is None:
            return InferenceStatus(False, "No local model runtime descriptor is installed.")
        if not runtime.verified_local:
            return InferenceStatus(
                False,
                "Local inference is blocked: model loaded, artifact hashes verified, and network disabled are required.",
                runtime,
            )
        return InferenceStatus(
            True, "Verified local runtime is ready.", runtime,
            supports_streaming=callable(getattr(self._backend, "stream", None)),
        )

    def load(self) -> LocalRuntimeInfo:
        """Load only the injected local model; this method never downloads weights."""
        voice = self._voice.status()
        if not voice.ready:
            raise VoiceUnavailableError(voice.message or "Selected voice is unavailable.")
        if self._backend is None:
            raise VoiceUnavailableError("No local model backend is installed.")
        loader = getattr(self._backend, "load", None)
        runtime = loader() if callable(loader) else self._runtime_info()
        if not isinstance(runtime, LocalRuntimeInfo) or not runtime.verified_local:
            raise VoiceUnavailableError(
                "Local model load did not return a loaded, checksum-verified, offline runtime."
            )
        return runtime

    def unload(self) -> None:
        """Release this provider's local resources; never select or load a replacement."""
        if self._backend is None:
            return
        unloader = getattr(self._backend, "unload", None)
        if callable(unloader):
            unloader()
        else:
            self._voice.close()

    def generate(self, request: InferenceRequest) -> InferenceResult:
        """Generate and validate one complete PCM-16 WAV utterance."""
        self._validate_request(request)
        if request.mode is not InferenceMode.COMPLETE:
            raise ValueError("Use stream() for LOW_LATENCY_STREAM requests.")
        runtime = self._require_ready()
        started = time.perf_counter()
        audio = self._voice.synthesize(request.to_voice_request())
        elapsed = time.perf_counter() - started
        duration = _validated_wav_duration(audio)
        duration_ms = duration * 1000.0
        return InferenceResult(
            request_id=request.request_id,
            audio=audio,
            metrics=InferenceMetrics(
                synthesis_ms=elapsed * 1000.0,
                audio_duration_ms=duration_ms,
                real_time_factor=elapsed / duration,
            ),
            runtime=runtime,
        )

    def stream(self, request: InferenceRequest) -> Iterator[InferenceAudioChunk]:
        """Yield ordered PCM chunks and measure time to first audio.

        Chunks already played in low-latency mode cannot be recalled. The caller
        must stop playback if any exception is raised. There is no full-WAV fallback.
        """
        self._validate_request(request)
        if request.mode is not InferenceMode.LOW_LATENCY_STREAM:
            raise ValueError("stream() requires mode=LOW_LATENCY_STREAM.")
        status = self.status()
        if not status.ready:
            raise VoiceUnavailableError(status.message)
        if not status.supports_streaming:
            raise VoiceUnavailableError(
                "The approved local backend has no streaming capability; no fallback was attempted."
            )
        assert self._backend is not None
        started = time.perf_counter()
        expected_index = 0
        expected_format: tuple[int, int] | None = None
        emitted = 0
        try:
            for chunk in self._backend.stream(request.to_voice_request()):
                _validate_pcm_chunk(chunk, self._max_chunk_bytes)
                if chunk.sequence_index != expected_index:
                    raise VoiceUnavailableError(
                        f"Out-of-order audio chunk: expected {expected_index}, got {chunk.sequence_index}."
                    )
                audio_format = (chunk.sample_rate_hz, chunk.channels)
                if expected_format is None:
                    expected_format = audio_format
                elif audio_format != expected_format:
                    raise VoiceUnavailableError("Audio format changed during the stream.")
                yield InferenceAudioChunk(
                    request_id=request.request_id,
                    sequence_index=chunk.sequence_index,
                    pcm_s16le=chunk.pcm_s16le,
                    sample_rate_hz=chunk.sample_rate_hz,
                    channels=chunk.channels,
                    elapsed_ms=(time.perf_counter() - started) * 1000.0,
                )
                expected_index += 1
                emitted += 1
        except GeneratorExit:
            self.stop()
            raise
        except Exception:
            self.stop()
            raise
        if emitted == 0:
            raise VoiceUnavailableError("The streaming backend ended without producing audio.")

    def stop(self) -> None:
        self._voice.stop()

    def close(self) -> None:
        self._voice.close()

    def _runtime_info(self) -> LocalRuntimeInfo | None:
        if self._backend is None:
            return None
        reader = getattr(self._backend, "runtime_info", None)
        if not callable(reader):
            return None
        runtime = reader()
        return runtime if isinstance(runtime, LocalRuntimeInfo) else None

    def _require_ready(self) -> LocalRuntimeInfo:
        status = self.status()
        if not status.ready or status.runtime is None:
            raise VoiceUnavailableError(status.message)
        return status.runtime

    @staticmethod
    def _validate_request(request: InferenceRequest) -> None:
        if not isinstance(request, InferenceRequest):
            raise TypeError("request must be an InferenceRequest")
        if not isinstance(request.text, str) or not request.text.strip():
            raise ValueError("text must not be empty")
        if len(request.text) > 12_000:
            raise ValueError("text exceeds the configured character limit")
        if not isinstance(request.language, str) or request.language not in SUPPORTED_LANGUAGES:
            raise ValueError(f"unsupported language tag: {request.language}")
        if request.output_format != "wav":
            raise ValueError("version 1 supports WAV output only")
        if isinstance(request.rate, bool) or not isinstance(request.rate, (int, float)):
            raise ValueError("rate must be a finite number")
        if not math.isfinite(request.rate) or not 0.6 <= request.rate <= 1.6:
            raise ValueError("rate must be finite and between 0.6 and 1.6")
        if isinstance(request.pitch, bool) or not isinstance(request.pitch, (int, float)):
            raise ValueError("pitch must be a finite number")
        if not math.isfinite(request.pitch) or not 0.7 <= request.pitch <= 1.4:
            raise ValueError("pitch must be finite and between 0.7 and 1.4")
        if not isinstance(request.request_id, str) or not request.request_id.strip():
            raise ValueError("request_id must be a non-empty string")
        if len(request.request_id) > 128:
            raise ValueError("request_id exceeds 128 characters")
        if not isinstance(request.mode, InferenceMode):
            raise ValueError("mode must be an InferenceMode value")


def _validate_pcm_chunk(chunk: VoiceAudioChunk, max_bytes: int) -> None:
    if not isinstance(chunk, VoiceAudioChunk):
        raise VoiceUnavailableError("Streaming backend returned an invalid chunk object.")
    if not isinstance(chunk.pcm_s16le, bytes) or not chunk.pcm_s16le:
        raise VoiceUnavailableError("Streaming backend returned an empty PCM chunk.")
    if len(chunk.pcm_s16le) > max_bytes:
        raise VoiceUnavailableError("Streaming PCM chunk exceeds the configured size limit.")
    if not 8_000 <= chunk.sample_rate_hz <= 48_000 or chunk.channels not in (1, 2):
        raise VoiceUnavailableError("Streaming backend returned invalid audio metadata.")
    if chunk.encoding != "pcm_s16le":
        raise VoiceUnavailableError("Streaming backend must return signed 16-bit little-endian PCM.")
    if len(chunk.pcm_s16le) % (2 * chunk.channels):
        raise VoiceUnavailableError("Streaming PCM chunk ends in a partial audio frame.")


def _validated_wav_duration(audio: VoiceAudio) -> float:
    """Validate WAV framing and metadata before a complete artifact can escape."""
    if not isinstance(audio, VoiceAudio):
        raise VoiceUnavailableError("Backend returned an invalid audio result.")
    try:
        with wave.open(io.BytesIO(audio.data), "rb") as reader:
            sample_rate = reader.getframerate()
            channels = reader.getnchannels()
            sample_width = reader.getsampwidth()
            frames = reader.getnframes()
            compression = reader.getcomptype()
            frame_data = reader.readframes(frames)
    except (wave.Error, EOFError, OSError) as exc:
        raise VoiceUnavailableError(f"Backend returned an unreadable WAV: {exc}") from exc
    if len(frame_data) != frames * channels * sample_width:
        raise VoiceUnavailableError("WAV payload is truncated or does not match its frame count.")
    if compression != "NONE" or sample_width != 2:
        raise VoiceUnavailableError("Complete audio must be uncompressed PCM-16 WAV.")
    if sample_rate != audio.sample_rate_hz or channels != audio.channels:
        raise VoiceUnavailableError("WAV header does not match provider audio metadata.")
    if frames <= 0 or sample_rate <= 0:
        raise VoiceUnavailableError("Backend returned a WAV with no audio frames.")
    return frames / sample_rate
