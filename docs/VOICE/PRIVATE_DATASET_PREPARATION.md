# Private Voice Dataset Preparation

Date: 2026-12-26  
Project: MARK 39 — CHITRA TTS MODEL  
Status: **IMPLEMENTED for local preparation; BLOCKED for training use**

## Authoritative R5 status — supersedes earlier v0.3/v0.4 snapshots

The newest private R5 manifest and archive were inspected locally:

- ZIP integrity PASS; all 23 listed SHA-256 checksums PASS.
- One source recording; four VAD segments of 7.89, 3.24, 9.72 and 13.44 seconds (34.29 seconds total).
- The R5 manifest records phrase-level transcript review for all four segments.
- The 101-word timing index is duration-weighted and explicitly marked estimated/not-for-training. It is not forced alignment and has no exact word-boundary accuracy claim.
- Train, validation and test all remain excluded pending permission and word-level QA.
- Permission is user-attested only, not independent identity/rights verification.
- The cleaned full master is 36.614 seconds, mono 24 kHz PCM-16, peak -1.15 dBFS and zero full-scale samples. The original source master has full-scale peaks. Four VAD WAVs are mono 24 kHz PCM-16 and have no full-scale samples.

The previous v0.3/v0.4 annotation notes below are historical snapshots. R5 phrase review supersedes the older "phrase assignment pending" state, but does not convert estimated word times into verified training labels.

## Scope and result

A single owner-supplied voice recording was processed as a local-only dataset intake. The audio preparation stage produced a cleaned master WAV and four voice-activity-detection (VAD) segments. The four segments were converted to mono 24 kHz signed PCM-16 WAV files to match the format used by CHITRA's current local reference-audio helper.

The resulting private pilot dataset contains four VAD segments totaling 34.29 seconds, a cleaned master WAV, a JSONL manifest with relative paths and local SHA-256 hashes, an empty transcript template, and an audio quality report. All media and transcript materials remain in owner-controlled local storage; none are committed to this repository.

## Annotation state

In the earlier v0.3 intake snapshot, no verified transcript had been supplied and no local ASR model had been invoked. That package therefore recorded `text: null`, `transcript_status: pending_human_transcription`, and `language: und`. VAD windows are not sentence boundaries; the four files must not be represented as sentence-aligned training examples.

Fill `transcript_template.json` only after listening to each exact clip. Enter the complete words actually spoken, including code-switching, and set `verified` to `true` only after a human has checked the text against the audio. The preparation utility imports only entries explicitly marked `verified: true`.

Example local transcript JSON (format illustration only; not this recording's transcript):

~~~json
[
  {"segment": 1, "text": "exact words spoken in segment one", "verified": true},
  {"segment": 2, "text": "exact words spoken in segment two", "verified": true}
]
~~~

## Reproduce locally

From `prototype/python` with Python 3.10+ and user-installed FFmpeg on PATH:

~~~powershell
python scripts/prepare_private_voice_dataset.py --segments-manifest "C:\\path\\to\\segments_manifest.json" --master-wav "C:\\path\\to\\cleaned_master.wav" --output-dir "private_voice\\asset007_dataset_<session>"
~~~

Optionally pass `--transcripts <private-json-path>` after human review. The output directory must be new; the tool refuses to overwrite an existing dataset. It does not call a hosted API, perform ASR, train a model, fine-tune a model, create embeddings or synthesize speech.

## Training-readiness gates

The current dataset is **not training-ready**:
1. Human-verified exact transcripts and language labels are missing.
2. More permission-cleared recordings across varied text, phonetic coverage, speaking styles and recording sessions are required. One 34-second session is only a smoke-test intake, not a useful TTS training corpus.
3. A leakage-safe session-aware train/validation/test design is missing; no split is assigned to this one-session dataset.
4. Speaker permission and provenance must be re-reviewed for the specific proposed conditioning/training use. Existing repository notes record an owner attestation, not independent identity or rights verification.
5. A separately owner-approved model candidate, model/code/data licence review and offline feasibility decision are still required. A Hindi-female-neutral VITS training recipe is selected (DEC-019), but no deployable inference backend is selected.

Until those gates are cleared, `training_ready` and `training_authorized` remain `false`. This intake does not authorize cloning, fine-tuning, training, exporting or distributing a speaker likeness.

## Local privacy boundary

Keep the complete dataset folder under `prototype/python/private_voice/` or another owner-controlled private location. That folder and audio extensions are ignored by `.gitignore`. Never commit or upload source recordings, cleaned/segmented WAV files, exact transcripts, speaker embeddings, private voice profiles, keys or generated private speech. Public repository changes may include only generic code, schemas, test fixtures and non-identifying process documentation.

## Verification evidence

- All four exported utterance WAVs verified as mono, 24 kHz, 16-bit PCM, with non-zero duration.
- Total utterance duration: 34.29 seconds.
- Sample peak range: -4.77 to -1.15 dBFS; no samples at the digital clipping threshold in the generated clips.
- Unit tests cover manifest validation, path traversal rejection, duplicate IDs, unknown transcript IDs and the human-verification gate.
- These checks validate preparation and file integrity only. They do not establish transcript accuracy, speaker similarity, data sufficiency, model quality or inference readiness.

## Transcript update — 2026-12-26

A provisional Hindi/Hinglish transcript draft has been attached to the four clip records in the owner's private v0.3 package. Source: wording previously supplied by the owner in conversation. It has **not** been independently verified against the exact waveforms or forced-aligned, so every entry is marked `verified: false`. Draft wording is stored in `transcript_draft`; the training `text` field remains null.

The dataset helper now preserves unverified draft wording separately from verified labels. This keeps annotation work without falsely claiming transcript verification.

## Why training is still blocked

- Only 34.29 seconds of VAD speech were prepared from one source session.
- Four VAD regions are not sentence-aligned; boundaries may contain multiple sentences or partial phrases.
- R5 phrase-level review is recorded, but the 101 estimated word timestamps still need exact word-level review or forced alignment.
- There are no independent recording sessions or sufficiently broad pronunciation/prosody/style coverage.
- No session-aware train/validation/test split or predeclared acceptance thresholds exist.
- Speaker permission/provenance must be re-reviewed for the specific training/adaptation use.
- The VITS training recipe is selected; a deployable inference backend remains unselected and IndicF5 remains retired.

No real TTS training/fine-tuning has been started. Starting one now would produce an untrustworthy result and conflict with the repository's no-automatic-model-selection and evidence rules.


## v0.4 phrase-mapping correction — 2026-12-26

The owner-controlled local package was corrected to align the four draft texts with the existing R4 phrase-level mapping to VAD segments. This addresses the earlier segment-to-text mismatch but does **not** establish verified labels: all four remain `verified=false`, manifest `text=null`, and the split remains unassigned. The mapping is phrase/segment-level; there are no word timestamps or independent forced-alignment results. The corrected v0.4 package remains outside Git and is not training-authorized.


## R5 alignment and permission gate — authoritative

R5 phrase-level review for each of the four VAD segments is recorded in the private manifest. Word-level timestamp values remain estimates and must not be used as training supervision. The current permission record is an owner/user attestation only. Keep all splits excluded until exact labels, sufficient multi-session data and purpose-specific rights evidence are complete.
