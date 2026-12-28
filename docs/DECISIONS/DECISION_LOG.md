# CHITRA Decision Log

Append new decisions; do not silently rewrite old decisions. Earlier records are retained even when superseded.

## DEC-001 — Initial independent MARK project identity (2026-12-26)
The bootstrap initially called CHITRA MARK 38. This was a historical numbering mistake; the canonical identity is corrected by DEC-010. The original record is retained to preserve history. SUPERSEDED.

## DEC-002 — Local/offline inference only (2026-12-26)
No hosted TTS API, cloud inference, cloud fallback or telemetry in the synthesis path. Any future model artifact acquisition must be deliberate; inference must be verified with networking disabled. APPROVED.

## DEC-003 — IndicF5 as first proof-of-concept candidate (2026-12-26)
Evaluate the pinned AI4Bharat IndicF5 revision first because the upstream research documented Hindi support and reference-audio plus exact-transcript conditioning. This was evaluation-only, not final model selection, a CHITRA-trained model or evidence of target-speaker similarity. SUPERSEDED by DEC-011.

## DEC-004 — Fail closed on identity and rights (2026-12-26)
Any future prototype must require local reference audio, exact transcript, explicit permission evidence and reviewed candidate terms. No alternate speaker or system TTS fallback. Missing prerequisites return BLOCKED/UNAVAILABLE. APPROVED.

## DEC-005 — No private voice media in public Git (2026-12-26)
Private source audio, converted WAV, transcript, unlock keys, encrypted payload, speaker profile/embedding and generated private speech stay outside the public repository. APPROVED.

## DEC-006 — Incremental build sequence (2026-12-26)
Implement and verify one small milestone at a time. Do not start fine-tuning or training from scratch before a permission-cleared baseline is measured and a data need is demonstrated. APPROVED.

## DEC-007 — Artifact publication gate (2026-12-26)
Do not publish CHITRA model weights/checkpoints until quality tests, provenance, licensing, privacy/security review, reproducibility and owner release approval all pass. APPROVED.

## DEC-008 — Do not select Indic-Speak for ASSET-007 (2026-12-26)
The historical assessment found that the then-current Indic-Speak card did not support the required reference-speaker path. This was a candidate comparison, not an active integration decision. Retain it as historical research only. SUPERSEDED as a current candidate decision by DEC-011.

## DEC-009 — Native Android tester and mandatory Liquid Glass UI (2026-12-26)
The owner requires a native Android tester built with Kotlin and Jetpack Compose. Liquid Glass is the only acceptable UI direction; no futuristic, cyberpunk, neon, HUD, holographic, sci-fi or alternate visual theme is permitted. The app is a local/offline TTS client only. Google AI Studio is permitted as a code-generation/build tool, not a runtime speech service. ASSET-007 remains the sole voice target; no system-TTS or alternate-speaker fallback is allowed. A built UI is not a completed model; actual on-device inference, offline and voice-review gates remain mandatory. APPROVED.

## DEC-010 — Correct canonical project number to MARK 39 (2026-12-26)
CHITRA's canonical identity is **MARK 39 — CHITRA TTS MODEL**. **MARK 38 is VAANI S2S MODEL** in the separate repository `thevloger2024/VAANI-S2S-MODEL`. The initial CHITRA bootstrap documents incorrectly reused MARK 38; this decision corrects the current identity only. CHITRA remains isolated from both JARVIS and VAANI. APPROVED by owner instruction.

## DEC-011 — Retire IndicF5 from active CHITRA implementation (2026-12-26)
At the owner's request, IndicF5 is removed from active CHITRA code and workflows. The model-specific backend, pinned model-integrity helper, model setup/download scripts, model-bound demo, Windows synthesis GUI and candidate-specific tests are removed. The Android handoff no longer integrates or instructs use of this candidate. Historical research, source provenance and prior decision records remain clearly labelled as archival. No model weights were present in the repository tree, and this decision does not claim any inference was run. APPROVED by owner instruction.

## DEC-012 — No automatic replacement model (2026-12-26)
Do not replace IndicF5 with Indic-Speak, Piper, Android system TTS, a hosted provider or another model by default. The model-selection milestone remains BLOCKED until a separate written owner-approved decision records the new candidate's Hindi suitability, reference-speaker path, complete local/offline inference, source/code/data/model licences, speaker rights, artifact size, runtime dependencies and device feasibility. APPROVED.

