# Incoming Research: Local Hindi TTS and Voice Cloning

**Task:** CHI-129  
**Intake date:** 2026-12-30  
**Source:** Owner-supplied conversation attachment, `Pasted text(2).txt`  
**Status:** INCOMING RESEARCH — NOT INDEPENDENTLY VERIFIED — NOT AN APPROVED MODEL OR ARCHITECTURE DECISION

## Purpose

The supplied research discusses practical ways to create local Hindi text-to-speech, condition speech on a speaker's voice, prepare a small single-speaker dataset, compare open TTS model families, and plan a future local deployment. This document is a structured digest of the supplied source, not a claim that every model specification, benchmark, release date, license interpretation, community issue or performance figure has been independently rechecked.

The source report says its author could not access the CHITRA repository when it was prepared. That historical statement is not a current repository-status finding; CHI-129 separately inspected the current repository.

## Approaches described

| Approach | Source-reported input | Purpose | Limitations |
|---|---|---|---|
| Zero-shot voice cloning | Clean reference clip of about 3–10 seconds and an accurate transcript | Fast proof of concept without training | Quality depends on model/reference quality; a reference clip may be needed at inference |
| LoRA / light fine-tuning | About 15–30 minutes or more of clean, accurately transcribed single-speaker speech | More persistent timbre and delivery characteristics | Training time/VRAM depend on hardware and recipe; small datasets can overfit |
| Training from scratch | Thousands to very large multi-speaker corpora, alignment and QA | Building a new model | Resource-intensive; not a quick personal voice-cloning route |

The source distinguishes recorded-data duration from GPU training time. It cites a community report of a 15-minute dataset reproducing some timbre, but notes there is no standardized independent Hindi benchmark establishing a universal 10–15-minute training time.

## Candidate landscape (as stated by the source)

| Candidate | Reported strengths | Reported cautions |
|---|---|---|
| VoxCPM2 | About 2B parameters; Hindi among a reported 30 languages; 48 kHz; zero-shot cloning, voice design and LoRA; Apache-2.0 | Community reports of Hindi reference artifacts and extra initial words; no official VRAM table |
| Qwen3-TTS 12Hz (0.6B / 1.7B Base) | Apache-2.0; short-reference cloning; streaming-oriented | Report says Hindi is not built into the base language list and requires Hindi fine-tuning; community VRAM estimates are not official guarantees |
| Indic-Speak | Indian-language/code-mixed speech; report says 22 Indian languages plus English and curated speaker profiles | Indic Open Model License v1.0 is described as imposing attribution, share-alike, hosted-API permission and scale-related conditions; not described as reference-audio cloning |
| IndicF5 | F5-TTS-based; Hindi/Indian languages; reference-audio cloning | Report flags unresolved upstream-weight and dataset licensing questions. CHITRA's separate owner decision has retired IndicF5 from active use; this intake does not reverse it |
| Indic Parler-TTS | Indian-language synthesis with descriptive speaker/style prompts; Apache-2.0 reported | Report says it does not perform reference-audio voice cloning |
| Chatterbox Multilingual V3 | About 0.5B parameters; multilingual synthesis/fine-tuning; MIT reported | Source describes it as a retired/unmaintained research archive from August 2026; verify independently |
| CosyVoice 3 / Pravega-TTS | Report describes CosyVoice 3 as Apache-2.0 and Pravega as Indian-language cloning adaptation | Report says Pravega-TTS is research-only/non-commercial due to dataset restrictions; review base and derivative dataset terms separately |
| Indic-TTS | Legacy FastPitch + HiFi-GAN; lightweight baseline option | Source notes dependency and maintenance issues |
| XTTS-v2 Hindi fine-tunes | Report says some community fine-tunes support Hindi and short-reference cloning | Coqui Public Model License and fine-tune dataset rights must be checked; community weights are not automatically commercially redistributable |
| Fish Audio S2 Pro | Report describes a larger multilingual model with emotion controls | Fish Audio Research License is described as requiring a separate commercial license |
| Piper TTS | Lightweight ONNX voices and CPU/edge use | Not positioned as a zero-shot cloning system; verify exact upstream/fork license |

## License, data and speaker-rights principles

The source emphasizes that code, base weights, fine-tuned weights, datasets, speaker consent, hosted-service terms and redistribution rights are separate checks. It describes Apache-2.0 and MIT as generally permissive while requiring applicable notices and attribution. It describes additional restrictions for Indic-Speak, non-commercial dataset-derived checkpoints, XTTS-v2 and Fish Audio. These are source-reported summaries, not legal advice or a substitute for reviewing exact license files and model/dataset cards at the selected revision.

