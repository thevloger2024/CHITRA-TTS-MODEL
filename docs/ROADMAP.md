## Current execution update — 2026-12-27 after CHI-094 PR #107

- **Audited main:** `ad5ff6b122191e6868c2a9621b94030c126de2aa`; main CI [run #228](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52050332608) passed on Python 3.10 and 3.12.
- **CHI-094 / PR #107:** open for owner review; latest tested source head `ab52bd72e3ebede768e56fa40a0ae4840624f22b`. Actions [run #232](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52051022521) passed editable installation, compile and **292/292 dependency-free tests** on Python 3.10 and Python 3.12.
- The utility calculates only explicitly supplied training-memory components; absent gradient/activation values remain unknown. Raw PCM sizing uses exact Decimal/integer sample-frame arithmetic. It does not estimate peak VRAM, throughput or training time.
- CHI-093 remains a research proposal; no owner-approved final architecture or architecture-specific neural source implementation is recorded.
- **Actual CHITRA model status remains NOT TRAINED:** no CHITRA-owned acoustic model/vocoder, trained checkpoint, loaded synthesis runtime or genuine CHITRA-generated WAV exists.
- Rasa import/training and ASSET-007 training remain blocked by separate owner dataset, data-quality, speaker-rights and compute/runtime gates. No private data or model artifact was accessed by CHI-094.

# Current execution state — 2026-12-27 (after PRs #103–#106)

**Audited main base:** ad5ff6b122191e6868c2a9621b94030c126de2aa. **Latest main CI:** [run #228](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52050332608) — successful; Python 3.10 and 3.12 both completed editable install, compile and dependency-free tests.

- PRs #103 (CHI-090 strict summary counts), #104 (CHI-091 importer privacy), #105 (CHI-092 documentation reconciliation) and #106 (CHI-093 architecture research) are merged.
- CHI-093 is a research proposal recommending evaluation of a small custom VITS-inspired joint acoustic model with a CHITRA-owned waveform generator; it has **not** approved a final architecture or model graph. The FastSpeech-2-style alternative remains documented.
- No CHITRA-owned neural acoustic model or vocoder implementation, trained checkpoint, loaded synthesis runtime or genuine CHITRA-generated WAV exists. Existing Coqui-based scripts/adapters are separate baseline/runtime infrastructure, not the finished in-house model.
- Rasa data import and training remain unperformed. ASSET-007 remains blocked by insufficient one-session pilot duration, inventory/transcript/alignment and rights gates. No private dataset, token, recording or model artifact was accessed by this task.
- CHI-094 adds an architecture-neutral resource estimator driven only by caller-supplied numeric assumptions. It does not select an architecture, inspect data or hardware, install dependencies or run training.
- The passing run #228 verifies the main base only. CHI-094 source changes require their own PR CI before being marked tested.

# CHITRA Incremental Roadmap — Current State

## Authoritative current execution state — 2026-12-27

**Current main:** `760e4882d0cdf3deb2b7c3851af14b2a5b41deda`.

- **Main CI is currently BLOCKED/FAILING:** [run #220](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52005334810) fails eight strict JSON count-coercion regression cases merged test-first in CHI-090 / PR #102.
- **CHI-090 follow-up:** C2's [PR #103](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/103) has the production validator and its own [run #221](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52005498353) passed 269/269 tests on Python 3.10 and 3.12. PR #103 remains open and unmerged; therefore this fix is not yet in main.
- **CHI-091 privacy fix:** C2's [PR #104](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/104) replaces exception-message rejection keys with fixed content-free categories. Its [run #224](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52005853710) passed install, compile and both focused privacy tests on Python 3.10/3.12. The full suite still fails only the same eight CHI-090 cases on main; C2 plans to replay it from fresh main and rerun after #103 is merged.
- **Completed and merged:** CHI-087 / [PR #100](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/100) adds a deterministic CPU smoke cap of 8 training + 2 validation samples, preserving all samples on CUDA. Codex found no major/unresolved issues; PR head and merge CI passed on both Python versions. CHI-088 / [PR #99](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/99) is also merged; its CI passed on both versions.
- **Actual model state remains NOT TRAINED:** no gated Rasa corpus import, no VITS training run, no checkpoint, no loaded inference runtime and no genuine CHITRA-generated WAV exists.
- **CHITRA-owned neural acoustic model and vocoder remain NOT IMPLEMENTED.** The existing Coqui VITS recipe is a separate Rasa female-neutral baseline training recipe, not a completed in-house CHITRA acoustic model, not ASSET-007, and not evidence of a trained model.
- **ASSET-007 remains blocked:** the one-session ~34.29-second pilot has unresolved inventory, transcript/word alignment, multi-session and purpose-specific rights issues. Do not train or adapt from it.
- **Compute remains unverified:** the last owner-PC preflight found no NVIDIA/CUDA or PyTorch in the contract environment. The pinned Coqui 0.22.0 environment must be separately validated under Python 3.10/3.11; native Windows training is not verified.
- **Next gates:** owner reviews/merges PR #103; C2 refreshes/replays PR #104 and obtains a full-suite green run; only then resume CHI-092 PR #105 review/merge. The subsequent model work must first produce a reproducible CHITRA-owned acoustic-model/vocoder prototype and compute/data feasibility evidence, while preserving Hindi-only, local/offline and licensing/voice-rights gates.

**Snapshot:** 2026-12-26  
**Project:** MARK 39 — CHITRA TTS MODEL  
**Product contract:** Devanagari Hindi (`hi-IN`) only; local/offline inference.  
**Last successful CI before CHI-090 test-first merge:** [run #181](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51985000446) — editable install and compile passed; 255/255 dependency-free tests on Python 3.10 and 3.12. This is historical baseline evidence, not current main status.

| Milestone | Scope | Current state | Remaining acceptance gate |
|---|---|---|---|
| M0 | Governance, privacy, provenance, requirements and CI | IMPLEMENTED / TESTED | Keep current docs and MARK 37/38/39 separation. |
| M1 | Hindi frontend, G2P, VoiceKit, WAV helpers and inference contracts | TESTED / PARTIAL | Native-speaker pronunciation review, held-out language tests and real audio evaluation. |
| M1.5 | Private ASSET-007 recording intake | PARTIAL / BLOCKED | Fix R5 archive inventory; resolve transcripts/Latin tokens; human-verify word boundaries and rights; obtain multi-session data and session-disjoint splits. |
| M2 | Rasa female-neutral baseline recipe and importer | IMPLEMENTED; DATA NOT IMPORTED | Owner accepts gated Hugging Face terms and imports/verifies corpus privately. |
| M2.1 | Resumable VITS training | IMPLEMENTED / CONTRACT TESTED | Run a real short Coqui job, stop it and verify `--continue-path` restores checkpoint and optimizer state. |
| M2.2 | Separate Rasa baseline listening CLI | IMPLEMENTED / FAKE-SYNTH TESTED | Requires a real completed Rasa checkpoint and compatible Coqui runtime; output remains `Rasa baseline (not ASSET-007)`. |
| M3 | Rasa baseline VITS training | BLOCKED | Accepted dataset, verified splits, compatible isolated Python 3.10/3.11 runtime and suitable GPU/cloud environment. |
| M4 | Local ASSET-007 inference adapter software | IMPLEMENTED / FAKE-SYNTH TESTED | Supply a permitted ASSET-007 checkpoint/model pack and verify real local Coqui load. |
| M5 | ASSET-007 training/adaptation | BLOCKED | More clean multi-session recordings, exact human-reviewed alignment and purpose-specific independently reviewed rights. |
| M6 | Real offline Hindi speech and quality evaluation | BLOCKED | Generate genuine WAV from an approved checkpoint, test offline cold start and perform human listening/identity review. |
| M7 | Naturalness, pronunciation, prosody and long-form audio | PARTIAL | Held-out G2P review and audible evaluation; pitch/emotion/breath/streaming remain unsupported by the current adapter. |
| M8 | Native Android Kotlin/Jetpack Compose tester | PLANNED / BLOCKED | Build only after desktop training and real inference are accepted; physical-device offline tests required. |
| M9 | Packaging, publication and JARVIS integration | PLANNED | Provenance, privacy, licensing, release rights, reproducibility and owner approval. |

## Compute and runtime

The last recorded owner-PC preflight reports Windows 11, Python 3.12.10, 12 logical CPU cores, 31.59 GiB RAM, no NVIDIA GPU/`nvidia-smi`, and no PyTorch/CUDA in the tools environment. Coqui TTS 0.22.0 requires a separate Python 3.10/3.11 environment; native Windows installation and CPU training remain unverified. A CPU flag is not evidence of useful training speed.

The original `TTS==0.22.0` package remains the pinned legacy profile. The `coqui-tts` fork is a distinct distribution; do not replace the package in place without a separate compatibility check for tokenizer, VITS, Trainer resume and Synthesizer APIs.

## Privacy, rights and model separation

- Rasa is a baseline speaker and must never be represented as ASSET-007.
- Permission flags/evidence hashes are owner-attested software inputs, not independent legal or biometric verification.
- No private audio, exact transcript, Hugging Face token, embedding, model weight or checkpoint may enter public Git.
- No training or adaptation until dataset licence/access, transcript, split, data sufficiency and speaker-rights gates pass.
- EthioDeploy remains health/status only; it is not a speech-generation host.

## 2026-12-27 execution reconciliation

The repository implementation is ready for the next owner-gated execution stage, but the acoustic model is not trained. Sequence: (1) owner accepts Rasa dataset access and keeps the read token local; (2) install-test isolated Python 3.10/3.11 Coqui with matching PyTorch/TorchAudio; (3) import the full pinned Rasa subset privately and pass dataset/tokenizer validation; (4) run a real short Coqui stop/resume smoke test; (5) train/evaluate the separate Rasa baseline; (6) only after independent data/rights remediation, pursue ASSET-007 adaptation; (7) validate real offline WAV inference and human listening before Android work. No token, private recording, transcript, checkpoint or model weight may be pushed to Git.

## 2026-12-27 — CHI-085 training safety update

CHI-085 adds a fail-closed CPU policy: without CUDA, only an explicit one-epoch, batch-size-one smoke test is accepted with `--allow-cpu`. Full baseline training remains dependent on a suitable compute environment, accepted/imported corpus, verified split metadata and runtime preflight. PR CI is pending.

## 2026-12-27 — CHI-087 bounded CPU smoke

The CPU-only VITS pipeline smoke path is now capped at 8 training and 2 validation samples in addition to the existing explicit one-epoch/batch-size-one opt-in. CUDA runs keep the full loaded splits. PR #100 run #207 passed package installation, compileall and 265/265 dependency-free tests on Python 3.10 and 3.12. This does not remove owner-side dataset acceptance, speaker-rights or suitable-compute gates, and does not claim that VITS training has run.


## CHI-094 — architecture-neutral resource planning

A standard-library-only training-budget utility estimates parameter/gradient/optimizer-state memory and optional activation-inclusive peak memory from explicit inputs, plus uncompressed PCM storage. It does not choose a model graph or imply model training. CHI-093 remains a proposal pending owner approval.
