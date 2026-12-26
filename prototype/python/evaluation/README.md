# Hindi Baseline Evaluation Corpus

This directory contains a frozen neutral Hindi text set for future local evaluation.

- Language: `hi-IN` (Devanagari)
- Cases: 12
- Coverage: basic speech, aspirated consonants, conjuncts, nukta, nasalization, punctuation, dates, time, long sentences and paragraph continuity.

This is a **test input set only**. It is not a generated audio set and it does not certify model quality.

Once M3 local inference is working:
1. Generate each case with the same pinned model and the same permitted local reference.
2. Keep WAV outputs in the ignored private output directory, never in Git.
3. Review words and pronunciation for intelligibility.
4. Review naturalness/prosody.
5. Review target-speaker similarity separately.
6. Record failures and rerun after any candidate/model change.

Do not publish reference transcripts, recordings, outputs, speaker embeddings, or private listening notes.
