# CHI-094 — Architecture-neutral compute and PCM storage estimates

**Project:** MARK 39 — CHITRA TTS MODEL  
**Date:** 2026-12-27  
**State:** Implemented as a planning utility on an isolated branch; PR CI pending. No model or training run is implied.

## Purpose

Provide a reproducible first-pass resource estimate while the CHI-093 architecture proposal remains subject to owner approval. The tool is deliberately architecture-neutral and accepts only numeric assumptions supplied by the caller.

## What it estimates

- Parameter, gradient and optimizer-state bytes from explicit parameter count and per-parameter byte assumptions.
- An optional peak-memory estimate only when the caller supplies activation bytes per sample. The estimate applies an explicit safety factor and can compare the result with caller-supplied available memory.
- Uncompressed PCM payload storage from aggregate duration, sample rate, channel count and bit depth, with an optional storage margin.

The default 16 bytes per parameter is a planning assumption: FP32 parameters (4 bytes), FP32 gradients (4 bytes), and two FP32 Adam moments (8 bytes). It is not a framework guarantee. Different precision, optimizer, gradient accumulation, attention/workspace buffers, memory fragmentation and activation checkpointing can materially change actual usage.

## Run

From the prototype/python directory:

~~~powershell
python scripts/report_training_budget.py --parameters 10000000 --batch-size 2 --activation-bytes-per-sample 150000000 --available-memory-gib 8 --audio-duration-seconds 3600 --sample-rate-hz 24000 --channels 1 --bits-per-sample 16
~~~

Optional JSON output uses exclusive-create semantics and refuses to overwrite an existing file. The CLI does not read audio, manifests, transcripts, hardware, private folders or environment secrets.

## Interpretation limits

- Without activation bytes per sample, the utility reports only a known memory floor; it intentionally does not claim a peak estimate or fit verdict.
- A WITHIN_REPORTED_MEMORY result is an arithmetic comparison against a caller-supplied capacity, not a training-success guarantee.
- PCM storage is an uncompressed payload estimate; compression, container and filesystem overhead are not measured.
- Audio duration does not establish phonetic coverage, transcript quality, speaker rights, license compliance or dataset sufficiency.
- No FLOPs, training time, RTF, voice quality or architecture ranking are estimated.

## What remains gated

The CHI-093 architecture recommendation remains a proposal. The owner must approve the implementation direction before architecture-specific neural source is added. Actual training additionally requires the appropriate private dataset terms/rights, verified labels and split, a compatible runtime and measured compute. The estimator is not a substitute for those gates.


## Current estimator contract — 2026-12-27

The implementation's documented default is a planning assumption of 16 bytes per parameter: FP32 parameters (4 bytes), same-width FP32 gradients (4 bytes), and two FP32 Adam moments (8 bytes). Workspace defaults to zero unless supplied; a caller-supplied safety factor is applied only when activation storage is known. Capacity is compared only if both activation and caller-supplied available memory are provided. The result is an arithmetic comparison, not a hardware or training-success guarantee.

The PCM calculator accepts exact decimal-string, integer or Decimal duration, calculates whole sample frames (rounding a partial frame upward), multiplies by channels and bytes per sample, then applies a separate storage margin. Its current default format is mono 24 kHz / 16-bit and its default margin is 1.10; both are configurable. JSON report paths use exclusive-create and will not overwrite an existing file. No hardware, private data or model artefact is inspected.
