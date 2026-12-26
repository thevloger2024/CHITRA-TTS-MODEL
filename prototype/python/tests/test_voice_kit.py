import unittest

from chitra_tts import (
    DEFAULT_VOICE_ASSET_ID, PreparedHindiRequest, VoiceAudio, VoiceKit, VoiceRequest,
    VoiceStatus, VoiceUnavailableError,
)


class FakeBackend:
    """Contract test double only; not an ASSET-007 synthesizer."""

    def __init__(self, *, voice=DEFAULT_VOICE_ASSET_ID, ready=True,
                 offline=True, rights=True, audio=b"RIFF-test"):
        self.s = VoiceStatus(ready, voice, offline, rights, "fake")
        self.audio = audio
        self.stopped = self.closed = False
        self.last_request = None

    def status(self):
        return self.s

    def synthesize(self, request):
        self.last_request = request
        return VoiceAudio(self.audio)

    def stop(self):
        self.stopped = True

    def close(self):
        self.closed = True


class VoiceKitHindiOnlyTests(unittest.TestCase):
    def test_no_backend_is_unavailable_for_valid_hindi(self):
        kit = VoiceKit()
        self.assertFalse(kit.status().ready)
        with self.assertRaises(VoiceUnavailableError):
            kit.synthesize(VoiceRequest("नमस्ते"))

    def test_approved_test_provider_receives_normalized_hindi_only_text(self):
        backend = FakeBackend()
        audio = VoiceKit(backend).synthesize(
            VoiceRequest("मेरे पास २५ किताबें हैं।")
        )
        self.assertEqual(audio.data, b"RIFF-test")
        self.assertIn("पच्चीस", backend.last_request.text)
        self.assertEqual(backend.last_request.language, "hi-IN")
        self.assertIsInstance(backend.last_request, PreparedHindiRequest)
        self.assertTrue(backend.last_request.phoneme_words)
        self.assertNotIn("२५", backend.last_request.text)

    def test_voice_kit_exposes_same_preparation_pipeline(self):
        prepared = VoiceKit().prepare_hindi_text("आज 2026-12-26 है।")
        self.assertIn("दिसंबर", prepared.normalized.normalized_text)
        self.assertTrue(prepared.phonemes.complete)

    def test_wrong_voice_is_rejected(self):
        kit = VoiceKit(FakeBackend(voice="OTHER"))
        self.assertFalse(kit.status().ready)
        with self.assertRaises(VoiceUnavailableError):
            kit.synthesize(VoiceRequest("नमस्ते"))

    def test_network_provider_is_rejected(self):
        kit = VoiceKit(FakeBackend(offline=False))
        with self.assertRaises(VoiceUnavailableError):
            kit.synthesize(VoiceRequest("नमस्ते"))

    def test_unverified_rights_are_rejected(self):
        kit = VoiceKit(FakeBackend(rights=False))
        with self.assertRaises(VoiceUnavailableError):
            kit.synthesize(VoiceRequest("नमस्ते"))

    def test_backend_not_ready_is_rejected(self):
        with self.assertRaises(VoiceUnavailableError):
            VoiceKit(FakeBackend(ready=False)).synthesize(VoiceRequest("नमस्ते"))

    def test_latin_script_and_hinglish_are_rejected_before_backend(self):
        backend = FakeBackend()
        kit = VoiceKit(backend)
        for text in ("Hello", "नमस्ते hello", "मेरा phone खो गया"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                kit.synthesize(VoiceRequest(text))
        self.assertIsNone(backend.last_request)

    def test_non_hindi_locale_is_rejected(self):
        with self.assertRaises(ValueError):
            VoiceKit(FakeBackend()).synthesize(VoiceRequest("नमस्ते", language="en-IN"))

    def test_invalid_rates_and_formats_are_rejected(self):
        for request in (
            VoiceRequest("नमस्ते", rate=3),
            VoiceRequest("नमस्ते", pitch=0.1),
            VoiceRequest("नमस्ते", output_format="mp3"),
        ):
            with self.subTest(request=request), self.assertRaises(ValueError):
                VoiceKit(FakeBackend()).synthesize(request)

    def test_size_and_audio_metadata_are_checked(self):
        with self.assertRaises(VoiceUnavailableError):
            VoiceKit(FakeBackend(audio=b"1234"), max_audio_bytes=3).synthesize(
                VoiceRequest("नमस्ते")
            )

    def test_stop_and_close_forward(self):
        backend = FakeBackend()
        kit = VoiceKit(backend)
        kit.stop()
        kit.close()
        self.assertTrue(backend.stopped)
        self.assertTrue(backend.closed)


    def test_romanized_or_mixed_latin_input_is_rejected(self):
        for text in ("Hello", "नमस्ते phone", "Namaste"):
            with self.subTest(text=text), self.assertRaisesRegex(ValueError, "Devanagari"):
                VoiceKit(FakeBackend()).synthesize(VoiceRequest(text))

    def test_supported_language_registry_is_hindi_only(self):
        from chitra_tts.contracts import SUPPORTED_LANGUAGES
        self.assertEqual(SUPPORTED_LANGUAGES, frozenset({"auto", "hi-IN"}))

if __name__ == "__main__":
    unittest.main()