## DEC-014 — Local-only private voice dataset intake (2026-12-26)
Owner request authorizes preparation of the supplied recording as a private local dataset intake only. The workflow may clean/segment/resample local working copies and produce a transcript template and manifest, but it must not publish private media/transcripts, call hosted ASR, train/fine-tune, create speaker embeddings or synthesize a likeness. Human transcript verification, recording/session coverage, rights re-review for the precise proposed use and a separately approved model remain mandatory gates. The first short pilot is not training-ready. APPROVED for local preparation only; training/adaptation/export remain BLOCKED.
## DEC-013 — Keep v1 language frontend dependency-free and model-agnostic (2026-12-26)

Implement text normalization and pronunciation metadata as an optional local Python component, with no hosted service, runtime download or mandatory third-party package. Return normalized grapheme text separately from IPA. Do not feed phones into a future model until its accepted input contract is explicitly verified. Use conservative script routing; use a limited reviewed English lexicon and report unknown words rather than guessing. Do not label Romanized Hindi or any additional language as supported until a locale-specific implementation and tests exist. APPROVED as the incremental M5 foundation.
## DEC-014 — Strict Hindi-only CHITRA product scope (2026-12-26)
The owner explicitly requires CHITRA to support only Hindi. The active product contract is Devanagari Hindi (hi-IN); English, Hinglish, Romanized Hindi, automatic language routing and other language packs are out of scope. ASCII/Devanagari digits and documented punctuation/symbols may be expanded into spoken Hindi. Borrowed words are permitted only when written in Devanagari and represented by the Hindi pronunciation layer. APPROVED by owner instruction.

## DEC-015 — CHITRA-owned Hindi-only model direction (2026-12-26)
The owner asks to build CHITRA's own Hindi-only TTS rather than use a multilingual/third-party voice model. APPROVED for in-house Hindi frontend, model-boundary and acoustic-model/vocoder design. No external checkpoint, pretrained weights, source implementation or hosted service is approved by this decision. Actual neural model implementation, training, export and speaker-likeness release remain gated on sufficient verified Hindi data, training-specific ASSET-007 rights/provenance, model architecture review, hardware feasibility and a separate recorded training authorization. IndicF5 remains retired; no other model is silently substituted.


## DEC-015 — Partial Romanized-Hindi and Indic frontend expansion (2026-12-26)

Add optional, dependency-free text/IPA starter paths for Romanized Hindi, Hinglish routing, English starter lexicon/number normalization and Marathi/Bengali/Tamil script packs. These paths must preserve ambiguous tokens and disclose unsupported words. They are not complete language models or TTS synthesis. Each language remains partial until native-speaker review, a held-out corpus and separate quality acceptance pass. Keep IPA separate from the future provider input contract. APPROVED as a limited frontend milestone; not approval for model integration.

## DEC-016 — Candidate-neutral training infrastructure only (2026-12-26)

Provide a read-only host inventory and an optional isolated audio/data utility profile without selecting a model or installing model-specific dependencies. Do not pin PyTorch/TorchAudio/CUDA, download weights or start training until a replacement local candidate is separately approved and speaker/data permission, provenance, licence, hardware and evaluation gates pass. A successful host preflight is not model, dataset, training or release approval. APPROVED as infrastructure preparation only.


## DEC-019 — First model is Hindi-only female VITS from scratch (2026-12-26)

**Owner direction:** first deliverable is one Hindi female model; defer English and other languages. The owner identifies the supplied ASSET-007 recording as female.

**Training choice:** VITS from random initialization using Coqui TTS 0.22.0 locally. Start with AI4Bharat Rasa Hindi female neutral speech only, pinned to revision 632f55c7ac590219d41cd7adffce5b440e4604f5, CC-BY-4.0. Hugging Face access is gated; the owner must accept the dataset conditions and authenticate locally. This does not authorize bypassing the gate.

**Speaker boundary:** the Rasa studio speaker is not ASSET-007. A baseline trained on Rasa must not be called the owner's voice. Adapt ASSET-007 only later, using sufficient clean, verified same-speaker recordings and separate held-out evaluation.

**Runtime boundary:** this decision authorizes the training recipe only. It does not enable hosted TTS, select a cloud service, or approve runtime inference. Training has not yet run and no checkpoint exists. Local/offline inference remains mandatory.
## DEC-017 — Keep CHITRA's active language scope Hindi-only (2026-12-26)

