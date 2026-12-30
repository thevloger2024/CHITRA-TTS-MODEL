# Agent Instructions — MARK 39 CHITRA TTS MODEL

Before editing, complete the full mandatory reading gate below. At minimum, read README.md, PROJECT_RULES.md, MARK_PROJECT_REGISTRY.md, the complete docs/INDEX.md, all canonical plans/status files, all indexed research, all plans under docs/superpowers/plans/, every decision and registry record, and the coordination/handoff records. Relevant research and registries are not optional.

## Mandatory research-first gate — CHI-129

**No contributor or agent may begin any task, including documentation-only work, until this reading gate is complete.** It applies to C1, C2, C3, human contributors, ChatGPT, Codex, Antigravity and every future agent/tool operating in this repository.

Before each new task, every contributor must read the current versions in full:
1. Root instructions and identity: `README.md`, `AGENTS.md`, `PROJECT_RULES.md`, `MARK_PROJECT_REGISTRY.md`, and the complete `docs/INDEX.md`.
2. All canonical plans/status records: `docs/MASTER_PLAN.md`, `docs/ARCHITECTURE.md`, `docs/REQUIREMENTS.md`, `docs/ROADMAP.md`, `docs/PENDING_GATES.md`, and every plan under `docs/superpowers/plans/`.
3. **All research:** every research file and research-pack document linked or enumerated by `docs/INDEX.md`, every file in the indexed archived research packs, and all incoming research under `docs/RESEARCH/INCOMING/`. Do not read only a summary when the indexed source documents are available.
4. All decision/registry records: the complete decision log/index and every applicable file under `docs/DECISIONS/` and `docs/REGISTRIES/`.
5. Coordination/continuity: `docs/COORDINATION/CONTRIBUTOR_ROSTER.md`, `docs/COORDINATION/WORKSTREAM_BOARD.md`, the current issue #92 thread, `docs/LOGS/HANDOFF_LEDGER.md`, and the current changelog, change-audit, testing and Git-sync records.
6. Only after the above, inspect current `main`, active PRs, owned paths and the code/tests relevant to the claimed task.

Before editing, post `[READ-GATE PASS | CHI-XXX]` in issue #92 with the task ID, branch/base SHA, exact owned paths and confirmation that the required reading set was completed. Then claim the task/path set and wait for the workstream board to reflect it. Never claim to have read material that was not actually opened.

Repeat the entire gate for every new task, not just once per session. If a required document cannot be accessed or reviewed, stop and report the precise blocker; do not silently skip it. C3 must check the gate and path ownership before task execution.

Research is evidence/input, not automatic authority. A research note cannot silently supersede an owner-approved decision, requirement, model registry entry, language contract, privacy rule or project boundary. Where research conflicts with an approved decision, preserve the current decision and request a separate written owner decision before implementation.

## Repository boundary
- Work only in thevloger2024/CHITRA-TTS-MODEL unless the owner explicitly authorizes another repository action.
- MARK 37 JARVIS is the upstream source of historical TTS research and prototype provenance. It is not the workspace to modify during CHITRA work.
- MARK 38 VAANI S2S MODEL is a separate project. Do not read, write, merge, reset, force-push, rename or deploy any other MARK repository as part of CHITRA tasks.
- Carry forward only TTS-specific research, contracts and prototype utilities. Do not import unrelated JARVIS application, Android, memory, agent or asset systems.

## Preservation and change discipline
- Preserve all existing requirements, decisions, research, assets, reusable utilities, tests and history unless the owner explicitly requests removal.
- Never replace completed work with a scaffold. Make additive, minimal, reviewable changes.
- Work one small milestone at a time. Do not claim a complete model from a contract or prototype.
- Every meaningful change must update the relevant plan, requirements, decisions, registries, project tree, changelog, change audit, testing history and Git sync history in the same change set.
- Keep one coherent PR for a logically complete batch; avoid unnecessary tiny PRs. Never bypass review or force-push.

