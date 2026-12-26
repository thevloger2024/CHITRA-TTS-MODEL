# Private Voice Reference Storage

Keep any owner-selected ASSET-007 source recording, prepared working copy and exact reference transcript in this local folder only when needed for an explicitly approved future use.

- Never commit or upload private voice media, transcripts, derived embeddings, unlock keys or generated private speech.
- Preserve the original recording unchanged.
- A prepared reference clip is not a trained model, speaker adaptation or generated output.
- CHITRA currently has no active synthesis backend; preparing a reference does not enable speech generation.

## Local private datasets

Keep VAD segments and prepared dataset folders in this directory or another owner-controlled private location. The CLI `scripts/prepare_private_voice_dataset.py` writes a manifest, transcript template and mono 24 kHz PCM-16 clips into a new folder. Keep all audio, exact text, private audio hashes, embeddings and generated speech local. `.gitignore` ignores everything here except this README.

A transcript is eligible for dataset manifest inclusion only after a human checks it against the exact clip and marks it `verified: true`. VAD windows are not sentence alignment. Dataset preparation does not authorize speaker cloning, adaptation or training. CHITRA still has no active model candidate or synthesis backend.
