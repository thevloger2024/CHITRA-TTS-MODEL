# Hindi-only female model training

Decision: DEC-019.

Owner direction dated 2026-12-26: first deliverable is one Hindi-only female voice model. English and other languages are deferred. The uploaded 36.6-second clip is identified by the owner as female. Runtime synthesis must remain local/offline; no hosted speech API.

## Selected first training path

- VITS from random initialization using local Coqui TTS 0.22.0.
- AI4Bharat Rasa, Hindi config; female + neutral rows only.
- Dataset licence CC-BY-4.0. Hugging Face file access is gated and requires the owner to accept dataset conditions.
- Pinned revision: 632f55c7ac590219d41cd7adffce5b440e4604f5.
- Rasa speaker is not ASSET-007. First checkpoint is a Hindi-female baseline, not an owner voice clone.
- Male, English, multilingual and expressive voice training are outside this first milestone.

## Import facts and blocker

Rasa card reports 27.05 hours / 15,107 Hindi-female utterances across the Hindi female data. Hindi configuration has text, gender, style and audio fields, with train and test splits. Importer filters female-neutral, creates deterministic validation from train and preserves official test. Exact neutral-only counts are measured during import.

Raw audio download is gated. Public metadata is visible, but audio files require owner login, acceptance of conditions and a local HF_TOKEN. Import is not complete until authenticated download succeeds.

## Hindi-only training text

The private importer normalizes each Hindi transcript into its spoken form before it writes metadata. Devanagari and ASCII numerals, dates, times, currency and percentages are expanded into Hindi words. Latin-script words and other writing systems are rejected. The VITS character alphabet excludes English letters and ASCII digits; model input uses the normalized Devanagari transcript.

## Hindi writing-system coverage

hindi_inventory.py covers core vowels/consonants, matras, nukta forms, nasal/breath marks, Devanagari digits and common conjuncts. Extended Sanskrit vowels are code-point coverage only. The recording-script utility creates a barakhadi matrix. Tokenizer coverage does not prove acoustic learning; difficult letters require recorded examples and held-out pronunciation tests.

## ASSET-007 identity

Owner identifies the uploaded source as female Hindi. Its duration and unverified transcript are not enough for robust single-speaker TTS from scratch. Keep it private and separate. Obtain substantially more clean, varied, sentence-aligned recordings from the same consenting speaker; verify every transcript and reserve session-disjoint evaluation audio. Adapt ASSET-007 separately, without mixing speaker IDs.

## Completion status

- Model direction and reproducible scripts: added in this feature branch.
- Rasa gated access: blocked until owner accepts conditions and authenticates.
- Raw audio import: not yet verified.
- VITS checkpoint: not trained.
- ASSET-007 adaptation: blocked pending more verified same-speaker audio.
- Real synthesis/listening/held-out metrics/Android offline inference: not tested.


## Local inference backend status — 2026-12-26

A local Coqui TTS 0.22.0 VITS adapter is available in the CHITRA feature branch. It is designed to load only a separately approved ASSET-007 Hindi checkpoint with a local permission declaration and verified artifact manifest. It does not load the Rasa female-neutral baseline as ASSET-007. The Rasa baseline training route and the ASSET-007 target-speaker route remain separate.

The adapter's contract tests pass using a fake synthesizer. This is not a Rasa model training result, an ASSET-007 model checkpoint, or proof of real synthesis. The training process remains gated on the accepted gated-corpus access conditions, local import, complete train/validation/test split and successful trainer run. ASSET-007 adaptation remains blocked by insufficient verified same-speaker audio and rights evidence.
## Mandatory local dataset preflight

Before Coqui/PyTorch is imported, the trainer now calls the dependency-free
`validate_rasa_hindi_female_dataset()` gate. It checks the pinned dataset
revision and licence, female/neutral/Hindi provenance tags, every JSONL manifest
record, one-to-one split membership, metadata text equality, held-out test
separation, safe WAV paths, WAV SHA-256 digests and 22,050 Hz mono PCM-16 audio.
Latin/English letters are rejected from both imported transcripts and the
training package. A partial import, edited metadata file, replaced WAV or
manifest mismatch stops training before model initialization.

After accepting the Rasa dataset conditions in your own Hugging Face account
and configuring `HF_TOKEN` locally, run the importer in a private local
environment. Then run the trainer's preflight as part of the training command.
The token and private corpus must never be committed or shared. The integrity
tests use generated temporary WAV fixtures only; they do not contain Rasa or
ASSET-007 recordings.


## Current source verification — 2026-12-26

The Rasa importer, spoken-Hindi text normalizer, dataset integrity validator and VITS training entry point are in main. The local ASSET-007 Coqui VITS inference adapter is also merged as software infrastructure; it does not create the baseline model or train ASSET-007.

GitHub Actions run #147: Python 3.10 — 184/184 PASS; Python 3.12 — 184/184 PASS. Package metadata install, compile and dependency-free unit tests all succeeded.

This does not mean the gated Rasa corpus was imported or that training/inference has run. The owner must accept the dataset conditions within their own account, set `HF_TOKEN` locally, complete a full import, and verify the resulting manifest. Never paste tokens or private audio into chat or Git.

## Interrupted-run recovery

The trainer now records a dataset fingerprint and training configuration in `chitra_training_state.json`. To continue, pass `--continue-path` with the exact Coqui run directory containing `config.json` and a saved checkpoint. It refuses changed manifest/split metadata, changed epochs/batch-size/seed, missing checkpoints and completed runs. See [the local training runbook](../../prototype/python/training/README.md#6-resume-an-interrupted-training-run).

## Baseline listening path

After a Rasa baseline checkpoint exists, use `scripts/synthesize_rasa_baseline.py` to listen to it locally. It is explicitly labelled Rasa baseline, not ASSET-007, and is not routed through the target-speaker backend. The ASSET-007 training/adaptation gates remain unchanged.
