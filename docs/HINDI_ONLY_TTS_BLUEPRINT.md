# CHITRA — In-house Hindi-only TTS Blueprint

Date: 2026-12-26
Project: MARK 39 — CHITRA TTS MODEL
Owner direction: build CHITRA as an independent monolingual Hindi TTS system.

## 1. Can CHITRA build its own TTS?

**Yes.** CHITRA can implement its own Hindi text frontend, pronunciation inventory, training pipeline, acoustic model, vocoder, local inference adapter and evaluation suite. That is a real model-engineering project, not just adding a Hindi language label to a multilingual model.

This blueprint authorizes the design and implementation of CHITRA-owned Hindi-only components. It does not claim that a neural model has already been trained, and it does not authorize importing a third-party checkpoint or bypassing speaker/data rights.

## 2. What “Indic” means

These are different kinds of resources:

| Resource | What it provides | CHITRA decision |
|---|---|---|
| Indic NLP Library | Normalization, tokenization, sentence splitting, word segmentation, syllabification, script conversion and transliteration | Reference for the Hindi frontend functions; no dependency or source code imported |
| AI4Bharat Indic-TTS | A trained TTS system with Hindi models and acoustic/vocoder components | Research context only; no checkpoint/code is integrated |
| IndicF5 | A multilingual reference-conditioned TTS model | RETIRED from active CHITRA use by DEC-011; do not restore |
| IndicVoices-R | A large, multi-speaker corpus for Indian-language speech research | Not imported; data licence/access and speaker-use terms would need separate review |

Indic NLP is not itself a speech synthesizer. TTS needs the entire chain from linguistic input through an acoustic model and waveform generation.

## 3. CHITRA's Hindi-only processing pipeline

~~~text
Devanagari Hindi input
       |
       v
A. Script and language gate
   - hi-IN only
   - reject English / Hinglish / Romanized Hindi
       |
       v
B. Hindi text normalization
   - Unicode NFC
   - digits and Indian number groups
   - date / time / INR / percent / units
   - punctuation and sentence boundaries
       |
       v
C. Hindi linguistic frontend
   - akshara/orthographic-unit tokenizer
   - Hindi pronunciation lexicon
   - consonant, vowel, matra, nukta, aspiration
   - schwa deletion and nasalization
       |
       v
D. Hindi phone-token sequence
       |
       v
E. CHITRA Hindi acoustic model
   - phone encoder
   - duration / pitch / energy / pause modeling
   - acoustic frame decoder
       |
       v
F. CHITRA Hindi vocoder
   - acoustic frames -> waveform
       |
       v
G. Local WAV validation and playback
   - PCM / sample rate / clipping / duration
   - offline-only runtime
~~~

## 4. Component status

| Component | Current state | Next work |
|---|---|---|
| Hindi-only script gate | IMPLEMENTED in source | Add broader negative-script tests |
| Unicode and Hindi text normalization | IMPLEMENTED, starter coverage | Validate ambiguous date/unit patterns and expand abbreviations |
| Hindi sentence segmentation | IMPLEMENTED, basic punctuation | Add long-text regression tests |
| Hindi akshara units | IMPLEMENTED, orthographic grouping | Review conjunct and nukta edge cases |
| Hindi pronunciation lexicon | PARTIAL | Grow using permission-cleared, human-reviewed Hindi word lists |
| Hindi G2P | PARTIAL | Medial schwa deletion, nasal assimilation, dialect/loanword review |
| Prepared Hindi model request | IMPLEMENTED | Freeze token IDs with the model implementation |
| Hindi acoustic model | NOT IMPLEMENTED | Build and train only after corpus acceptance |
| Hindi vocoder | NOT IMPLEMENTED | Build and train with the acoustic model's output format |
| Offline inference backend | BLOCKED | Implement after the original model graph is selected and tested |
| Hindi listening and pronunciation evaluation | PARTIAL | Add native-speaker review and actual model samples |

## 5. In-house model design direction

CHITRA will not depend on another service or multilingual checkpoint. The future model is intended to be trained as a monolingual Hindi system.

The proposed model boundary is:

1. **Hindi phone encoder:** maps the frozen Hindi phoneme inventory to learned token embeddings.
2. **Prosody/duration module:** predicts phoneme durations and controls for pitch, energy and pauses.
3. **Acoustic decoder:** produces a mel-spectrogram or another explicitly versioned acoustic representation.
4. **Hindi vocoder:** converts the acoustic representation into waveform audio.
5. **Local inference adapter:** loads only verified local model artifacts and returns WAV through the existing fail-closed VoiceKit boundary.

This is a design proposal, not an implemented neural network. The exact acoustic-model/vocoder architecture, loss functions, token IDs, sample rate, parameter count and Android runtime must be fixed only after a small reproducible prototype and compute/data feasibility review. No weights or model downloader are added in this milestone.

## 6. Dataset requirements

Every training utterance must have:
- one exact audio clip and its exact human-verified Hindi transcript;
- Devanagari Hindi text with a frozen normalization version;
- a Hindi phone sequence produced by the pinned G2P/lexicon version;
- duration, sample rate, channel count and audio-quality metadata;
- stable speaker and recording-session identifiers;
- a human-reviewed segmentation boundary;
- a rights/provenance record for the audio and intended training use;
- a session-aware train/validation/held-out assignment.

The current ASSET-007 intake has four VAD windows and approximately 34 seconds of speech from one session. It is a preparation smoke-test, **not a training corpus**. The clips are not sentence-aligned, and the transcript drafts are not verified. Do not run training on them.

Collect substantially more permission-cleared Hindi recordings across separate sessions, phonetic coverage, punctuation, speaking rate, pauses and requested emotions. Do not combine other speakers or other MARK projects into the ASSET-007 voice dataset. Keep all private audio, exact transcripts, embeddings and generated private speech outside public Git.

## 7. Training and acceptance gates

Training may start only after:
1. Exact Hindi transcripts are human-verified against each clip.
2. Utterances are sentence-aligned and audio quality passes.
3. There is enough varied Hindi data for a reproducible experiment and a session-aware held-out split.
4. The speaker's permission/provenance explicitly covers the intended training/adaptation use.
5. The model architecture, code licence, training-data terms, dependencies and hardware budget are recorded.
6. The owner approves the training run and its target voice identity.

Acceptance requires:
- held-out Hindi word/pronunciation review;
- intelligibility, naturalness, prosody and speaker similarity scored separately;
- objective WAV diagnostics;
- repeatable local inference with network disabled;
- artifact hashes, configuration and training provenance;
- no fallback voice and no hosted API.

## 8. Indic resources reviewed

- Indic NLP Library: https://github.com/anoopkunchukuttan/indic_nlp_library
- AI4Bharat Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
- IndicVoices-R dataset description: https://github.com/AI4Bharat/IndicVoices-R
- Hindi schwa-deletion G2P research: https://aclanthology.org/2020.acl-main.696/

These sources inform the problem breakdown only. CHITRA has not copied their source code, weights or training data.
