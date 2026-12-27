# वर्तमान निष्पादन स्थिति — 2026-12-27 (`CHI-116`, बेस `main`: `5da4087`)

> **नोट:** नीचे दिए गए पुराने अनुभाग ऐतिहासिक रिकॉर्ड के रूप में सुरक्षित रखे गए हैं। **वर्तमान सटीक स्थिति यही अनुभाग है।** संवाद की आधिकारिक भाषा अब **हिंदी (देवनागरी)** है ([`DEC-023`](docs/DECISIONS/DEC-023-MANDATORY-HINDI-COMMUNICATION.md), PR #129 समीक्षा हेतु लंबित)।

- **मर्ज किए गए मुख्य माइलस्टोन (`main`):**
  - `DEC-022` कस्टम फ़्रॉम-स्क्रैच न्यूरल घटक: `CHI-095` (text encoder / Gaussian prior), `CHI-096` (posterior encoder, monotonic alignment, `ChitraWaveformGenerator`), `CHI-097` (deterministic duration predictor), `CHI-098` (multi-scale waveform discriminator + hinge/feature-matching losses), `CHI-099` (diagonal Gaussian stochastic duration baseline), `CHI-106` (log-mel frontend), `CHI-107`/`CHI-108` (caller-configurable Hindi character vocabulary), `CHI-109` (streaming Welford normalization), `CHI-110` (raw Hindi text tokenizer bridge), `CHI-111` (integrated log-mel acoustic pipeline), और `CHI-112` (पोस्ट-मर्ज दस्तावेज़ समेकन, PR #127)।
  - बेस इन्फ़्रास्ट्रक्चर: `CHI-094` (संसाधन एस्टिमेटर), `CHI-101`/`CHI-102` (GPU smoke cap एवं Coqui `TTS==0.22.0` Python 3.10/3.11 संगतता), `CHI-103` (Kaggle free GPU प्रथम उम्मीदवार)।
- **खुले/लंबित PR:**
  - **PR #128 (`CHI-113`):** हिंदी acoustic model/vocoder feasibility दस्तावेज़ (draft)।
  - **PR #129 (`CHI-114` / `DEC-023`):** पूरे रिपॉजिटरी में अनिवार्य हिंदी संवाद नियम (`AGENTS.md`, `PROJECT_RULES.md` नियम 31)।
  - **PR #130 (`CHI-115`):** `CHI-105` Kaggle प्रीफ़्लाइट की तीनों खराब फ़ाइलों की मरम्मत (स्थानीय सत्यापन: नोटबुक JSON मान्य, `compileall` सफल, `363/363` dependency-free टेस्ट पास, `skipped=9`; GitHub Actions प्रगति पर)।
- **मॉडल व ऑडियो की वास्तविक स्थिति:** **कोई ट्रेंड मॉडल, चेकपॉइंट, लोड किया हुआ सिंथेसिस रनटाइम या असली CHITRA-जनित WAV अभी मौजूद नहीं है।** सभी न्यूरल टेस्ट केवल सिंथेटिक टेंसर पर आधारित हैं।
- **बाकी गेट:** (1) latent flow / संयुक्त training objectives / training loop / checkpointing और inference assembly (C2 आरक्षित `CHI-097` पथों से समन्वय), (2) Kaggle GPU लाइव प्रीफ़्लाइट (`CHI-105`), (3) स्वामी द्वारा gated Rasa डेटासेट स्वीकृति और निजी स्थानीय आयात, (4) `ASSET-007` के लिए पर्याप्त multi-session डेटा, सटीक शब्द-स्तरीय संरेखण और अधिकार समीक्षा, (5) असली ऑफ़लाइन ऑडियो के बाद ही Android (`Kotlin + Jetpack Compose`, `Liquid Glass`)।

---

# Current execution state — 2026-12-27 (after PRs #103–#106)

**Audited main base:** ad5ff6b122191e6868c2a9621b94030c126de2aa. **Latest main CI:** [run #228](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52050332608) — successful; Python 3.10 and 3.12 both completed editable install, compile and dependency-free tests.

- PRs #103 (CHI-090 strict summary counts), #104 (CHI-091 importer privacy), #105 (CHI-092 documentation reconciliation) and #106 (CHI-093 architecture research) are merged.
- CHI-093 is a research proposal recommending evaluation of a small custom VITS-inspired joint acoustic model with a CHITRA-owned waveform generator; it has **not** approved a final architecture or model graph. The FastSpeech-2-style alternative remains documented.
- No CHITRA-owned neural acoustic model or vocoder implementation, trained checkpoint, loaded synthesis runtime or genuine CHITRA-generated WAV exists. Existing Coqui-based scripts/adapters are separate baseline/runtime infrastructure, not the finished in-house model.
- Rasa data import and training remain unperformed. ASSET-007 remains blocked by insufficient one-session pilot duration, inventory/transcript/alignment and rights gates. No private dataset, token, recording or model artifact was accessed by this task.
- CHI-094 adds an architecture-neutral resource estimator driven only by caller-supplied numeric assumptions. It does not select an architecture, inspect data or hardware, install dependencies or run training.
- Main CI run #228 verifies the audited base. PR #107 source/test head `40a2bc1831d08971beb256137a838dab219146f3` passed run #240 (298/298 on Python 3.10/3.12). The latest PR head is `52fc1e7561b2415a8df12656d174f46fb1f1230c`; its final commit is documentation-only and does not change the source/tests verified by run #240. Intermediate runs #235–#237 failed and are retained as failures, not passes.

# MARK 39 — CHITRA TTS MODEL

## Authoritative current execution state — 2026-12-27

**Current main base:** `ad5ff6b122191e6868c2a9621b94030c126de2aa`. Main CI [run #228](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52050332608) passed on Python 3.10 and 3.12.

- PRs #103 / CHI-090, #104 / CHI-091, #105 / CHI-092 and #106 / CHI-093 are merged. CHI-093 remains a research proposal only; it has not approved a final neural architecture.
- CHI-094 is tracked in [PR #107](https://github.com/thevloger2024/CHITRA-TTS-MODEL/pull/107) on an isolated branch. PR #107 source/test changes at `40a2bc1831d08971beb256137a838dab219146f3` passed [run #240](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/52052023915), with 298/298 tests on Python 3.10 and Python 3.12. The latest PR head is `52fc1e7561b2415a8df12656d174f46fb1f1230c`, a docs/audit-only commit after that run; no source or test files changed after the verified source head. Intermediate runs #235–#237 failed and are retained as failures, not passes.
- The estimator keeps the default FP32 parameter/gradient + two FP32 Adam-moment planning assumption explicit (16 bytes/parameter), supports caller-supplied workspace, activation, safety factor and available-memory arithmetic, plus raw PCM storage with a margin. Missing activation memory withholds a peak and capacity verdict. JSON report files are created exclusively and never overwritten.
- No CHITRA-owned neural acoustic model or vocoder has been implemented or trained; no checkpoint, loaded synthesis runtime or genuine CHITRA-generated WAV is verified.
- Rasa data import and training remain unperformed. ASSET-007 remains blocked by one-session pilot duration, inventory/transcript/alignment and rights gates. No private data, token, model weights or checkpoint was accessed by CHI-094.
- The tool is planning arithmetic only. It neither selects the CHI-093 architecture nor inspects host hardware/private data, installs a runtime or starts training.

Independent, local-first **Hindi-only Text-to-Speech** project. The active product contract accepts Devanagari Hindi (`hi-IN`) only; English, Hinglish and Romanized Hindi are outside scope.

**Repository:** https://github.com/thevloger2024/CHITRA-TTS-MODEL  
**Last successful CI before CHI-090 test-first merge:** [run #181](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51985000446) — package install and compile passed; 255/255 tests passed on Python 3.10 and 3.12. This is historical baseline evidence, not the current main result.

## Current status

- Hindi normalization, diagnostic G2P, VoiceKit preparation, inference contracts, WAV validation, prosody metadata, Rasa data validation, a VITS-from-scratch recipe and a local ASSET-007 adapter exist as software.
- **No acoustic model has been trained.** The gated Rasa corpus has not been imported, no checkpoint exists, no synthesis runtime is loaded and no genuine CHITRA WAV has been generated.
- The owner must accept Rasa dataset terms in their own Hugging Face account and run the private import locally. Never share an HF token in chat or commit it.
- The last recorded owner-PC preflight showed no NVIDIA GPU/CUDA and no PyTorch in the tools environment. A separate Python 3.10/3.11 Coqui environment remains unverified.
- ASSET-007 R5 remains training-blocked by manifest inventory mismatch, estimated word boundaries, transcript issues, one-session data and user-attested-only permission evidence.

## Implemented improvements

**Hindi frontend:** INR rupees/paise, high-precision decimal preservation, one negative marker, leading-zero identifiers, natural zero-padded time/date, slash DMY dates, numeric ordinals and attached measurement units have regression coverage.

**Training recovery:** the VITS trainer supports `--continue-path` / `--resume-from`. It verifies the SHA-256 fingerprint of the import summary, manifest and train/validation/test metadata, plus original run settings and saved checkpoint. This is contract-tested; real Coqui checkpoint/optimizer restoration remains unverified.

**Rasa baseline listening:** `scripts/synthesize_rasa_baseline.py` is a separate local evaluator for a completed Rasa VITS run. Output is labelled `Rasa baseline (not ASSET-007)` and is not connected to VoiceKit, JARVIS or the ASSET-007 provider. Tests use a fake Synthesizer; no real baseline WAV exists.

**Private-text protection:** the baseline evaluator suppresses Coqui stdout/stderr because TTS 0.22.0 prints its sentence list. The regression test verifies that private text and diagnostics are not written to terminal/CI logs.

See [CHI-083 implementation details](docs/CHI-083-IMPLEMENTATION.md).

## Start here

- [Current project status](docs/PROJECT_STATUS_2026-12-26.md)
- [Canonical requirements](docs/REQUIREMENTS.md) · [Roadmap](docs/ROADMAP.md) · [Architecture](docs/ARCHITECTURE.md)
- [Project rules](PROJECT_RULES.md) · [Documentation index](docs/INDEX.md)
- [Hindi frontend](docs/LANGUAGE_FRONTEND.md) · [Training infrastructure](docs/TRAINING_INFRASTRUCTURE.md)
- [Rasa VITS training runbook](prototype/python/training/README.md)
- [ASSET-007 private dataset and alignment status](docs/VOICE/PRIVATE_DATASET_PREPARATION.md)
- [Local ASSET-007 VITS adapter](docs/VOICE/LOCAL_VITS_BACKEND.md)
- [Changelog](docs/LOGS/CHANGELOG.md) · [Testing history](docs/LOGS/TESTING_HISTORY.md)

## Next gates

1. Owner accepts the gated Rasa conditions and imports/verifies the corpus locally.
2. Validate the pinned Coqui runtime in a separate Python 3.10/3.11 environment and perform a real short stop/resume smoke run on suitable GPU/cloud compute.
3. Train a small Rasa baseline checkpoint, listen using the separate baseline CLI and evaluate held-out Hindi speech.
4. Resolve ASSET-007 inventory/transcript/alignment/rights issues and obtain sufficient clean multi-session target-speaker data before adaptation.
5. Verify genuine offline ASSET-007 inference and human listening; only then proceed to Android Kotlin/Compose and device testing.

Passing dependency-free CI does not mean a model has been trained or speech has been generated.

## Project boundaries

- Inference stays local/offline; no hosted TTS, cloud speech path or silent fallback.
- The production adapter accepts only a permission-cleared ASSET-007 pack. Rasa is a separate baseline speaker.
- Keep private recordings, transcripts, credentials, embeddings, checkpoints and generated private speech outside Git.
- MARK 38 VAANI S2S and MARK 39 CHITRA TTS are independent projects.
- Android is planned as native Kotlin + Jetpack Compose with the required Liquid Glass-only UI; no APK/device inference is verified.
- EthioDeploy is status/health only and is not a TTS runtime.

## Repository execution audit — 2026-12-27

- Main head before this audit: `68bdb1ebc2dd34b3a1ee25f4e2f26f96424e4e30`. The audit update is a normal fast-forward to `main`; no pull, reset or force-push is used.
- Latest available main CI evidence: [run #181](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51985000446), testing source commit `d49f3f497c3f6efa5a9c7cd08c61205b4e39159d`: editable install and compile passed; 255/255 dependency-free tests passed on Python 3.10 and 3.12. Commits after that tested source through `68bdb1ebc2dd34b3a1ee25f4e2f26f96424e4e30` are documentation-only.
- The public repository tree contains no model weights, checkpoint, generated WAV or other model binary.
- **Actual model state remains NOT TRAINED:** no Rasa corpus import, no VITS checkpoint, no loaded Coqui runtime and no genuine CHITRA-generated audio.
- Rasa requires owner-side acceptance of the gated Hugging Face conditions and a private local `HF_TOKEN`; the token must never be sent in chat or committed.
- Training requires an isolated Python 3.10/3.11 environment, compatible PyTorch/TorchAudio and a tested compute path. The last recorded owner-PC preflight (2026-12-26) found no NVIDIA/CUDA and no PyTorch in the contract environment.
- ASSET-007 remains a separate target-speaker path and is not trainable from the existing one-session, 34.29-second pilot with estimated word boundaries and unresolved inventory/transcript/rights gates.
- Passing contract CI is not evidence of model training, checkpoint creation, real inference, speaker similarity or production readiness.

## CHI-085 — CPU training safety

When CUDA is unavailable, the VITS trainer rejects full/default CPU training and accepts only an explicit `--allow-cpu --epochs 1 --batch-size 1` pipeline smoke test. This does not create a useful trained voice or remove the dataset/runtime/compute gates.

## CHI-087 — bounded CPU smoke samples

The accepted CPU smoke path now limits the sample lists passed to Coqui Trainer to at most 8 training and 2 validation samples; selection is deterministic. CUDA-enabled training receives the full loaded train/validation lists. This is source-level safety logic only: it does not import the gated Rasa corpus, run Coqui training, produce a checkpoint or generate genuine speech. GitHub Actions PR #100 run #207 passed package installation, compile and 265/265 dependency-free tests on both Python 3.10 and 3.12.


## CHI-094 resource-estimator CLI

The standard-library CLI is architecture-neutral and only uses caller-entered assumptions. Example:

~~~powershell
python scripts/report_training_budget.py --parameters 10000000 --batch-size 2 --activation-bytes-per-sample 150000000 --available-memory-gib 8 --audio-duration-seconds 3600 --sample-rate-hz 24000 --channels 1 --bits-per-sample 16 --json-report "D:\\private\\chitra\\budget.json"
~~~

Default memory arithmetic is a planning assumption of 4-byte parameters, same-width gradients and 8 bytes of optimizer state per parameter. Workspace, safety factor, storage margin and available memory can be supplied explicitly. Without activation information, the estimator gives only a known floor and leaves peak/capacity as unknown. A capacity comparison is not a training-success guarantee. The optional JSON path refuses to overwrite an existing file. No model training or speech generation is performed.