Rebranding does not change an upstream license or make a base model original. The source warns against cloning another person's voice without permission and against deceptive or abusive voice use.

## Dataset preparation and evaluation

- For zero-shot conditioning, use a short, clean, single-speaker reference and an exact transcript of the spoken words.
- For fine-tuning, use clean single-speaker recordings, segment at natural utterance boundaries, trim excess leading/trailing silence and provide a verified UTF-8 transcript for each clip.
- The report mentions 2–20-second clips in one recipe and longer clips in some model-specific workflows; verify the exact trainer's requirements.
- Use WAV and the sample rate expected by the selected model; do not assume sample rates are interchangeable.
- Prefer Devanagari transcripts for Hindi. Romanized Hindi may be interpreted as English by some systems.
- Newer pipelines commonly use JSONL manifests; legacy FastPitch/HiFi-GAN pipelines may need other formats.
- ASR can draft transcripts, but every transcript must be human-checked against audio.
- Keep validation/test examples separate. The source suggests roughly 5–10% validation data for its small-data workflow.

The report recommends evaluating held-out text, human listening, WER/CER, speaker similarity and suitable naturalness measures, rather than relying only on training loss. Synthetic tests or falling loss do not establish real speech quality or speaker identity.

## Architecture families and from-scratch stages

The source groups TTS architectures into: (1) text/phoneme-to-acoustic features plus a vocoder; (2) discrete neural audio codec tokens predicted by an autoregressive language model; (3) language-model plus flow-matching/flow decoder hybrids; (4) continuous latent/VAE/diffusion/autoregressive approaches; and (5) reference-conditioned flow-matching/diffusion systems.

Its from-scratch sequence is licensed data collection; cleaning, VAD and alignment; language-specific text normalization; codec/VAE preparation; large-scale pretraining; supervised fine-tuning/style control; objective and human evaluation; and inference/serving optimization.

India-specific text issues named in the report include Devanagari normalization, dates, numbers, currency, abbreviations, technical expressions and code-mixed text. These topics may inform future research; any CHITRA language-contract change still requires a written owner-approved decision.

## Practical workflow proposed by the source

1. Record a short, clean Hindi reference clip and write its exact Devanagari transcript.
2. Run a zero-shot proof of concept with a candidate whose language, licenses, rights, compute needs and offline behavior are verified.
3. If persistent adaptation is needed, collect a larger, clean, consented single-speaker dataset.
4. Segment, transcribe, proofread, validate and split the dataset.
5. Fine-tune using a model-specific, reproducible recipe and conservative settings.
6. Evaluate every checkpoint on fixed held-out Hindi prompts and with human listening; watch for overfitting.
7. Package local inference only after license, privacy, rights, reproducibility and quality checks.

## CHITRA applicability and decision boundary

**This research intake does not alter the approved CHITRA architecture or model selection.**

The current CHITRA decision record includes DEC-022: a CHITRA-authored, VITS-inspired custom architecture, built incrementally with random initialization and without importing third-party TTS source or pretrained TTS weights. The repository also has Hindi-only, local/offline, owner-controlled data, private-asset and ASSET-007 speaker-rights gates. The source report's preference for external pretrained candidates such as VoxCPM2 or Qwen3-TTS is research comparison only and conflicts with the current DEC-022 implementation boundary unless the owner makes a separate written decision.

Accordingly:
- Do not download, vendor, wrap, fine-tune or integrate any external model, weights, adapters, tokenizer, vocoder or runtime because of this report.
- Do not restore IndicF5; its retirement remains in force.
- Do not change the Hindi-only hi-IN contract, local/offline inference, ASSET-007 identity, Rasa-baseline separation, private-data rules or release gates.
- Do not treat any model, dataset, license, benchmark, VRAM estimate or performance figure in this digest as independently verified.
- Any reconsideration requires a separate written owner-approved decision covering technical fit, exact upstream revision, code/model/dataset licenses, speaker consent, provenance, offline execution, compute feasibility, security, evaluation and release rights.

## Verification gaps

Before acting on any candidate-specific claim, review the exact upstream repository, model card, license, dataset terms, release tag, known issues, Hindi input path, runtime requirements and reproducible benchmarks. Recheck all release dates, language/parameter counts, sample rates, VRAM figures, RTF claims, benchmark scores, commercial-use interpretations and maintenance status. This intake digest does not perform that verification.