## Mandatory Git workflow — owner instruction (2026-12-27)
- **STRICT BAN: never run `git pull`** for this repository. This includes `git pull --rebase`, IDE/GUI pull or sync actions, automated pull steps, and any workflow that silently performs a pull/merge.
- After completing and checking your own work, use a normal **`git push`** to the agreed target branch. Follow any repository branch protection and required review rules.
- **Never force-push** (`--force` or `--force-with-lease`), reset another contributor's work, or overwrite remote commits.
- If a push is rejected because the remote branch has advanced, **STOP**. Do not run pull, force-push, or destructive reset/rebase. Notify the other contributors in the repository coordination issue, compare the changed paths/commit state using non-destructive inspection, agree on ownership, and resume only with a safe fast-forward push.
- Before editing, announce your task scope and intended files in the shared coordination issue. Check the other contributors' announced scopes to avoid overlapping edits.
- After pushing, report the commit SHA, changed paths, tests and any blockers in the coordination issue. Every contributor/agent must acknowledge this rule there.
- Do not claim a change was pushed unless the push/commit result confirms it.

## Connected developer tools
- Prefer the owner's connected developer integrations (especially GitHub) for repository inspection, file changes, commit history, CI evidence and contributor coordination when suitable.
- Use another connected coding agent/integration only when the matching project/app is actually available and its role is appropriate. The GitHub repository remains the source of truth.
- Never send private voice recordings, private transcripts, access tokens, credentials, embeddings or model weights to an external coding service. Preserve all existing local/offline and privacy boundaries.

## Model, voice and network rules
- **No approved or production-ready model pack or active synthesis runtime is currently available.** A private experimental CHITRA from-scratch Rasa female-neutral baseline checkpoint was verified outside Git in CHI-123 (step 500 only; see docs/LOGS/CHI-123-REAL-DATA-TRAINING-AUDIT.md). It is not an ASSET-007 checkpoint, not an approved model pack, and not evidence of completed training, synthesis readiness or speech quality. A local Coqui VITS adapter has been merged as software infrastructure only; it cannot synthesize until an approved ASSET-007 model pack passes permission, checksum and local runtime-loading checks.
- IndicF5 was retired from active CHITRA use on 2026-12-26. Do not restore its source adapter, setup/download scripts, pinned dependencies, model-integrity workflow or Android integration.
- Do not select or add a replacement model, voice or runtime automatically. A new candidate requires a separate written owner-approved decision after technical, licence, dataset, speaker-rights, offline and device-feasibility review.
- A future inference implementation must be local/offline after explicit, checksum-verified artifact acquisition. No hosted TTS API, remote inference endpoint, cloud fallback, silent telemetry or hidden runtime download.
- Never silently substitute Android system TTS, Piper, Indic-Speak or another speaker for ASSET-007.
- The original voice reference is immutable. Only verified local working copies may be processed.
- Never commit private recordings, private transcripts, generated private voice samples, encrypted voice payloads, unlock keys, tokens or credentials.
- A voice-reference recording is not a trained TTS model. Reference conditioning, speaker adaptation/fine-tuning and training from scratch are separate processes.
- Do not clone, train, export or distribute a speaker likeness without the required explicit permission and provenance evidence. Keep permission gates fail-closed.
- Model, code, dataset and speaker permissions/licences must be reviewed separately for any future candidate.

## Evidence and quality
Use the state ladder PLANNED → IMPLEMENTED → TESTED → VERIFIED, plus BLOCKED and RETIRED. Use BLOCKED with an exact reason when a prerequisite is absent. Do not label a test PASS unless its command, environment and result are recorded. A CI contract-test pass is not proof of real inference, speaker similarity, Android compatibility or release readiness.

## Before committing
1. Inspect changed paths and current branch/head without pulling.
2. Verify no private audio, generated samples, model weights, credentials or local caches are staged.
3. Run compile, unit and relevant security/privacy checks.
4. Check docs and registries agree with actual implementation.
5. Use a normal fast-forward push; never force-push. The mandatory no-pull procedure above applies if the push is rejected.

## Android app and visual design guardrails
- The owner-facing tester must be a native Android app in Kotlin + Jetpack Compose, not a web wrapper.
- Liquid Glass is the sole approved UI direction: calm translucent glass surfaces, subtle blur, fine borders and restrained highlights. No futuristic, cyberpunk, HUD, holographic, neon or sci-fi styling.
- Runtime speech synthesis, when a backend is eventually approved, must remain entirely local/offline. Google AI Studio is a code-generation/build environment only; do not add Gemini API, hosted TTS, Firebase, cloud inference, telemetry or remote model downloads to the app.
- ASSET-007 is the only target voice path. Never add a voice selector, Android system TTS, sample voices, Piper, Indic-Speak or another-speaker fallback.
- Keep Generate unavailable until a complete ASSET-007 model pack, its permission declaration, manifest checks, local runtime and real offline WAV validation all pass; never produce fake or silent audio.
- Do not claim Android inference until the complete selected model graph executes locally on a physical Android device in airplane mode and produces a reviewed sample.
- Keep large upstream model weights and private voice material outside Git. A future app may consume an explicit checksum-verified local model pack only after approval.
- Do not commit an APK or mark the app complete unless the APK was actually built, installed and tested. Record binary size; use a Release/Actions artifact if GitHub normal file limits prevent storage.

