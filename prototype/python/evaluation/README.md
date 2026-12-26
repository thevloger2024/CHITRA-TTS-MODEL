# Hindi Evaluation Corpus

`hindi_baseline_corpus.json` is a frozen, text-only 12-case Hindi (hi-IN) evaluation input set. It contains no recordings or generated speech.

The generic Python evaluation runner accepts an injected VoiceKit-compatible backend. Current CI uses fake backends only to test corpus validation, local report creation and error handling. No real speech synthesis, Hindi pronunciation score or ASSET-007 voice-match result is claimed.
