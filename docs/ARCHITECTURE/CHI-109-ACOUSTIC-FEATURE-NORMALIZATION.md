# CHI-109 — Streaming acoustic feature statistics and normalization

**Base:** main at `25bbf1d7c1cf1c18aef07c8e417f76a400537023`.  
**State:** implementation added; optional CPU PyTorch CI pending.  
**Purpose:** compute stable per-channel population statistics from variable-length acoustic feature batches and apply/invert normalization without letting padded frames affect the statistics or normalized result.

## Statistics contract

`StreamingAcousticFeatureStats` consumes [batch, time, channels] floating tensors and int64 lengths. Each update validates the tensor contract and requires exact zero padding after each valid length. It merges per-batch count/mean/M2 using the parallel Welford equations, accumulating in CPU float64 for stable statistics without retaining source batches.

`finalize(min_scale=...)` returns an immutable `AcousticFeatureStats` value containing tuples of per-channel population mean and scale, plus total valid frame count. Variance uses the population denominator N. A caller-selected positive scale floor prevents division by zero for constant/near-constant channels. The caller is responsible for feeding training-split data only; no split identity or dataset path is read by this component.

## Transform contract

`AcousticFeatureNormalizer` applies the caller-provided stats to [B,T,C] features:
- valid frames are standardized channel-wise by (x - mean) / scale;
- denormalization applies x * scale + mean;
- padded frames remain exact zeros after either operation;
- dtype/device and gradient flow are preserved, and inputs are never modified.

The same stats object can be reused on training/validation/test items, but fitting must use training data only. Validation/test leakage prevention remains the caller's responsibility.

## Boundaries

No sample rate, FFT, hop, mel count, frontend setting, transcript, dataset, or vocabulary is selected. The component does not open data files, train a model, calculate training loss, load checkpoints, run inference or generate audio. It does not edit CHI-106 frontend, C2's batch collator, any encoders, trainers or package dependencies. PyTorch remains optional; the dedicated CI uses a CPU wheel in an isolated workflow.

## Validation

Twenty synthetic CPU tests cover Welford population statistics, multi-update merge equivalence, padding exclusion, scale floor, invalid channel/rank/dtype/length/padding/value checks, reversible transform, variable-length padding invariance, gradients and input immutability. The dedicated Python 3.11/3.12 Actions matrix is pending.
