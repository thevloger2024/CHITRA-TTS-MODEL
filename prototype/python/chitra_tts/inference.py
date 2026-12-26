"""Hindi-only, model-neutral inference orchestration.

This module provides validated text preparation, complete WAV output checks,
ordered synchronous/asynchronous PCM streaming, local model lifecycle, real
artifact-manifest verification and per-request latency metrics. It ships no
TTS checkpoint or synthesizer and never downloads models or selects fallbacks.
"""
from __future__ import annotations

import asyncio
import hashlib
import io
import math
import re
import time
import uuid
import wave
from dataclasses import dataclass, field, replace
from enum import Enum
from typing import AsyncIterator, Iterator, Protocol

from .artifact_manifest import ArtifactManifestError, verify_artifact_manifest
from .contracts import (
    SUPPORTED_LANGUAGES, VoiceAudio, VoiceBackend, VoiceRequest,
    VoiceUnavailableError,
)
from .kit import VoiceKit
from .language import LanguageFrontend
from .prosody import ProsodyPlan, ProsodySettings, plan_prosody


class InferenceMode(str, Enum):
    COMPLETE = "complete"
    LOW_LATENCY_STREAM = "low_latency_stream"


@dataclass(frozen=True, slots=True)
class InferenceRequest:
    """Hindi text and controls for one local synthesis request."""

    text: str
    language: str = "hi-IN"
    rate: float = 1.0
    pitch: float = 1.0
    output_format: str = "wav"
    mode: InferenceMode = InferenceMode.COMPLETE
    request_id: str = field(default_factory=lambda: uuid.uuid4().hex)
    prosody: ProsodySettings = field(default_factory=ProsodySettings)


@dataclass(frozen=True, slots=True)
class PreparedHindiText:
    source_text: str
    normalized_text: str
    language: str
    source_sha256: str
    normalized_sha256: str
    warnings: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class LocalRuntimeInfo:
    """Runtime claim plus the on-disk manifest location to verify independently."""

    model_id: str
    model_revision: str
    runtime_name: str
    device: str
    model_loaded: bool
    artifacts_verified: bool
    network_required: bool
    artifact_manifest_sha256: str
    artifact_root: str
    artifact_manifest_path: str

    @property
    def verified_local(self) -> bool:
        required = (
            self.model_id, self.model_revision, self.runtime_name, self.device,
            self.artifact_root, self.artifact_manifest_path,
        )
        return (
            all(isinstance(value, str) and bool(value.strip()) for value in required)
            and self.model_loaded is True
            and self.artifacts_verified is True
            and self.network_required is False
            and isinstance(self.artifact_manifest_sha256, str)
            and re.fullmatch(r"[0-9a-fA-F]{64}", self.artifact_manifest_sha256) is not None
        )


@dataclass(frozen=True, slots=True)
class VoiceAudioChunk:
    """One signed 16-bit little-endian PCM chunk, not a standalone WAV."""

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


class AsyncStreamingLocalInferenceProvider(ManagedLocalInferenceProvider, Protocol):
    def astream(self, request: VoiceRequest) -> AsyncIterator[VoiceAudioChunk]: ...


@dataclass(frozen=True, slots=True)
class InferenceStatus:
    ready: bool
    message: str
    runtime: LocalRuntimeInfo | None = None
    supports_streaming: bool = False
    supports_async_streaming: bool = False


@dataclass(frozen=True, slots=True)
class InferenceMetrics:
    synthesis_ms: float
    audio_duration_ms: float
    real_time_factor: float
    first_audio_ms: float | None = None


@dataclass(frozen=True, slots=True)
class InferenceResult:
    request_id: str
    audio: VoiceAudio
    metrics: InferenceMetrics
    runtime: LocalRuntimeInfo
    prepared_text: PreparedHindiText
    prosody_plan: ProsodyPlan


@dataclass(frozen=True, slots=True)
class InferenceAudioChunk:
    request_id: str
    sequence_index: int
    pcm_s16le: bytes
    sample_rate_hz: int
    channels: int
    elapsed_ms: float


