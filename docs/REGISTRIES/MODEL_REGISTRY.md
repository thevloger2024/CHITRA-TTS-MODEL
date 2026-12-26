# Model Registry

| Model / runtime | Version or revision | Purpose | Licence / rights state | Status |
|---|---|---|---|---|
| AI4Bharat IndicF5 | Model revision fb652a96e508091045890dae5bb99fe511facbcf; source commit 13f7c4d627cc10111aea8fe9c0039462cacacdc7 | First Hindi reference-conditioned TTS candidate for ASSET-007 | Current Hub card: MIT; `gated=auto`; requires explicit speaker permission. Code, dependency, dataset, model access and redistribution rights remain separate gates. `model.safetensors` = 1,402,789,408 bytes (about 1.31 GiB). | CANDIDATE — local download and inference still pending; not approved for release |
| IndicF5 source package | Source revision 13f7c4d627cc10111aea8fe9c0039462cacacdc7 | Local Python prototype dependency | Verify current upstream source/licence/dependency closure before installation | PINNED IN SETUP SCRIPT; owner-PC installation not verified |
| Local model-integrity manifest | Schema 1; `CHITRA-MODEL-MANIFEST.json` in ignored `models/IndicF5/` | Pin repository/revision and hash config, custom model code and weights | Local SHA-256 values protect against later accidental changes; they are not publisher-signed upstream attestation | IMPLEMENTED; generated after local download only |
| Bodhan AI / AI4Bharat Indic-Speak | Hub revision 76e0814f189321efe550011850cd288dae366aad; primary `model.safetensors` = 6,601,886,504 bytes (about 6.15 GiB) | Comparison only; 22 Indian languages plus English | Current card: Indic Open Model License v1.0; `gated=auto`; base Llama 3.2, SNAC and Vocos terms also apply. Explicitly states no voice cloning and uses its own library voices. | REJECTED for ASSET-007 identity path; no fallback |
| Piper | See original assessment | Lightweight comparison only | Generic Piper voice is not ASSET-007; never an automatic fallback | NOT SELECTED |
| F5-TTS / XTTS and alternatives | Exact versions not selected | Future comparison only | Version-specific Hindi, rights, licence, size and offline/mobile checks required | NOT SELECTED |

Model weight files and the generated local integrity manifest are never stored in Git. Before any download, record exact source URL, revision, expected size, actual local SHA-256, code/weights licence, dataset terms, access conditions, required custom code and dependency versions. Never infer a user's voice rights from a model licence.

## Android deployment status
No Android export or inference runtime has been selected or verified for the complete IndicF5 graph. ONNX Runtime Mobile, LiteRT and ExecuTorch may be evaluated, but none is approved until the tokenizer/frontend, reference conditioning, model graph and audio generation all work end-to-end on the target device. No Android weights, ONNX file or quantized derivative currently exists in this repository.