## Hindi-female first model exception (DEC-019)
The owner has approved a Hindi-only female neutral VITS training path from random initialization using the gated AI4Bharat Rasa Hindi corpus. This authorizes the recipe and private data importer only. The owner must accept Hugging Face dataset access conditions and authenticate locally. Do not claim a completed import or checkpoint until verified. Rasa's female speaker is not ASSET-007. Keep the target voice private and use a separate later adaptation stage.

### Local VITS runtime adapter boundary (DEC-020)
The local Coqui TTS 0.22.0 adapter is approved as runtime infrastructure only for a fully trained/adapted, permission-cleared, local ASSET-007 Hindi hi-IN VITS checkpoint. It must validate a local owner permission declaration and SHA-256 manifest before model load. The Rasa female-neutral baseline is a different speaker; never load, rename or represent it as ASSET-007. No remote model fetch, network inference, alternate-speaker fallback or automatic runtime selection is allowed. Adapter code does not mean a model checkpoint exists or that generation is ready.


## DEC-022 — owner-approved custom neural architecture

The owner has approved CHI-093 Candidate B as CHITRA's first custom architecture direction: an original VITS-inspired joint latent/acoustic model with a separately testable CHITRA waveform generator/vocoder. Implement incrementally, one bounded component at a time, entirely in this repository. Initialise trainable tensors from random values. Research papers may inform mathematical concepts; do not copy/vendor upstream TTS source, wrap an upstream TTS implementation, or use third-party pretrained weights/checkpoints. PyTorch is allowed as a tensor/autograd framework, not as a TTS model. The base package remains dependency-free; CHI-095 has an isolated optional CPU test profile.

CHI-095 implements only the configurable text encoder and conditional Gaussian prior. Keep Hindi token IDs unfrozen until the inventory is reviewed. Do not claim the full model, training, checkpoint, speech, voice identity, or inference. Do not access/import gated Rasa data or private ASSET-007 assets, start real-data training, incur cloud-GPU charges, or publish weights without the separate owner/data/rights/compute/release gates. Keep Rasa and ASSET-007 speaker identities separate. Local/offline inference and no-fallback rules remain unchanged.

## Conversation language rule (DEC-023 — owner instruction, clarified 2026-12-27)

- **Direct conversation only:** Always communicate with the repository owner in **Hindi (Devanagari)** during direct chat/voice conversation.
- **Repository artifacts in English:** Keep all repository instructions, rules, documentation, plans, decision records, logs, code, comments, commit messages, PR titles/descriptions, review comments, and technical coordination updates in **English**.
- Code identifiers, file paths, branch names, Git commands, CLI flags, JSON keys, package names, IDs (`CHI-*`, `DEC-*`, `ASSET-007`), commit SHAs, and exact error logs remain in their exact technical form.
- This rule does not alter any model, data, privacy, offline, or `no git pull` rule. Details: `docs/DECISIONS/DEC-023-MANDATORY-HINDI-COMMUNICATION.md`.

## Execution logging & cross-account handoff rule (DEC-024 — owner instruction, 2026-12-27)

- **Mandatory execution logging:** Every contributor and agent must log all meaningful changes, sanitized commands executed (including Colab/Kaggle GPU commands), observed outputs/metrics, checkpoint state, active branch/PR, and next actions in `docs/LOGS/HANDOFF_LEDGER.md`, `docs/LOGS/CHANGELOG.md`, and `docs/LOGS/CHANGE_AUDIT.md`, and push to Git so any of the owner's contributor accounts can resume seamlessly without overlap.
- **No secrets or weights in Git:** Never commit or log `HF_TOKEN`, Kaggle keys, OAuth tokens, private audio/transcripts, or `.pt` model weights.
- **Cross-account GPU training continuity:** Share `run_01/` (`checkpoints/`, `acoustic_stats.json`, `vocabulary.json`, `metrics.jsonl`) via a Shared Google Drive folder or Private Kaggle Dataset and resume with the exact same `--batch-size`. Details: `docs/DECISIONS/DEC-024-MANDATORY-EXECUTION-LOGGING-AND-HANDOFF.md`.

