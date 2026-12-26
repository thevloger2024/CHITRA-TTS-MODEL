"""Fail-closed Hindi-only facade over an injected local voice provider."""
from __future__ import annotations

import math
from dataclasses import replace

from .contracts import (
    DEFAULT_VOICE_ASSET_ID, SUPPORTED_LANGUAGES, PreparedHindiRequest,
    VoiceAudio, VoiceBackend, VoiceRequest, VoiceStatus, VoiceUnavailableError,
)
from .prosody import ProsodyPlan, ProsodySettings, plan_prosody
from .language import LanguageFrontend
from .language import FrontendResult, HindiOnlyFrontend


class VoiceKit:
    """Validate Hindi text and pass normalized Hindi plus G2P to the backend."""

    def __init__(self, backend: VoiceBackend | None = None, *,
                 voice_asset_id: str = DEFAULT_VOICE_ASSET_ID,
                 max_text_chars: int = 12_000,
                 max_audio_bytes: int = 20 * 1024 * 1024) -> None:
        if not isinstance(voice_asset_id, str) or not voice_asset_id.strip():
            raise ValueError("voice_asset_id must be a non-empty string")
        if max_text_chars <= 0 or max_audio_bytes <= 0:
            raise ValueError("size limits must be positive")
        self._backend = backend
        self._frontend = LanguageFrontend()
        self.voice_asset_id = voice_asset_id
        self.max_text_chars = max_text_chars
        self.max_audio_bytes = max_audio_bytes
        self._hindi_frontend = HindiOnlyFrontend()

    def status(self) -> VoiceStatus:
        if self._backend is None:
            return VoiceStatus(False, self.voice_asset_id, False, False,
                               "No local voice synthesis backend is installed.")
        status = self._backend.status()
        if status.voice_asset_id != self.voice_asset_id:
            return VoiceStatus(False, status.voice_asset_id, status.offline_only, status.rights_verified,
                               "Provider voice identity does not match the selected voice.")
        if not status.offline_only:
            return VoiceStatus(False, status.voice_asset_id, False, status.rights_verified,
                               "Provider is not verified for offline-only operation.")
        if not status.rights_verified:
            return VoiceStatus(False, status.voice_asset_id, True, False,
                               "Speaker identity and permission for this voice use are not verified.")
        return status

    def prepare_hindi_text(self, text: str) -> FrontendResult:
        """Run the same Hindi-only front end used before every synthesis request."""
        if not isinstance(text, str) or len(text) > self.max_text_chars:
            raise ValueError("Hindi text is empty, invalid or exceeds the configured limit.")
        result = self._hindi_frontend.process(text, "hi-IN")
        if not result.phonemes.complete:
            unknown = ", ".join(result.phonemes.unsupported_tokens)
            raise ValueError("हिन्दी उच्चारण तैयार नहीं हुआ: " + unknown)
        return result

    def plan_prosody(self, request: VoiceRequest) -> ProsodyPlan:
        """Plan Hindi pause/intonation/emotion metadata; does not synthesize audio."""
        prepared = self._validate(request)
        return plan_prosody(prepared, rate=request.rate, pitch=request.pitch,
        """Validate and plan prosody metadata; this method does not generate audio."""
        self._validate(request)
        return plan_prosody(request.text, rate=request.rate, pitch=request.pitch,
                             settings=request.prosody)

    def synthesize(self, request: VoiceRequest) -> VoiceAudio:
        prepared_text = self._validate(request)
        request = replace(request, text=prepared_text, language="hi-IN")
        s = self.status()
        if not s.ready:
            raise VoiceUnavailableError(s.message or "Selected voice is unavailable.")
        self._validate(request)
        prepared = self.prepare_hindi_text(request.text)
        model_request = PreparedHindiRequest(
            text=prepared.normalized.normalized_text,
            phoneme_words=tuple(word.ipa for word in prepared.phonemes.words),
            language="hi-IN",
            rate=request.rate,
            pitch=request.pitch,
            output_format=request.output_format,
        )
        status = self.status()
        if not status.ready:
            raise VoiceUnavailableError(status.message or "Selected voice is unavailable.")
        assert self._backend is not None
        audio = self._backend.synthesize(model_request)
        if not isinstance(audio, VoiceAudio) or not isinstance(audio.data, bytes) or not audio.data:
            raise VoiceUnavailableError("Provider returned empty or invalid audio.")
        if len(audio.data) > self.max_audio_bytes:
            raise VoiceUnavailableError("Provider audio output exceeds the size limit.")
        if audio.mime_type != "audio/wav":
            raise VoiceUnavailableError("Provider returned an unsupported audio format.")
        if not 8_000 <= audio.sample_rate_hz <= 48_000 or audio.channels not in (1, 2):
            raise VoiceUnavailableError("Provider returned invalid audio metadata.")
        return audio

    def stop(self) -> None:
        if self._backend is not None:
            self._backend.stop()

    def close(self) -> None:
        if self._backend is not None:
            self._backend.close()

    def _validate(self, request: VoiceRequest) -> str:
        if not isinstance(request, VoiceRequest):
            raise TypeError("request must be a VoiceRequest")
        if not isinstance(request.text, str) or not request.text.strip():
            raise ValueError("हिन्दी पाठ खाली नहीं हो सकता।")
        if len(request.text) > self.max_text_chars:
            raise ValueError("text exceeds the configured character limit")
        if request.language not in SUPPORTED_LANGUAGES:
            raise ValueError("CHITRA केवल hi-IN हिन्दी इनपुट स्वीकार करता है।")
        if request.output_format != "wav":
            raise ValueError("version 1 supports WAV output only")
        if not math.isfinite(request.rate) or not 0.6 <= request.rate <= 1.6:
            raise ValueError("rate must be finite and between 0.6 and 1.6")
        if not math.isfinite(request.pitch) or not 0.7 <= request.pitch <= 1.4:
            raise ValueError("pitch must be finite and between 0.7 and 1.4")
        if not isinstance(request.prosody, ProsodySettings):
            raise TypeError("prosody must be a ProsodySettings instance")
        prepared = self._frontend.process(request.text, request.language)
        if prepared.phonemes.unsupported_tokens:
            tokens = ", ".join(prepared.phonemes.unsupported_tokens[:8])
            raise ValueError(
                "CHITRA accepts Hindi in Devanagari only; unsupported Latin tokens: " + tokens
            )
        return prepared.normalized.normalized_text
