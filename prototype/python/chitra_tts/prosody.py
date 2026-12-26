"""Backend-independent prosody controls and deterministic pause planning.

This module produces metadata only. It does not synthesize speech or breathing sounds.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Final

SUPPORTED_EMOTIONS: Final[frozenset[str]] = frozenset(
    {"neutral", "happy", "sad", "angry", "curious", "soothing"}
)
# emotion: (rate multiplier, pitch offset in semitones, loudness offset in dB)
_EMOTION_STYLE: Final[dict[str, tuple[float, float, float]]] = {
    "neutral": (1.00, 0.0, 0.0),
    "happy": (1.04, 0.8, 0.5),
    "sad": (0.94, -0.8, -0.8),
    "angry": (1.03, 0.6, 0.8),
    "curious": (1.00, 1.0, 0.2),
    "soothing": (0.92, -0.5, -0.5),
}
_TERMINAL = frozenset(".!?…।॥")
_CLOSERS = frozenset("\"'”’)]}»")
_COMMA_CHARS = frozenset(",،，")
_CLAUSE_CHARS = frozenset(";؛:：")


@dataclass(frozen=True, slots=True)
class ProsodySettings:
    """Validated model-independent settings carried by each VoiceRequest."""

    loudness_db: float = 0.0
    emotion: str = "neutral"
    pause_scale: float = 1.0
    natural_pauses: bool = True
    breathing_markers: bool = False
    breath_min_words: int = 20
    sentence_emotions: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if isinstance(self.loudness_db, bool) or not isinstance(self.loudness_db, (int, float)):
            raise TypeError("loudness_db must be a number")
        if not math.isfinite(self.loudness_db) or not -12.0 <= self.loudness_db <= 6.0:
            raise ValueError("loudness_db must be finite and between -12 and +6 dB")
        if self.emotion not in SUPPORTED_EMOTIONS:
            raise ValueError(f"unsupported emotion: {self.emotion}")
        if isinstance(self.pause_scale, bool) or not isinstance(self.pause_scale, (int, float)):
            raise TypeError("pause_scale must be a number")
        if not math.isfinite(self.pause_scale) or not 0.5 <= self.pause_scale <= 2.0:
            raise ValueError("pause_scale must be finite and between 0.5 and 2.0")
        if not isinstance(self.natural_pauses, bool):
            raise TypeError("natural_pauses must be a bool")
        if not isinstance(self.breathing_markers, bool):
            raise TypeError("breathing_markers must be a bool")
        if isinstance(self.breath_min_words, bool) or not isinstance(self.breath_min_words, int):
            raise TypeError("breath_min_words must be an integer")
        if not 4 <= self.breath_min_words <= 100:
            raise ValueError("breath_min_words must be between 4 and 100")
        if not isinstance(self.sentence_emotions, tuple):
            raise TypeError("sentence_emotions must be a tuple of emotion names")
        if len(self.sentence_emotions) > 256:
            raise ValueError("sentence_emotions cannot contain more than 256 entries")
        for emotion in self.sentence_emotions:
            if emotion not in SUPPORTED_EMOTIONS:
                raise ValueError(f"unsupported sentence emotion: {emotion}")


@dataclass(frozen=True, slots=True)
class PauseEvent:
    """A pause after punctuation; position is a character offset in its segment."""

    position: int
    duration_ms: int
    kind: str


@dataclass(frozen=True, slots=True)
class ProsodySegment:
    """One sentence/line with timing and modulation metadata for a compatible backend."""

    text: str
    sentence_index: int
    emotion: str
    rate: float
    pitch_scale: float
    pitch_offset_semitones: float
    loudness_db: float
    intonation: str
    pause_events: tuple[PauseEvent, ...]
    pause_after_ms: int
    breath_after: bool


@dataclass(frozen=True, slots=True)
class ProsodyPlan:
    """Exact-text-preserving deterministic segment plan, not generated audio."""

    source_text: str
    segments: tuple[ProsodySegment, ...]


def _split_text(text: str) -> list[tuple[str, str]]:
    """Split at sentence endings/line breaks while retaining every original character."""
    pieces: list[tuple[str, str]] = []
    start = 0
    index = 0
    while index < len(text):
        char = text[index]
        if char in _TERMINAL:
            if char == "." and index > 0 and index + 1 < len(text):
                if text[index - 1].isdigit() and text[index + 1].isdigit():
                    index += 1
                    continue
            end = index + 1
            while end < len(text) and text[end] in _TERMINAL:
                end += 1
            while end < len(text) and text[end] in _CLOSERS:
                end += 1
            while end < len(text) and text[end] in " \t":
                end += 1
            pieces.append((text[start:end], "sentence"))
            start = end
            index = end
            continue
        if char in "\r\n":
            end = index
            while end < len(text) and text[end] in "\r\n":
                end += 1
            break_sequence = text[index:end]
            logical_breaks = (
                break_sequence.count("\\n")
                + break_sequence.count("\\r")
                - break_sequence.count("\\r\\n")
            )
            break_kind = "paragraph" if logical_breaks >= 2 else "line"
            if text[start:index].strip():
                pieces.append((text[start:end], break_kind))
                start = end
            elif pieces:
                previous_text, _ = pieces[-1]
                pieces[-1] = (previous_text + text[start:end], break_kind)
                start = end
            index = end
            continue
        index += 1
    if start < len(text):
        pieces.append((text[start:], "none"))
    if not pieces and text:
        pieces.append((text, "none"))
    return pieces


def _is_numeric_separator(text: str, index: int) -> bool:
    return index > 0 and index + 1 < len(text) and text[index - 1].isdigit() and text[index + 1].isdigit()


def _pause_events(text: str, *, enabled: bool, scale: float) -> tuple[PauseEvent, ...]:
    if not enabled:
        return ()
    events: list[PauseEvent] = []
    for index, char in enumerate(text):
        if char in _COMMA_CHARS and not _is_numeric_separator(text, index):
            events.append(PauseEvent(index + 1, round(140 * scale), "comma"))
        elif char in _CLAUSE_CHARS and not _is_numeric_separator(text, index):
            events.append(PauseEvent(index + 1, round(230 * scale), "clause"))
    return tuple(events)


def _intonation(text: str) -> str:
    tail = text.rstrip()
    while tail and tail[-1] in _CLOSERS:
        tail = tail[:-1]
    if tail.endswith("?"):
        return "rising_question"
    if tail.endswith("!"):
        return "expressive"
    if tail.endswith((".", "…", "।", "॥")):
        return "falling_statement"
    return "continuation"


def plan_prosody(
    text: str,
    *,
    rate: float = 1.0,
    pitch: float = 1.0,
    settings: ProsodySettings | None = None,
) -> ProsodyPlan:
    """Build a prosody metadata plan without synthesizing or modifying audio."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("text must not be empty")
    if isinstance(rate, bool) or not isinstance(rate, (int, float)) or not math.isfinite(rate) or not 0.6 <= rate <= 1.6:
        raise ValueError("rate must be finite and between 0.6 and 1.6")
    if isinstance(pitch, bool) or not isinstance(pitch, (int, float)) or not math.isfinite(pitch) or not 0.7 <= pitch <= 1.4:
        raise ValueError("pitch must be finite and between 0.7 and 1.4")
    if settings is None:
        settings = ProsodySettings()
    if not isinstance(settings, ProsodySettings):
        raise TypeError("settings must be a ProsodySettings instance")

    pieces = _split_text(text)
    planned: list[ProsodySegment] = []
    for sentence_index, (segment_text, break_kind) in enumerate(pieces):
        emotion = (
            settings.sentence_emotions[sentence_index]
            if sentence_index < len(settings.sentence_emotions)
            else settings.emotion
        )
        rate_multiplier, pitch_offset, loudness_offset = _EMOTION_STYLE[emotion]
        adjusted_rate = min(1.6, max(0.6, float(rate) * rate_multiplier))
        adjusted_loudness = min(6.0, max(-12.0, float(settings.loudness_db) + loudness_offset))
        pauses: list[PauseEvent] = []
        if settings.natural_pauses:
            for pos, char in enumerate(segment_text):
                if char in _COMMA_CHARS and not _is_numeric_separator(segment_text, pos):
                    pauses.append(PauseEvent(pos + 1, round(140 * settings.pause_scale), "comma"))
                elif char in _CLAUSE_CHARS and not _is_numeric_separator(segment_text, pos):
                    pauses.append(PauseEvent(pos + 1, round(230 * settings.pause_scale), "clause"))

        pause_after_ms = 0
        if settings.natural_pauses and sentence_index < len(pieces) - 1:
            base_pause = {"sentence": 360, "line": 280, "paragraph": 560, "none": 0}[break_kind]
            pause_after_ms = round(base_pause * settings.pause_scale)

        breath_after = (
            settings.breathing_markers
            and sentence_index < len(pieces) - 1
            and pause_after_ms > 0
            and (
                len(segment_text.split()) >= settings.breath_min_words
                or break_kind == "paragraph"
            )
        )
        planned.append(ProsodySegment(
            text=segment_text,
            sentence_index=sentence_index,
            emotion=emotion,
            rate=round(adjusted_rate, 4),
            pitch_scale=float(pitch),
            pitch_offset_semitones=pitch_offset,
            loudness_db=round(adjusted_loudness, 2),
            intonation=_intonation(segment_text),
            pause_events=tuple(pauses),
            pause_after_ms=pause_after_ms,
            breath_after=breath_after,
        ))
    return ProsodyPlan(source_text=text, segments=tuple(planned))
