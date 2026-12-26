# CHITRA Local VITS Backend

**Project:** MARK 39 — CHITRA TTS MODEL  
**State:** Adapter, model-pack helper and CLI implemented; real ASSET-007 inference remains BLOCKED.

## What exists

- `prototype/python/chitra_tts/backends/coqui_vits.py`: optional local Coqui TTS 0.22.0 adapter.
- `prototype/python/scripts/create_local_vits_model_pack.py`: creates local metadata and SHA-256 manifest around an existing checkpoint/config/permission declaration. It does not train, download or create model weights.
- `prototype/python/templates/voice-permission.template.json`: permission declaration template; all permission values default to false.
- `prototype/python/scripts/synthesize_hindi.py`: local Hindi WAV CLI.
- Fake-synthesizer tests verify the provider contract and test-only WAV packaging.

The code does not constitute a trained checkpoint. No ASSET-007 VITS model pack is present, the Coqui runtime has not been installation-tested on the owner PC, and no genuine CHITRA-generated WAV exists.

## Accepted model pack

Keep the pack outside Git in owner-controlled private storage:

~~~text
ASSET-007-vits/
├── config.json
├── best_model.pth
├── voice-permission.json
├── model-metadata.json
└── model-manifest.json
~~~

Requirements:
- VITS, local checkpoint created by a separately authorized ASSET-007 training/adaptation process;
- language hi-IN, Devanagari character input and `use_phonemes=false`;
- voice identity declaration ASSET-007;
- Coqui TTS 0.22.0;
- WAV sample rate consistent with the VITS config;
- model metadata revision exactly matches the artifact manifest revision;
- manifest covers config, checkpoint, permission declaration and metadata, with sizes and SHA-256 values.

The Rasa female-neutral baseline is a different speaker and is not accepted as ASSET-007.

## Permission declaration — important limitation

The template includes:
- `owner_attested`;
- `training_use_authorized`;
- `inference_use_authorized`;
- a SHA-256 reference to private permission evidence.

The adapter requires all flags to be true and the evidence hash to be a valid 64-character SHA-256 string. The software checks the declaration and its local manifest. **It cannot independently verify the underlying consent document, legal rights, speaker identity or that the checkpoint acoustically matches ASSET-007.** The owner must review and retain the private evidence; a boolean flag is not proof.

## Create a local model pack

Only after an authorized ASSET-007 checkpoint, config and permission declaration already exist:

~~~powershell
python scripts/create_local_vits_model_pack.py --model-dir "D:\private\chitra\ASSET-007-vits" --revision "asset007-vits-r1"
~~~

The script uses local files only, rejects unsafe paths/symlinks and invalid permission/sample-rate metadata, and writes metadata/manifests through exclusive temporary files. It does not download, copy or upload weights.

## Run local synthesis

Use a compatible isolated Python 3.10/3.11 runtime with Coqui TTS 0.22.0 and matching local PyTorch/TorchAudio installed:

~~~powershell
python scripts/synthesize_hindi.py --model-dir "D:\private\chitra\ASSET-007-vits" --text-file "D:\private\chitra\input-hi.txt" --output "D:\private\chitra\output.wav" --device cpu --rate 1.0
~~~

Use `--text` for direct input or `--text-file` for UTF-8 text. The CLI creates a new WAV and refuses to overwrite an existing output path. CUDA is explicit; it fails if CUDA is unavailable and does not silently fall back to CPU.

## Current controls

| Feature | Adapter state |
|---|---|
| Speech rate | Implemented through VITS duration scaling |
| Pause placement | Inserts digital silence from the prosody plan |
| Loudness | Applies gain from the plan |
| Pitch shift | Unsupported; rejected |
| Non-neutral emotion | Unsupported by the neutral checkpoint; rejected |
| Breathing audio | Not synthesized; rejected |
| Streaming | Not implemented; stream requests are not converted to complete-WAV output |

The metadata planner is not proof that a sound is naturally expressive. Actual acoustic behavior requires a trained target checkpoint and listening review.

## Test and runtime evidence

Main GitHub Actions run #123 passed 175/175 dependency-free tests on Python 3.10 and 175/175 on Python 3.12. Tests include fake Coqui synthesizers and synthetic model-pack fixtures. They verify code contracts only; they do not import the real Coqui package, load trained weights, prove speaker identity, test offline network denial or demonstrate natural speech.

The latest recorded owner-PC preflight reports Windows 11, Python 3.12.10 tools environment, 12 logical CPU cores, 31.59 GiB RAM, 169.99 GiB free space, no NVIDIA GPU/`nvidia-smi`, no PyTorch in the current venv and no CUDA. Coqui TTS 0.22.0 requires a separate Python 3.10/3.11 environment. Windows installation and CPU performance remain unverified.


## Spoken-Hindi training text

The Rasa importer now calls `normalize_hindi_training_text()` before creating metadata. Supported numerals, dates, times, currency and punctuation are converted into spoken Devanagari Hindi. Latin/Hinglish text, other scripts and unsupported graphemes are rejected. The VITS training alphabet excludes Latin letters and ASCII digits. CI covers representative text cases; this does not prove complete spoken-form coverage or acoustic pronunciation quality.


## Authoritative current verification — 2026-12-26

Main CI run #153 passed editable package installation, compile and 191/191 tests on Python 3.10 and 191/191 on Python 3.12. Backend tests use fake synthesizers and synthetic model-pack data; no real Coqui weights or ASSET-007 checkpoint were loaded. The adapter is source-complete for its declared controls but no target pack is available. Coqui VITS does not stream and rejects streaming requests. No genuine CHITRA Hindi WAV or speaker-similarity result exists.

Do not confuse adapter software or a checksum manifest with a trained model. ASSET-007 permission metadata is a local attestation gate, not independent rights/identity verification.

 
## Current verification boundary — 2026-12-26
 
Main CI run #153 passed editable package installation, compilation and 191 tests on Python 3.10 and 191 on Python 3.12. Backend tests use fake synthesizers and synthetic model-pack data; no real Coqui weights or ASSET-007 checkpoint were loaded. The adapter is software only, no target pack is available, and Coqui VITS rejects streaming requests. No genuine CHITRA Hindi WAV or speaker-similarity result exists.
 
The permission JSON is a local owner-attestation gate, not independent proof of consent, identity or legal rights. A SHA-256 reference to private evidence does not replace source review.