The active CHITRA language frontend must expose Hindi (India, hi-IN) only, using Devanagari input. Romanized-Hindi, Hinglish, English, Marathi, Bengali and Tamil packs are deferred from the active runtime because the previous starter implementations had incomplete pronunciation coverage or approximate transliteration. Do not include them merely to increase the language count. Latin-script tokens embedded in Devanagari Hindi text must be explicitly reported as unsupported, never silently guessed. Devanagari is shared by multiple languages and is not sufficient for reliable language identification by itself. Reconsider an additional language only after the Hindi baseline has native-speaker review and a separate owner-approved quality gate. This decision supersedes DEC-015's broader optional language-pack scope; historical implementation and CI records remain append-only. APPROVED by owner instruction.
## DEC-014 — Add model-neutral inference orchestration without selecting a model (2026-12-26)

Add a dependency-free inference façade above the existing `VoiceKit` contract. Support complete PCM-16 WAV validation and metrics, optional pull-based PCM streaming with strict chunk checks and first-audio timing, and load/unload hooks for an explicitly injected local provider. Require ASSET-007 identity, rights and offline status plus a loaded runtime attestation carrying a verified artifact-manifest SHA-256 and no network requirement. Streaming must not fall back silently to complete generation.

This decision does **not** approve or select a TTS model/runtime, add a provider implementation, download weights, or claim real synthesis. M2 stays BLOCKED pending separate written owner approval; the provider adapter must perform actual per-file hash verification and pass local/offline inference gates. APPROVED for the model-neutral interface scope only.

## DEC-018 — Owner-approved Maya 2 Native evaluation only (2026-12-26)

The owner explicitly approved starting a research/documentation evaluation of Maya 2 Native (`maya-research/maya2-native`) as an external Hindi TTS comparison candidate. This approval is **evaluation-only**. It permits public-source/model-card/source inspection and a documented fit assessment; it does not select Maya as CHITRA's synthesis model, replace the CHITRA-owned Hindi-only VITS direction, or alter the Hindi-only Devanagari product contract.

No checkpoint/source acquisition, model-weight download, dependency installation, code import, provider adapter, runtime activation, voice conditioning, ASSET-007 audio use, training, fine-tuning, or publication is authorized by this evaluation-only decision. Those actions require a separate written owner-approved decision after the exact hardware, immutable model revision, model/code/component/data terms, speaker rights, offline artifact closure, reference transcript and real-audio acceptance gates are reviewed.

The Maya evaluation must reject hosted inference and must not add a different speaker or fallback. The active CHITRA synthesis runtime remains **None** until a separate adoption decision and end-to-end offline verification pass. APPROVED for research-only screening; integration/acquisition remain BLOCKED.


## DEC-020 — Current-state and legacy decision-label reconciliation (2026-12-26)

The active product scope is Hindi (hi-IN), Devanagari input only, under DEC-017. The first baseline recipe is Hindi-female VITS from random initialization under DEC-019, using Coqui TTS 0.22.0 as the training toolkit and the gated AI4Bharat Rasa Hindi-female neutral corpus as its baseline data source. This does not use a pretrained checkpoint, does not claim the Rasa speaker is ASSET-007, and does not establish an inference backend. Training remains blocked until dataset access, source-speaker/training-use rights, verified data/splits, compatible isolated environment and a separately recorded run authorization are satisfied.

The Python 3.12 contract/tools environment is separate from the current VITS recipe's Python 3.10/3.11 environment. CPU-only training is optional and unbenchmarked; lack of NVIDIA/CUDA is not to be reported as PASS. Maya 2 Native remains evaluation-only under DEC-018, and IndicF5 remains retired under DEC-011.

Historical merge records contain repeated bare labels DEC-014 and DEC-015. Their original text is retained, but a bare duplicated number is ambiguous; cite the complete decision heading/title until a dedicated archival reindex is approved. Future decisions must use unique, monotonically increasing IDs. This reconciliation does not rewrite or silently supersede the historical decision texts.
## DEC-020 — Local Coqui VITS backend adapter for ASSET-007 (2026-12-26)
At the owner's direct request to build the voice-generation backend, approve implementation of a local-only adapter around the already documented VITS-from-random-initialization recipe and pinned Coqui TTS 0.22.0 runtime. This approval is limited to loading a complete, owner-approved, locally trained/adapted ASSET-007 Hindi hi-IN checkpoint with Devanagari character-input config, a separate local permission declaration and a SHA-256 artifact manifest. It does not authorize using the AI4Bharat Rasa baseline speaker as ASSET-007, importing pretrained voice weights, network inference, automatic model downloads, or starting training before the established dataset and speaker-rights gates pass. APPROVED for adapter implementation only; real model execution remains BLOCKED pending the ASSET-007 model pack.
## DEC-020 — Reconcile current training/runtime gates and legacy decision labels (2026-12-26)

