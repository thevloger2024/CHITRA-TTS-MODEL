# Voice and Data Asset Registry

| Asset ID | Description | Storage rule | Permission / provenance state | Current use |
|---|---|---|---|---|
| ASSET-007 | Owner-selected speaker reference originating in MARK 37 JARVIS | Private owner-controlled local storage only; never commit media, private transcript, key, embeddings or generated private WAV | JARVIS's consolidated Main Assistant Voice Module and Voice Kit README record an owner attestation dated 2026-12-25; an older ASSET-007-VOICE-REFERENCE.md still says permission is unconfirmed. See the reconciliation note. Independent identity/permission verification is not claimed here. | Reference-conditioned experiment only after prerequisite checks |

No source recording, reference transcript, speaker embedding, encryption payload or generated voice sample is included in this repository. A test fixture is not an owner voice recording. A reference recording is not a TTS model.

## Current private intake status
A single private intake session has been prepared locally as four VAD windows totaling 34.29 seconds; transcript annotation remains pending and the pilot is not training-ready. No source recording, derived audio, exact transcript, speaker embedding, encryption payload or generated voice sample is included in this repository.

## Transcript update — 2026-12-26
A provisional Hindi/Hinglish transcript draft has been attached to the four clips in the owner's private local package from wording previously supplied by the owner. It has not been acoustically checked in this run; every entry remains unverified. The public repository contains neither the transcript text nor any recording media. Verified training-label text remains empty.


## Hindi-female training source and target separation — DEC-019

| Asset ID | Description | Storage / licence | Current use |
|---|---|---|---|
| DATASET-RASA-HI-F | AI4Bharat Rasa Hindi female neutral-speech subset, pinned revision 632f55c7ac590219d41cd7adffce5b440e4604f5 | Local-only after gated access acceptance; CC-BY-4.0 attribution required | First Hindi-female baseline corpus; not ASSET-007 |
| ASSET-007 | Owner identifies uploaded reference as female Hindi; approximately 36.6 seconds | Private owner storage; never commit media/transcript/embeddings | Target identity for later separate adaptation; insufficient by itself for scratch training |

The source speaker, ASSET-007 and their transcripts must remain separate speaker records. Dataset access is blocked until the owner accepts Rasa's gated conditions and authenticates locally.


## R5 evidence reconciliation — 2026-12-26

The newest private R5 manifest supersedes the earlier v0.3/v0.4 annotation snapshot: all four VAD phrases are marked reviewed at phrase level. The 101 word timestamps are estimated/not-for-training; all train/validation/test splits remain excluded. Permission is user-attested, not independently verified. The 34.29-second one-session intake is not training-ready. See [Private Dataset Preparation](../VOICE/PRIVATE_DATASET_PREPARATION.md).

## CHI-080 asset review — 2026-12-26

No audio, transcript, speaker reference, embedding, checkpoint, model weight or other private asset was introduced or changed by the INR normalization correction. All private voice assets remain outside Git.

## CHI-081 asset review — 2026-12-26

No audio, transcript, speaker reference, embedding, checkpoint, model weight or other private asset was introduced or changed by the INR normalization correction. All private voice assets remain outside Git.
## CHI-081 asset review — 2026-12-26

No audio, transcript, speaker reference, embedding, checkpoint, model weight or other private asset was introduced or changed by the negative INR precision correction. Private voice assets remain outside Git.
