# CHITRA natural voice features and prosody

Snapshot: 2026-12-26  
Scope: MARK 39 — CHITRA TTS only.

## Current truthful status

The prosody request contract and deterministic metadata planner are implemented. The repository still has no approved synthesis model or active audio backend. Therefore the controls below can be carried by a future approved local backend, but their audible effect is not verified. VoiceKit.synthesize() remains fail-closed and returns unavailable when no backend is installed.

| Feature | Current state | What is actually available |
|---|---|---|
| Human-like speaking / natural voice quality | BLOCKED | Requires an approved model, real Hindi WAV output and human listening evaluation. No acoustic-quality claim is made. |
| Natural pauses | IMPLEMENTED as metadata | Comma/clause pause events and sentence/line/paragraph boundaries receive deterministic durations. Actual silence insertion is backend-dependent. |
| Breathing patterns | IMPLEMENTED as optional markers only | Long-sentence and paragraph boundaries can carry a breath_after marker. It is off by default and does not generate breath audio. |
| Pitch control | IMPLEMENTED in request contract | Existing VoiceRequest.pitch scale is retained; emotion profiles add a small semitone offset in the plan. Audible support requires backend verification. |
| Speed control | IMPLEMENTED in request contract | Existing VoiceRequest.rate scale is retained; mild emotion multipliers are bounded to the existing supported range. |
| Loudness control | IMPLEMENTED in request contract | loudness_db is validated from -12 dB to +6 dB. Actual gain application is backend-dependent. |
| Emotional expression | IMPLEMENTED as control metadata | Supported labels: neutral, happy, sad, angry, curious and soothing. Mild profiles are heuristics, not a claim of emotionally accurate speech. |
| Sentence-based modulation | IMPLEMENTED as metadata | Punctuation produces question/exclamation/statement intonation hints. Callers may supply per-segment emotion overrides. Actual acoustic modulation is BLOCKED. |

## API

VoiceRequest.rate and VoiceRequest.pitch remain backward-compatible. A request may additionally carry ProsodySettings:

~~~python
from chitra_tts import ProsodySettings, VoiceKit, VoiceRequest

request = VoiceRequest(
    "पहला वाक्य। दूसरा वाक्य?",
    language="hi-IN",
    rate=1.05,
    pitch=1.0,
    prosody=ProsodySettings(
        loudness_db=1.0,
        emotion="soothing",
        pause_scale=1.1,
        natural_pauses=True,
        breathing_markers=False,
        sentence_emotions=("curious", "happy"),
    ),
)
plan = VoiceKit().plan_prosody(request)  # metadata only; no audio is generated
for segment in plan.segments:
    print(segment.text, segment.emotion, segment.intonation, segment.pause_after_ms)
~~~

sentence_emotions is an optional tuple in zero-based segment order. Text is split conservatively at Hindi/English sentence-ending punctuation and line breaks. Punctuation and whitespace are preserved exactly. A newline-delimited line/paragraph is also a segment for override indexing. No automatic sentiment classifier is claimed: use explicit sentence labels when the caller knows the intended emotion.

## Control limits

- Rate: 0.6–1.6 (existing request contract).
- Pitch scale: 0.7–1.4 (existing request contract), plus a mild emotion semitone offset in the plan.
- Loudness: -12 dB to +6 dB.
- Pause scale: 0.5–2.0.
- Emotion: neutral, happy, sad, angry, curious or soothing.
- Breathing markers: disabled by default; optional metadata after long segments or paragraph boundaries.
- Pause timing defaults: comma 140 ms, clause 230 ms, sentence 360 ms, line 280 ms, paragraph 560 ms, before applying pause_scale. No trailing pause is added after the final segment.

These are starting metadata values, not scientifically tuned acoustic settings. A backend may support only a subset; its adapter must reject unsupported controls rather than silently ignore them or substitute a voice.

## Verification and remaining gates

The 12 focused prosody unit tests cover input validation, exact text reconstruction, Hindi/English punctuation handling, numeric punctuation, pause timing/scaling, question/exclamation intonation, emotion overrides, pitch/rate/loudness metadata and optional breathing markers. GitHub Actions run #48 passed the earlier version; after the CRLF regression fix, run #54 passed the complete repository compile/unit-test suite on Python 3.10 and 3.12 with all 12 prosody tests. These are metadata/contract tests only, not speech-quality validation.

Still BLOCKED:
1. Owner-approved, licence-reviewed local TTS candidate and backend.
2. Real offline Hindi WAV synthesis using ASSET-007 with rights and reference checks passed.
3. Human listening review for naturalness, pronunciation, intelligibility, pause placement, breath realism and emotional fit.
4. Measurement and tuning of pitch, speaking rate, loudness, chunk transitions, latency and memory on the selected backend.
5. Any claim that the output sounds human-like or that generated breath sounds are natural.

No hosted API, cloud inference, system-TTS fallback, new runtime dependency, replacement voice or model was added. No private voice recording or transcript is stored in this repository.


Combined-branch confirmation: GitHub Actions run #56 also passed on the branch synchronized with current main (Python 3.10 and 3.12). This remains contract-level verification only; no audio backend was activated.