The active product language scope is Hindi (hi-IN), Devanagari input only, under DEC-017. The first baseline recipe is VITS from random initialization under DEC-019, using Coqui TTS 0.22.0 and the gated Rasa Hindi-female neutral corpus. This is a training recipe, not a trained checkpoint or inference backend. Training remains blocked until local dataset access/import, source-speaker/training-use rights, transcript and split review, compatible isolated runtime and separately authorized experiment are satisfied. The Rasa studio voice is not ASSET-007.

The pinned TTS 0.22.0 package declares Python >=3.9,<3.12. Keep Python 3.12 contract/tools environment separate from Python 3.10/3.11 VITS environment. CPU training is unbenchmarked and does not make the CUDA gate pass. Maya 2 Native remains research-only under DEC-018; IndicF5 remains retired under DEC-011.

Historical decision text is append-only, but this log contains repeated DEC-014 and DEC-015 labels from concurrent additions. Existing text is retained; until archival re-indexing is separately performed, cite historical decisions by their full title, not by the ambiguous number alone. New decisions must use unique increasing identifiers. APPROVED as a documentation/status reconciliation.
## Decision ID reconciliation note — 2026-12-26

A review found that legacy same-day entries reused numeric headers DEC-014 and DEC-015 for different decision titles. Their historical text remains unchanged. Use the full title and the canonical [Decision Index](DECISION_INDEX.md) to disambiguate. Do not cite a bare reused number as a unique decision reference.

## DEC-020 — Local Coqui VITS backend adapter for ASSET-007 (2026-12-26)

Approve implementation of a local-only adapter around Coqui TTS 0.22.0 for a fully trained/adapted and permission-cleared ASSET-007 Hindi hi-IN checkpoint. Acceptance is limited to an explicitly supplied local VITS pack with Devanagari character-input config, a separate local permission declaration, and SHA-256 artifact manifest. This decision does not authorize using the Rasa baseline speaker as ASSET-007, hosted inference, model downloads, automatic fallback, or training before the separate data/speaker-rights gates pass. Adapter implementation is not a trained model or verified real speech generation.


## DEC-021 — EthioDeploy status-only control surface (2026-12-26)

Authorize a minimal EthioDeploy health/status process only. It may expose `/healthz` and `/v1/status` as GET/HEAD routes and must report synthesis unavailable. It must reject write methods and must not accept text, audio, transcripts, voice references or model artifacts. Do not add hosted TTS, cloud inference, telemetry, request-body logging, user-content storage, a database or model dependencies. Actual CHITRA speech generation remains local/offline on an owner-controlled device after the ASSET-007 permission, checkpoint and runtime gates pass. Account connection, GitHub App authorization and project creation must be completed by the owner; source-code or local-test success is not evidence of a live deployment.

## Implementation clarification — Hindi INR negative-sign handling (2026-12-26)

This is an implementation correction within the existing Hindi numeric/currency normalization contract, not a new model or architecture decision. For negative INR values with more than two fractional digits, the formatter now applies the negative marker exactly once while preserving precision. No DEC identifier is created or superseded; all existing model, speaker, rights, offline and privacy decisions remain unchanged.

## Implementation clarification — Hindi INR negative-sign handling (2026-12-26)

This is an implementation correction within CHI-081 and the existing Hindi numeric/currency normalization contract, not a new model or architecture decision. For negative INR values with more than two fractional digits, the formatter applies the negative marker exactly once while preserving precision. No DEC identifier is created or superseded; model, speaker, rights, offline and privacy decisions remain unchanged.
## Implementation clarification — CHI-081 negative INR precision (2026-12-26)

This is an implementation correction within the existing Hindi numeric/currency normalization contract, not a new model or architecture decision. The INR formatter now applies the negative marker exactly once for values with more than two fractional digits while preserving precision. Source/test changes merged via PR #72; CI run #161 passed 216 tests on Python 3.10 and 3.12. No DEC identifier is created or superseded; model, speaker, rights, offline and privacy decisions remain unchanged.


