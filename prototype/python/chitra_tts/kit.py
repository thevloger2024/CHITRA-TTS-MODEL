"""Fail-closed Hindi-only facade over an injected local voice provider."""
from __future__ import annotations

import math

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
from .language import FrontendResult, HindiOnlyFrontend
from .prosody import ProsodyPlan, ProsodySettings, plan_prosody


class VoiceKit:
    """Validate Hindi text, prepare it locally, and never select a fallback voice."""
    """Validate Hindi text and pass normalized Hindi to an injected backend."""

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
        if isinstance(max_text_chars, bool) or not isinstance(max_text_chars, int) or max_text_chars <= 0:
            raise ValueError("max_text_chars must be a positive integer")
        if isinstance(max_audio_bytes, bool) or not isinstance(max_audio_bytes, int) or max_audio_bytes <= 0:
            raise ValueError("max_audio_bytes must be a positive integer")

        self._backend = backend
        self._backend = backend
        self._frontend = HindiOnlyFrontend()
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
                False, status.voice_asset_id, status.offline_only, status.rights_verified,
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
        """Run the Hindi-only frontend used before every synthesis request."""
        if not isinstance(text, str) or not text.strip() or len(text) > self.max_text_chars:
            raise ValueError("Hindi text is empty, invalid or exceeds the configured limit.")
        result = self._hindi_frontend.process(text, "hi-IN")
        """Run the same strict Hindi frontend used before every synthesis request."""
        if not isinstance(text, str) or not text.strip():
            raise ValueError("हिन्दी पाठ खाली नहीं हो सकता।")
        if len(text) > self.max_text_chars:
            raise ValueError("text exceeds the configured character limit")
        result = self._frontend.process(text, "hi-IN")
        if result.phonemes.unsupported_tokens:
            tokens = ", ".join(result.phonemes.unsupported_tokens[:8])
            raise ValueError("Hindi-only CHITRA केवल देवनागरी हिन्दी स्वीकार करता है: " + tokens)
        if not result.phonemes.complete:
            raise ValueError("हिन्दी उच्चारण तैयार नहीं हुआ।")
        return result

    def plan_prosody(self, request: VoiceRequest) -> ProsodyPlan:
        """Plan pause/intonation/emotion metadata; this does not synthesize audio."""
        """Plan pause, intonation and delivery metadata without generating audio."""
        self._validate(request)
        prepared = self.prepare_hindi_text(request.text)
        return plan_prosody(
            prepared.normalized.normalized_text,
            rate=request.rate,
            pitch=request.pitch,
            settings=request.prosody,
        )

    def synthesize(self, request: VoiceRequest) -> VoiceAudio:
    def prepare_request(self, request: VoiceRequest) -> tuple[FrontendResult, PreparedHindiRequest]:
        """Validate and prepare text exactly once for any local backend operation."""
        self._validate(request)
        frontend = self.prepare_hindi_text(request.text)
        model_request = PreparedHindiRequest(
            text=frontend.normalized.normalized_text,
            phoneme_words=tuple(word.ipa for word in frontend.phonemes.words),
            language="hi-IN",
            rate=request.rate,
            pitch=request.pitch,
            output_format=request.output_format,
            prosody=request.prosody,
        )
            output_format="wav",
            prosody=request.prosody,
        )
        return frontend, model_request

    def synthesize(self, request: VoiceRequest) -> VoiceAudio:
        """Prepare Hindi once, then pass only the stable model request to the provider."""
        _, model_request = self.prepare_request(request)
        return self._synthesize_prepared(model_request)

    def _synthesize_prepared(self, model_request: PreparedHindiRequest) -> VoiceAudio:
        """Synthesize a request produced by prepare_request without re-running G2P."""
        if not isinstance(model_request, PreparedHindiRequest):
            raise TypeError("model_request must be a PreparedHindiRequest")
        if (
            not isinstance(model_request.text, str)
            or not model_request.text.strip()
            or len(model_request.text) > self.max_text_chars
            or model_request.language != "hi-IN"
            or model_request.output_format != "wav"
            or isinstance(model_request.rate, bool)
            or not isinstance(model_request.rate, (int, float))
            or not math.isfinite(model_request.rate)
            or not 0.6 <= model_request.rate <= 1.6
            or isinstance(model_request.pitch, bool)
            or not isinstance(model_request.pitch, (int, float))
            or not math.isfinite(model_request.pitch)
            or not 0.7 <= model_request.pitch <= 1.4
            or not isinstance(model_request.prosody, ProsodySettings)
        ):
            raise ValueError("Prepared Hindi model request is invalid")
        if (
            not isinstance(model_request.phoneme_words, tuple)
            or any(not isinstance(word, str) or not word for word in model_request.phoneme_words)
        ):
            raise ValueError("Prepared Hindi phoneme metadata is invalid")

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
        if (
            isinstance(audio.sample_rate_hz, bool)
            or not isinstance(audio.sample_rate_hz, int)
            or not 8_000 <= audio.sample_rate_hz <= 48_000
            or audio.channels not in (1, 2)
        ):
            raise VoiceUnavailableError("Provider returned invalid audio metadata.")
        return audio

    def stop(self) -> None:
        if self._backend is not None:
            self._backend.stop()

    def close(self) -> None:
        if self._backend is not None:
            self._backend.close()

    def _validate(self, request: VoiceRequest) -> None:
        if not isinstance(request, VoiceRequest):
            raise TypeError("request must be a VoiceRequest")
        if not isinstance(request.text, str) or not request.text.strip():
            raise ValueError("हिन्दी पाठ खाली नहीं हो सकता।")
        if len(request.text) > self.max_text_chars:
            raise ValueError("text exceeds the configured character limit")
        if not isinstance(request.language, str) or request.language not in SUPPORTED_LANGUAGES:
            raise ValueError("CHITRA केवल hi-IN हिन्दी इनपुट स्वीकार करता है।")
        if request.output_format != "wav":
            raise ValueError("version 1 supports WAV output only")
        if isinstance(request.rate, bool) or not isinstance(request.rate, (int, float)):
            raise TypeError("rate must be a number")
        if not math.isfinite(request.rate) or not 0.6 <= request.rate <= 1.6:
            raise ValueError("rate must be finite and between 0.6 and 1.6")
        if isinstance(request.pitch, bool) or not isinstance(request.pitch, (int, float)):
            raise TypeError("pitch must be a number")
            raise ValueError("rate must be a finite number")
        if not math.isfinite(request.rate) or not 0.6 <= request.rate <= 1.6:
            raise ValueError("rate must be finite and between 0.6 and 1.6")
        if isinstance(request.pitch, bool) or not isinstance(request.pitch, (int, float)):
            raise ValueError("pitch must be a finite number")
        if not math.isfinite(request.pitch) or not 0.7 <= request.pitch <= 1.4:
            raise ValueError("pitch must be finite and between 0.7 and 1.4")
        if not isinstance(request.prosody, ProsodySettings):
            raise TypeError("prosody must be a ProsodySettings instance")
