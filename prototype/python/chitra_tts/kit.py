"""Fail-closed Hindi-only facade over an injected local voice provider."""
from __future__ import annotations

import math
from dataclasses import replace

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
from .language import FrontendResult, HindiOnlyFrontend, LanguageFrontend
from .prosody import ProsodyPlan, ProsodySettings, plan_prosody


class VoiceKit:
    """Validate Hindi and pass prepared text to an explicitly injected provider."""

    def __init__(
        self,
        backend: VoiceBackend | None = None,
        *,
        voice_asset_id: str = DEFAULT_VOICE_ASSET_ID,
        max_text_chars: int = 12_000,
        max_audio_bytes: int = 20 * 1024 * 1024,
    ) -> None:
        if not isinstance(voice_asset_id, str) or not voice_asset_id.strip():
            raise ValueError("voice_asset_id must be a non-empty string")
        if (
            isinstance(max_text_chars, bool)
            or not isinstance(max_text_chars, int)
            or max_text_chars <= 0
            or isinstance(max_audio_bytes, bool)
            or not isinstance(max_audio_bytes, int)
            or max_audio_bytes <= 0
        ):
            raise ValueError("size limits must be positive integers")
        self._backend = backend
        self._frontend = LanguageFrontend()
        self._hindi_frontend = HindiOnlyFrontend()
        self.voice_asset_id = voice_asset_id
        self.max_text_chars = max_text_chars
        self.max_audio_bytes = max_audio_bytes

    def status(self) -> VoiceStatus:
        if self._backend is None:
            return VoiceStatus(
                False, self.voice_asset_id, False, False,
                "No local voice synthesis backend is installed.",
            )
        status = self._backend.status()
        if status.voice_asset_id != self.voice_asset_id:
            return VoiceStatus(
                False, status.voice_asset_id, status.offline_only,
                status.rights_verified,
                "Provider voice identity does not match the selected voice.",
            )
        if not status.offline_only:
            return VoiceStatus(
                False, status.voice_asset_id, False, status.rights_verified,
                "Provider is not verified for offline-only operation.",
            )
        if not status.rights_verified:
            return VoiceStatus(
                False, status.voice_asset_id, True, False,
                "Speaker identity and permission for this voice use are not verified.",
            )
        return status

    def prepare_hindi_text(self, text: str) -> FrontendResult:
        """Return normalized Hindi and pronunciation metadata; does not synthesize."""
        if not isinstance(text, str) or not text.strip():
            raise ValueError("हिन्दी पाठ खाली नहीं हो सकता।")
        if len(text) > self.max_text_chars:
            raise ValueError("पाठ निर्धारित अक्षर सीमा से बड़ा है।")
        result = self._hindi_frontend.process(text, "hi-IN")
        if not result.phonemes.complete:
            unknown = ", ".join(result.phonemes.unsupported_tokens[:8])
            raise ValueError("हिन्दी उच्चारण तैयार नहीं हुआ: " + unknown)
        return result

    def plan_prosody(self, request: VoiceRequest) -> ProsodyPlan:
        """Plan pause/intonation/emotion metadata; this method creates no audio."""
        normalized_text = self._validate(request)
        return plan_prosody(
            normalized_text,
            rate=request.rate,
            pitch=request.pitch,
            settings=request.prosody,
        )

    def synthesize(self, request: VoiceRequest) -> VoiceAudio:
        normalized_text = self._validate(request)
        status = self.status()
        if not status.ready:
            raise VoiceUnavailableError(status.message or "Selected voice is unavailable.")
        prepared = self.prepare_hindi_text(normalized_text)
        model_request = PreparedHindiRequest(
            text=prepared.normalized.normalized_text,
            phoneme_words=tuple(word.ipa for word in prepared.phonemes.words),
            language="hi-IN",
            rate=request.rate,
            pitch=request.pitch,
            output_format=request.output_format,
            prosody=request.prosody,
        )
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
            raise ValueError("पाठ निर्धारित अक्षर सीमा से बड़ा है।")
        if not isinstance(request.language, str) or request.language not in SUPPORTED_LANGUAGES:
            raise ValueError("CHITRA केवल hi-IN हिन्दी इनपुट स्वीकार करता है।")
        if request.output_format != "wav":
            raise ValueError("वर्तमान संस्करण केवल WAV output स्वीकार करता है।")
        if (
            isinstance(request.rate, bool)
            or not isinstance(request.rate, (int, float))
            or not math.isfinite(request.rate)
            or not 0.6 <= request.rate <= 1.6
        ):
            raise ValueError("rate must be finite and between 0.6 and 1.6")
        if (
            isinstance(request.pitch, bool)
            or not isinstance(request.pitch, (int, float))
            or not math.isfinite(request.pitch)
            or not 0.7 <= request.pitch <= 1.4
        ):
            raise ValueError("pitch must be finite and between 0.7 and 1.4")
        if not isinstance(request.prosody, ProsodySettings):
            raise TypeError("prosody must be a ProsodySettings instance")
        return self.prepare_hindi_text(request.text).normalized.normalized_text