## DEC-022 — Approve CHITRA-owned VITS-inspired architecture (2026-12-27)

The repository owner explicitly approved CHI-093 Candidate B in this conversation on 2026-12-27: the first custom CHITRA model will be a VITS-inspired joint latent/acoustic architecture with a separately testable CHITRA-authored waveform generator/vocoder. This authorizes incremental original source implementation in CHITRA with random initialization only; it does not approve importing/copying/vendoring third-party TTS source or pretrained weights. Research papers may inform mathematical concepts only.

The first source milestone is CHI-095: configurable text encoder and conditional Gaussian prior with synthetic shape, mask, finite-output and gradient tests. Hindi token IDs remain unfrozen until the grapheme/phone inventory is separately reviewed. PyTorch 2.16.0 is used only in an isolated CPU neural-test profile on Python 3.11/3.12; the base package remains dependency-free, and this is not a production runtime/Android/CUDA decision.

This decision does not authorize gated Rasa access/import, private-data transfer, a real-data training run, cloud GPU charges, ASSET-007 training/adaptation, checkpoint publication or release. Rasa remains a separate baseline speaker. ASSET-007 still requires sufficient multi-session data, exact human-verified labels and purpose-specific rights. Inference remains local/offline; no hosted TTS, remote inference, hidden download, telemetry or voice fallback. See DEC-022 detail file and CHI-095 architecture note.


## DEC-023 — पूरे रिपॉजिटरी के लिए अनिवार्य हिंदी आधिकारिक संवाद भाषा (2026-12-27)

रिपॉजिटरी स्वामी (`thevloger2024`) ने 2026-12-27 को सीधे निर्देश दिया कि इस पूरे रिपॉजिटरी में सभी योगदानकर्ताओं और एजेंट्स के लिए **हिंदी (देवनागरी)** आधिकारिक संवाद भाषा होगी। स्वामी के साथ सभी बातचीत, issue #92 में समन्वय/हैंडऑफ़ अपडेट, PR विवरण, समीक्षा टिप्पणियाँ और नए सारांश दस्तावेज़ हमेशा हिंदी में लिखे जाएँगे। तकनीकी कोड पहचानकर्ता, फ़ाइल पथ, ब्रांच नाम, Git कमांड, CLI फ़्लैग्स, JSON कुंजियाँ, पैकेज नाम, आईडी (`CHI-*`, `DEC-*`, `ASSET-007`), commit SHA और मूल त्रुटि संदेश अपने सटीक तकनीकी रूप में रहेंगे। यह नियम मॉडल स्थिति, डेटासेट गेट, गोपनीयता, ऑफ़लाइन सीमा या `no git pull` नीति को नहीं बदलता। विवरण: `docs/DECISIONS/DEC-023-MANDATORY-HINDI-COMMUNICATION.md`।

### DEC-023 Clarification (CHI-117, 2026-12-27)

The repository owner clarified that the initial `CHI-114` / PR #129 wording over-applied Hindi to repository files. **Clarified rule:** direct conversation/chat with the owner must always be in **Hindi (Devanagari)**, while all repository instructions, rulebooks, docs, logs, code, comments, commit messages, PR descriptions, review notes, and technical coordination updates in issue #92 remain in **English**. No model, data, privacy, offline, or Git workflow rule changes.

## DEC-024: Mandatory execution logging and cross-account handoff (`CHI-125`, 2026-12-27)

- **Decision:** Every contributor and agent must log all meaningful changes, sanitized commands executed (including Colab/Kaggle runs), observed outputs/metrics, checkpoint state, active branch/PR, and next actions to `docs/LOGS/HANDOFF_LEDGER.md` (plus `CHANGELOG.md`, `CHANGE_AUDIT.md`, and issue `#92`) and push to Git so any of the owner's 3 contributor accounts can resume seamlessly without overlap.
- **Cross-account GPU continuity:** Exact training resumption across different Colab/Kaggle accounts is supported by sharing `run_01/` (`checkpoints/`, `acoustic_stats.json`, `vocabulary.json`, `metrics.jsonl`) via a Shared Google Drive folder or Private Kaggle Dataset and keeping `--batch-size` unchanged (`CHI-124`).
- **Details:** `docs/DECISIONS/DEC-024-MANDATORY-EXECUTION-LOGGING-AND-HANDOFF.md`.

