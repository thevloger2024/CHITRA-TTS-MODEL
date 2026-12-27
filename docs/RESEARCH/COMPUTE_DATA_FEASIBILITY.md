# CHI-094 — Architecture-neutral compute and dataset storage feasibility

**Status:** implementation branch / review pending.  
**Scope:** exact arithmetic over explicitly supplied inputs only.  
**Model status:** this document does not approve an architecture, infer model dimensions, or authorize training.

## Purpose

Before an owner-approved model and compute path exist, CHITRA can still calculate resource components when their actual values are known. The training_budget module and report_training_budget.py provide dependency-free arithmetic. They deliberately avoid hardware benchmarks, framework assumptions and guessed training configurations.

## Training-memory arithmetic

The caller must provide:

- Parameter count P, a positive integer.
- Parameter storage width bp, in bytes per parameter.
- Optimizer-state storage width bo, in bytes per parameter. No optimizer is assumed by the tool.
- Optional gradient storage width bg, in bytes per parameter.
- Optional activation storage as either a direct byte total A, or activation bytes per sample a with explicit batch size B.

The known components are calculated as:

\[
M_p = P \times b_p
\]

\[
M_o = P \times b_o
\]

When gradient bytes per parameter are supplied:

\[
M_g = P \times b_g
\]

When activation bytes per sample and batch size are supplied:

\[
M_a = a \times B
\]

Alternatively, the caller may provide Ma directly. The known-component subtotal is only the sum of supplied components:

\[
M_{known}=M_p+M_o+(M_g\;\text{if supplied})+(M_a\;\text{if supplied})
\]

Missing gradients or activations are returned in an explicit unknown_components list; the estimator does not silently fill them with a typical value.

**This subtotal is not peak RAM or VRAM.** It excludes framework and CUDA contexts, kernel/workspace allocations, temporary buffers, allocator fragmentation, data-loader/prefetch memory, checkpoint staging, and other unprovided allocations. It does not infer parameter precision, optimizer choice, model dimensions, checkpoint size, required GPU capacity, throughput, wall-clock training time or feasibility.

## Raw PCM dataset-storage arithmetic

For exact duration t seconds, sample rate fs, C channels and q bits per sample, the tool requires a whole number of sample frames:

\[
N_{frames}=t\times f_s
\]

\[
bytes_{frame}=C\times(q/8)
\]

\[
bytes_{PCM}=N_{frames}\times bytes_{frame}
\]

Duration is supplied as a decimal string, integer or Decimal; binary floating-point duration inputs are rejected. The product t × fs must be an integer sample-frame count. Bit depth must be a positive multiple of eight. This is raw interleaved PCM payload only; it excludes WAV/container headers, compression, metadata, filesystem allocation and backups.

## CLI usage

Run from prototype/python in an environment where the CHITRA package is installed (the base package itself has no new runtime dependencies).

Synthetic example only; these values are not a CHITRA model specification or an approved training recipe:

~~~powershell
python scripts/report_training_budget.py --parameter-count 1000000 --parameter-bytes-per-parameter 4 --optimizer-state-bytes-per-parameter 8 --gradient-bytes-per-parameter 4 --activation-bytes-per-sample 1048576 --batch-size 4 --format json
~~~

Optional raw PCM arithmetic requires all four fields:

~~~powershell
python scripts/report_training_budget.py --parameter-count 1000000 --parameter-bytes-per-parameter 4 --optimizer-state-bytes-per-parameter 8 --duration-seconds 3600 --sample-rate-hz 16000 --channels 1 --bits-per-sample 16
~~~

Use --format json for machine-readable output. Byte arithmetic is integer arithmetic once validated inputs have been parsed.

## Validation boundaries and privacy

The implementation uses only the Python standard library and synthetic unit-test values. It does not access local host hardware, query GPUs, inspect actual dataset paths, download data, install PyTorch/Coqui, read private audio or transcripts, import Rasa, access ASSET-007 materials, create model weights, start training or run inference.

The estimator is not a replacement for the separate owner-side dataset terms, speaker-rights, data-integrity, model-architecture and hardware/runtime acceptance gates. No parameter count, optimizer state, activation size, dataset duration or hardware requirement is asserted for a future CHITRA model.


## CI verification

PR #107 latest source head ab52bd72e3ebede768e56fa40a0ae4840624f22b passed GitHub Actions [run #232](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52051022521): 292/292 dependency-free tests on both Python 3.10 and Python 3.12. This verifies arithmetic, validation and CLI contracts only; it does not establish model, hardware, dataset or training readiness.
