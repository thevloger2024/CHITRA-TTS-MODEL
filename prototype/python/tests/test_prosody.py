import unittest

from chitra_tts import ProsodySettings, VoiceKit, VoiceRequest, plan_prosody


class ProsodyTests(unittest.TestCase):
    def test_default_request_is_neutral_and_preserves_existing_controls(self):
        request = VoiceRequest("नमस्ते।", rate=1.1, pitch=1.05)
        self.assertEqual(request.prosody.emotion, "neutral")
        plan = VoiceKit().plan_prosody(request)
        self.assertEqual(plan.segments[0].rate, 1.1)
        self.assertEqual(plan.segments[0].pitch_scale, 1.05)

    def test_exact_source_text_is_preserved_across_segments(self):
        text = "नमस्ते।  आप कैसे हैं?\n\nमैं ठीक हूँ!"
        plan = plan_prosody(text)
        self.assertEqual("".join(item.text for item in plan.segments), text)
        self.assertEqual(len(plan.segments), 3)

    def test_pause_planner_marks_comma_clause_and_sentence(self):
        plan = plan_prosody("नमस्ते, मित्र; चलिए आगे बढ़ें। फिर मिलेंगे।")
        first = plan.segments[0]
        self.assertEqual([p.kind for p in first.pause_events], ["comma", "clause"])
        self.assertGreater(first.pause_after_ms, 0)
        self.assertEqual(first.intonation, "falling_statement")

    def test_question_and_exclamation_intonation(self):
        plan = plan_prosody("क्या हाल है? बहुत अच्छा!")
        self.assertEqual(plan.segments[0].intonation, "rising_question")
        self.assertEqual(plan.segments[1].intonation, "expressive")

    def test_sentence_emotions_override_global_profile(self):
        settings = ProsodySettings(emotion="soothing", sentence_emotions=("happy", "sad"))
        plan = plan_prosody("पहला वाक्य। दूसरा वाक्य।", settings=settings)
        self.assertEqual([p.emotion for p in plan.segments], ["happy", "sad"])
        self.assertGreater(plan.segments[0].pitch_offset_semitones, 0)
        self.assertLess(plan.segments[1].rate, 1.0)

    def test_loudness_speed_and_pitch_are_bounded_and_carried(self):
        settings = ProsodySettings(loudness_db=2.0, emotion="happy")
        plan = plan_prosody("ठीक है।", rate=1.2, pitch=1.1, settings=settings)
        segment = plan.segments[0]
        self.assertEqual(segment.pitch_scale, 1.1)
        self.assertAlmostEqual(segment.rate, 1.248)
        self.assertEqual(segment.loudness_db, 2.5)

    def test_pause_scaling_and_disable_switch(self):
        normal = plan_prosody("रुको, फिर चलो। आगे बढ़ो।")
        slower = plan_prosody("रुको, फिर चलो। आगे बढ़ो।",
                              settings=ProsodySettings(pause_scale=1.5))
        self.assertGreater(slower.segments[0].pause_events[0].duration_ms,
                           normal.segments[0].pause_events[0].duration_ms)
        disabled = plan_prosody("रुको, फिर चलो। आगे बढ़ो।",
                                settings=ProsodySettings(natural_pauses=False))
        self.assertEqual(disabled.segments[0].pause_events, ())
        self.assertEqual(disabled.segments[0].pause_after_ms, 0)

    def test_breath_markers_are_optional_metadata_only(self):
        text = ("यह बहुत लंबा वाक्य है जिसमें बोलने के लिए कई शब्द लगातार आते हैं "
                "और स्वाभाविक साँस लेने का स्थान बनता है। अगला वाक्य।")
        off = plan_prosody(text)
        on = plan_prosody(text, settings=ProsodySettings(
            breathing_markers=True, breath_min_words=12))
        self.assertFalse(any(item.breath_after for item in off.segments))
        self.assertTrue(on.segments[0].breath_after)

    def test_decimal_and_clock_punctuation_do_not_create_internal_pause(self):
        plan = plan_prosody("मूल्य 3.14 है और समय 12:30 है। अगला।")
        self.assertEqual(plan.segments[0].pause_events, ())

    def test_invalid_settings_are_rejected(self):
        invalid = ({"loudness_db": 7}, {"loudness_db": float("nan")},
                   {"emotion": "panic"}, {"pause_scale": 0.2},
                   {"natural_pauses": 1}, {"breath_min_words": 2},
                   {"sentence_emotions": ("unknown",)})
        for kwargs in invalid:
            with self.subTest(kwargs=kwargs), self.assertRaises((TypeError, ValueError)):
                ProsodySettings(**kwargs)

    def test_invalid_plan_inputs_are_rejected(self):
        invalid = ((" ", 1.0, 1.0), ("hello", 2.0, 1.0), ("hello", 1.0, 2.0))
        for text, rate, pitch in invalid:
            with self.subTest(text=text, rate=rate, pitch=pitch), self.assertRaises(ValueError):
                plan_prosody(text, rate=rate, pitch=pitch)

    def test_windows_crlf_counts_logical_lines_not_characters(self):
        line = plan_prosody("पहली पंक्ति।\r\nदूसरी पंक्ति।")
        paragraph = plan_prosody("पहला वाक्य।\r\n\r\nदूसरा वाक्य।")
        self.assertEqual(line.segments[0].pause_after_ms, 280)
        self.assertEqual(paragraph.segments[0].pause_after_ms, 560)


if __name__ == "__main__":
    unittest.main()