class InferenceEngine:
    """Use only an explicitly injected, rights-approved local Hindi backend.

    Call load() before generate()/stream()/astream(). The local artifact manifest
    is verified by this layer before model loading; no download or fallback exists.
    """

    def __init__(
        self,
        backend: VoiceBackend | None = None,
        *,
        voice_asset_id: str = "ASSET-007",
        max_chunk_bytes: int = 256 * 1024,
    ) -> None:
        if not isinstance(voice_asset_id, str) or not voice_asset_id.strip():
            raise ValueError("voice_asset_id must be a non-empty string")
        if isinstance(max_chunk_bytes, bool) or not isinstance(max_chunk_bytes, int) or max_chunk_bytes <= 0:
            raise ValueError("max_chunk_bytes must be a positive integer")
        self._backend = backend
        self._voice = VoiceKit(backend, voice_asset_id=voice_asset_id)
        self._max_chunk_bytes = max_chunk_bytes
        self._verified_runtime: LocalRuntimeInfo | None = None
        self._frontend = LanguageFrontend()

    def status(self) -> InferenceStatus:
        voice_status = self._voice.status()
        if not voice_status.ready:
            return InferenceStatus(False, voice_status.message or "Selected voice is unavailable.")
        runtime = self._verified_runtime
        if runtime is None or not runtime.verified_local:
            return InferenceStatus(
                False,
                "Local model is not ready: call load() after installing an approved offline model and manifest.",
            )
        assert self._backend is not None
        return InferenceStatus(
            True,
            "Local model loaded; manifest SHA-256 verified; network is not required.",
            runtime=runtime,
            supports_streaming=callable(getattr(self._backend, "stream", None)),
            supports_async_streaming=callable(getattr(self._backend, "astream", None)),
        )

    def load(self) -> LocalRuntimeInfo:
        """Verify every listed local model file, then load the injected model."""

        voice_status = self._voice.status()
        if not voice_status.ready:
            raise VoiceUnavailableError(voice_status.message or "Selected voice is unavailable.")
        if self._backend is None:
            raise VoiceUnavailableError("No local model backend is installed.")

        reader = getattr(self._backend, "runtime_info", None)
        if not callable(reader):
            raise VoiceUnavailableError("Local backend did not provide runtime_info().")
        before = reader()
        if not isinstance(before, LocalRuntimeInfo):
            raise VoiceUnavailableError("Local backend returned an invalid runtime descriptor.")
        if before.network_required is not False:
            raise VoiceUnavailableError("Local backend declares a network requirement.")
        if not all((before.model_id.strip(), before.model_revision.strip(),
                    before.runtime_name.strip(), before.device.strip())):
            raise VoiceUnavailableError("Runtime model ID, revision, runtime and device are required.")

        try:
            manifest = verify_artifact_manifest(
                before.artifact_root, before.artifact_manifest_path
            )
        except (ArtifactManifestError, OSError) as exc:
            raise VoiceUnavailableError(f"Local model artifacts failed verification: {exc}") from exc
        if manifest.model_id != before.model_id or manifest.revision != before.model_revision:
            raise VoiceUnavailableError("Local artifact manifest model ID/revision does not match the runtime.")
        if before.artifact_manifest_sha256 and (
            before.artifact_manifest_sha256.lower() != manifest.manifest_sha256
        ):
            raise VoiceUnavailableError("Local artifact manifest SHA-256 does not match runtime attestation.")

        loader = getattr(self._backend, "load", None)
        loaded = loader() if callable(loader) else before
        if not isinstance(loaded, LocalRuntimeInfo) or loaded.model_loaded is not True:
            raise VoiceUnavailableError("Local backend did not report a loaded model.")
        if loaded.network_required is not False:
            raise VoiceUnavailableError("Loaded model requires a network connection.")
        if (
            loaded.model_id != before.model_id
            or loaded.model_revision != before.model_revision
            or loaded.artifact_root != before.artifact_root
            or loaded.artifact_manifest_path != before.artifact_manifest_path
        ):
            raise VoiceUnavailableError("Loaded runtime does not match the manifest that was verified.")

        self._verified_runtime = replace(
            loaded,
            artifacts_verified=True,
            artifact_manifest_sha256=manifest.manifest_sha256,
        )
        return self._verified_runtime

    def unload(self) -> None:
        """Release model resources and clear the verified-ready state."""
        if self._backend is None:
            self._verified_runtime = None
            return
        unloader = getattr(self._backend, "unload", None)
        try:
            if callable(unloader):
                unloader()
            else:
                self._voice.close()
        finally:
            self._verified_runtime = None

    def generate(self, request: InferenceRequest) -> InferenceResult:
        """Generate one validated PCM-16 WAV from complete Hindi text."""
        self._validate_request(request)
        if request.mode is not InferenceMode.COMPLETE:
            raise ValueError("Use stream() or astream() for LOW_LATENCY_STREAM requests.")
        runtime = self._require_ready()
        prepared = self._prepare_hindi_text(request)
        prosody = plan_prosody(
            prepared.normalized_text, rate=request.rate, pitch=request.pitch,
            settings=request.prosody,
        )
        voice_request = VoiceRequest(
            prepared.normalized_text,
            language=prepared.language,
            rate=request.rate,
            pitch=request.pitch,
            output_format=request.output_format,
            prosody=request.prosody,
        )
        started = time.perf_counter()
        audio = self._voice.synthesize(voice_request)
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
            prepared_text=prepared,
            prosody_plan=prosody,
        )

    def stream(self, request: InferenceRequest) -> Iterator[InferenceAudioChunk]:
        """Yield ordered PCM chunks with first-audio timing and backpressure.

        There is no full-WAV fallback. If any chunk fails validation or the caller
        stops iteration, stop() is forwarded to the local provider.
        """
        self._validate_request(request)
        if request.mode is not InferenceMode.LOW_LATENCY_STREAM:
            raise ValueError("stream() requires mode=LOW_LATENCY_STREAM.")
        self._require_ready()
        prepared = self._prepare_hindi_text(request)
        voice_request = VoiceRequest(
            prepared.normalized_text, language=prepared.language, rate=request.rate,
            pitch=request.pitch, output_format="wav", prosody=request.prosody,
        )
        if self._backend is None or not callable(getattr(self._backend, "stream", None)):
            raise VoiceUnavailableError("No synchronous streaming method is installed; no WAV fallback was attempted.")

        started = time.perf_counter()
        expected_format: tuple[int, int] | None = None
        expected_sequence = 0
        emitted = 0
        try:
            for chunk in self._backend.stream(voice_request):
                _validate_pcm_chunk(chunk, self._max_chunk_bytes)
                if chunk.sequence_index != expected_sequence:
                    raise VoiceUnavailableError(
                        f"Out-of-order PCM chunk: expected {expected_sequence}, got {chunk.sequence_index}."
                    )
                audio_format = (chunk.sample_rate_hz, chunk.channels)
                if expected_format is None:
                    expected_format = audio_format
                elif audio_format != expected_format:
                    raise VoiceUnavailableError("Audio format changed in the middle of the stream.")
                yield InferenceAudioChunk(
                    request_id=request.request_id,
                    sequence_index=chunk.sequence_index,
                    pcm_s16le=chunk.pcm_s16le,
                    sample_rate_hz=chunk.sample_rate_hz,
                    channels=chunk.channels,
                    elapsed_ms=(time.perf_counter() - started) * 1000.0,
                )
                expected_sequence += 1
                emitted += 1
        except GeneratorExit:
            self.stop()
            raise
        except Exception:
            self.stop()
            raise
        if emitted == 0:
            self.stop()
            raise VoiceUnavailableError("Streaming backend ended without producing audio.")

    async def astream(self, request: InferenceRequest) -> AsyncIterator[InferenceAudioChunk]:
        """Async PCM streaming for event-loop playback without blocking the caller.

        First chunk elapsed_ms is time-to-first-audio. Cancellation and any stream
        error stop the local provider; no synchronous or complete-audio fallback
        is attempted.
        """
        self._validate_request(request)
        if request.mode is not InferenceMode.LOW_LATENCY_STREAM:
            raise ValueError("astream() requires mode=LOW_LATENCY_STREAM.")
        self._require_ready()
        prepared = self._prepare_hindi_text(request)
        voice_request = VoiceRequest(
            prepared.normalized_text, language=prepared.language, rate=request.rate,
            pitch=request.pitch, output_format="wav", prosody=request.prosody,
        )
        if self._backend is None or not callable(getattr(self._backend, "astream", None)):
            raise VoiceUnavailableError("No asynchronous streaming method is installed; no fallback was attempted.")

        started = time.perf_counter()
        expected_format: tuple[int, int] | None = None
        expected_sequence = 0
        emitted = 0
        try:
            async for chunk in self._backend.astream(voice_request):
                _validate_pcm_chunk(chunk, self._max_chunk_bytes)
                if chunk.sequence_index != expected_sequence:
                    raise VoiceUnavailableError(
                        f"Out-of-order async PCM chunk: expected {expected_sequence}, got {chunk.sequence_index}."
                    )
                audio_format = (chunk.sample_rate_hz, chunk.channels)
                if expected_format is None:
                    expected_format = audio_format
                elif audio_format != expected_format:
                    raise VoiceUnavailableError("Audio format changed in the middle of the async stream.")
                yield InferenceAudioChunk(
                    request_id=request.request_id,
                    sequence_index=chunk.sequence_index,
                    pcm_s16le=chunk.pcm_s16le,
                    sample_rate_hz=chunk.sample_rate_hz,
                    channels=chunk.channels,
                    elapsed_ms=(time.perf_counter() - started) * 1000.0,
                )
                expected_sequence += 1
                emitted += 1
        except (GeneratorExit, asyncio.CancelledError):
            self.stop()
            raise
        except Exception:
            self.stop()
            raise
        if emitted == 0:
            self.stop()
            raise VoiceUnavailableError("Async streaming backend ended without producing audio.")

    def stop(self) -> None:
        self._voice.stop()

    def close(self) -> None:
        self._voice.close()
        self._verified_runtime = None

    def plan_prosody(self, request: InferenceRequest) -> ProsodyPlan:
        """Return Hindi prosody metadata without generating or playing audio."""
        self._validate_request(request)
        prepared = self._prepare_hindi_text(request)
        return plan_prosody(
            prepared.normalized_text, rate=request.rate, pitch=request.pitch,
            settings=request.prosody,
        )

    def _require_ready(self) -> LocalRuntimeInfo:
        status = self.status()
        if not status.ready or status.runtime is None:
            raise VoiceUnavailableError(status.message)
        return status.runtime

    def _prepare_hindi_text(self, request: InferenceRequest) -> PreparedHindiText:
        result = self._frontend.process(request.text, request.language)
        unsupported = result.phonemes.unsupported_tokens
        if unsupported:
            preview = ", ".join(unsupported[:8])
            raise ValueError(
                "Hindi-only CHITRA does not accept Latin/Romanized tokens; convert them to Devanagari first: "
                + preview
            )
        normalized = result.normalized.normalized_text
        return PreparedHindiText(
            source_text=request.text,
            normalized_text=normalized,
            language="hi-IN",
            source_sha256=hashlib.sha256(request.text.encode("utf-8")).hexdigest(),
            normalized_sha256=hashlib.sha256(normalized.encode("utf-8")).hexdigest(),
            warnings=result.warnings,
        )

    @staticmethod
    def _validate_request(request: InferenceRequest) -> None:
        if not isinstance(request, InferenceRequest):
            raise TypeError("request must be an InferenceRequest")
        if not isinstance(request.text, str) or not request.text.strip():
            raise ValueError("text must not be empty")
        if len(request.text) > 12_000:
            raise ValueError("text exceeds the configured 12000-character limit")
        if not isinstance(request.language, str) or request.language not in SUPPORTED_LANGUAGES:
            raise ValueError("CHITRA currently supports Hindi (hi-IN) only")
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
        if not isinstance(request.prosody, ProsodySettings):
            raise TypeError("prosody must be a ProsodySettings instance")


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
    """Validate complete uncompressed PCM-16 WAV framing before returning it."""
    if not isinstance(audio, VoiceAudio) or not isinstance(audio.data, bytes) or not audio.data:
        raise VoiceUnavailableError("Backend returned empty or invalid audio.")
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
