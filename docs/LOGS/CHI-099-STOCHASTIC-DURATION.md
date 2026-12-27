# CHI-099 — Stochastic duration distribution implementation log

## Scope and ownership

Task: CHI-099 — a CHITRA-authored conditional distribution over token durations.  
Contributor: C3 — ChatGPT repository coordinator.  
Branch: `feat/chi099-stochastic-duration-20261227`.  
Base: `main` at `98ee826a0efae45228b819a0bafa24dc3d9ddd3e`.  
Coordination claim: GitHub issue #92, comment 8112189109.

Owned implementation paths:
- `prototype/python/chitra_tts/neural/stochastic_duration.py`
- `prototype/python/tests/test_neural_stochastic_duration.py`
- `.github/workflows/neural-stochastic-duration-tests.yml`
- `docs/ARCHITECTURE/CHI-099-STOCHASTIC-DURATION.md`

The task also updates the reserved coordinator integration files: workstream board, roadmap, changelog, audit log and testing history. C2's original CHI-097 implementation paths and all other shared registries remain excluded.

## Implemented contract

- Per-token diagonal Gaussian parameters in log1p frame-duration space.
- Explicit valid-token mask; right-padded input and output values must be zero.
- Temporal residual blocks re-apply masks after bias-bearing convolutions and per-position normalization.
- Bounded log standard deviation in [-5, 2].
- Masked Gaussian negative log likelihood for positive integer frame-count targets.
- Caller-seeded reparameterized sampling, zero-temperature deterministic mean path, and bounded positive integer conversion.
- The NLL is a continuous Gaussian objective in transformed log-duration space, not an exact discrete probability mass.
- Tokens are sampled independently. This component does not impose global utterance-length, speaking-rate or cross-token covariance constraints.

## Verification status — corrected branch and merged main

- Corrected PR #113 head `5981880727428dfdd20f8201600f8fcb4703bc8a` passed stochastic-duration run #3: Python 3.11 — 15/15; Python 3.12 — 15/15.
- Corrected-branch parent neural run #14: Python 3.11 and 3.12 — 19/19 each.
- Corrected-branch base run #257: Python 3.10 and 3.12 — 302 tests passed each, four optional modules skipped.
- Merge commit `75b34eaea45c290ccd2da405bb2186b0a35caaf9` passed stochastic run #4 (15/15 on Python 3.11/3.12), parent neural run #15 (19/19 on both), and base run #258 (302 tests each on Python 3.10/3.12, four optional skips).
- PR #113 merged by repository owner `amanpandit67` at `2026-12-27T04:49:40Z`.
- Latest main `713e294a20db5d5aa58ffc09272fc7d96be0d2ec` passed base run #259: 303 tests on Python 3.10 and 3.12, five optional neural modules skipped; neural run #16 passed 19/19 on Python 3.11 and 3.12.
- All checks are synthetic CPU software contracts only. No data training or audio generation was performed.

## Non-goals and safety boundary

No latent flow, no complete VITS stochastic-duration architecture, no private Rasa/ASSET-007 data, no real training, optimizer/checkpoint, generated WAV, speaker identity evaluation, cloud compute, production runtime, Android or release work. Hindi hi-IN and local/offline project constraints remain unchanged.
