# CHITRA — Testing and Local Execution Runbook

**Project:** MARK 39 — CHITRA TTS MODEL  
**Snapshot:** 2026-12-26  
**Latest source verification:** GitHub Actions [run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755), testing source commit `66f3126f98bfef346f8310c0d40fbbf12894285f` — Python 3.10 and 3.12 both PASS; 216 tests on each, including editable package installation and compile. PR #75 is documentation-only and does not trigger the Python workflow.
**Latest main source verification:** GitHub Actions [run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755) — Python 3.10 and 3.12 both PASS; 216 tests on each, including editable package installation and compile.
**Latest main source verification:** [GitHub Actions run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755) — Python 3.10 and 3.12 both PASS; 216 tests on each. Run #163 logs confirm both jobs end with `OK`.
**Latest main source verification:** [GitHub Actions run #163](https://github.com/thevloger2024/CHITRA-TTS-MODEL/actions/runs/51979725755) — Python 3.10 and 3.12 both PASS; 216 tests on each. Both post-merge matrix jobs completed successfully.

## What CI verifies

The dependency-free test matrix covers:
- Hindi-only normalization, language/phoneme metadata and text contracts;
- INR rupees/paise wording, precision-preserving decimals, exactly one negative marker for negative high-precision INR, zero-padded identifiers, and zero-padded date/time normalization;
- INR rupees/paise wording, precision-preserving decimals, zero-padded identifiers, zero-padded date/time normalization, and exactly one negative marker on high-precision negative INR values;
- INR rupees/paise wording, precision-preserving decimals, zero-padded identifiers, and zero-padded date/time normalization, and exactly one negative marker on high-precision negative INR values;
- VoiceKit, inference request/lifecycle, WAV and streaming contracts;
- prosody planning and unsupported-control rejection;
- audio/reference/private-dataset helpers and Rasa dataset integrity checks;
- local Coqui VITS adapter behavior using a fake synthesizer;
- Coqui 0.22.0 tokenizer preflight contracts: OOV reporting, exact Hindi vocabulary, duplicate/extra/missing symbols, blank-token bounds, token-ID bounds and transcript-output suppression;
- synthetic model-pack creation, permission gates, path safety, atomic metadata/manifest writing, artifact hashes and manifest identity/revision checks;
- synthesis CLI input reading and exclusive-create WAV output behavior.

These tests do **not** install Coqui TTS/PyTorch, download/import gated Rasa audio, train VITS, load a real checkpoint, verify real speaker identity, produce a genuine voice sample or prove audible naturalness.

## Run the suite from the repository root

~~~powershell
python --version
python -m compileall -q prototype/python/chitra_tts prototype/python/tests prototype/python/scripts prototype/python/reference_audio.py
$env:PYTHONPATH = "prototype/python"
python -m unittest discover -s prototype/python/tests -v
~~~

The CI workflow checks Python 3.10 and 3.12. The optional Coqui TTS 0.22.0 model runtime/training recipe uses Python 3.10/3.11 in a separate environment; do not install it into the Python 3.12 tools environment.

## Local training prerequisites

1. Accept the gated Rasa dataset terms in the owner's own Hugging Face account.
2. Configure `HF_TOKEN` only in the local environment; never paste it into chat or commit it.
3. Run the pinned Rasa importer to a private output folder and reject partial imports.
4. Run the dataset integrity validator and retain its private import summary/manifest.
5. Verify licence, exact transcript, split counts, held-out test isolation, source hashes and female/neutral/Hindi filter results.
6. Install-test Python 3.10/3.11 plus Coqui TTS 0.22.0 and a matching PyTorch/TorchAudio build in a separate `.venv-vits`.
7. Confirm device readiness. The latest owner-PC report showed no NVIDIA GPU/`nvidia-smi`, no PyTorch in the current tools venv and no CUDA. CPU training remains unbenchmarked.
8. Obtain explicit experiment authorization before starting VITS training.

The Rasa baseline speaker is not ASSET-007. The target-speaker pilot remains insufficient and not training-ready.

## Local ASSET-007 model pack

The local inference adapter requires a separate, approved ASSET-007 checkpoint, VITS config, permission declaration, metadata and SHA-256 manifest. The pack creator creates metadata and manifest around existing files; it does not train or download weights. The permission declaration is owner-attested and mechanically checked, not independent rights verification.

After an approved pack and compatible local Coqui runtime exist, see [Local VITS Backend](VOICE/LOCAL_VITS_BACKEND.md) for CLI usage. The CLI:
- accepts one Hindi text input or UTF-8 text file;
- accepts an explicit CPU/CUDA device;
- writes a new WAV without overwriting an existing path;
- uses local files only and does not call hosted TTS.

## Private dataset integrity

The current ASSET-007 R5 intake passed ZIP integrity and 23/23 listed checksums. Four VAD phrases are marked phrase-reviewed. Its 101 word timestamps remain estimates/not-for-training and all train/validation/test splits remain excluded. Do not pass estimated timings to a trainer.

All source/working audio, transcripts, permission evidence, embeddings, model weights/checkpoints, tokens and generated voice samples must stay in owner-controlled private storage.


## Hindi INR correctness follow-up — CHI-081

The currency normalizer strips the sign before generic decimal wording and applies the negative marker exactly once. Regression cases cover `₹-1.234` and `₹-0.005`. PR #72 and post-merge CI run #163 passed 216 tests on Python 3.10/3.12. This verifies text normalization only, not audible TTS quality.

## Prepared Hindi request consistency

InferenceEngine delegates normalization/G2P to `VoiceKit.prepare_request()` exactly once. Complete generation and optional sync/async PCM stream providers receive `PreparedHindiRequest`, matching the stable `VoiceBackend` contract. Coqui VITS remains complete-WAV only; its stream capabilities are false and stream requests fail closed. This change is tested with fake providers, not a real model.


## Real local tokenizer preflight (gated corpus required)

After the owner has accepted the AI4Bharat Rasa dataset terms and completed the private local import, run the real preflight from `prototype/python` in the isolated Python 3.10/3.11 environment with `TTS==0.22.0` installed:

~~~powershell
.\.venv-vits\Scripts\python.exe scripts/train_hindi_female_vits.py --dataset-dir private_voice\rasa_hindi_female --validate-tokenizer-only
~~~

This checks train, validation and held-out test metadata plus the four fixed Hindi smoke prompts with the actual pinned Coqui tokenizer. It does not construct VITS, pass audio into a trainer, create a training output directory or start training. The normal CI suite uses a fake tokenizer and does not install Coqui or access the gated corpus; do not treat CI as a real local-tokenizer run.



## ASSET-007 R5 ZIP preflight

From `prototype/python` with the CHITRA package available on `PYTHONPATH`:

~~~powershell
python scripts/validate_asset007_r5_archive.py --archive "D:\\private\\ASSET_007_VOICE_DATASET_STAGING_R5.zip" --json-report "D:\\private\\asset007-r5-preflight.json"
$LASTEXITCODE
~~~

The CLI reads the ZIP in place; it does not extract, modify or upload the archive. JSON output contains aggregate counts and blocker identifiers only—no archive/member paths, transcript text, audio or arbitrary metadata labels. Exit code 0 means mechanical preflight gates pass; exit code 2 means invalid or blocked. Every report sets `training_authorized=false` and `rights_human_review_required=true`. A mechanical pass is not permission to import data, train, adapt or publish a speaker model.

The actual R5 package remains blocked by inventory mismatch, estimated/unverified word boundaries, transcript disagreements, Latin-script tokens, insufficient sessions and user-attested-only rights. The hardened checker has not yet been rerun against the real Library ZIP; the recorded figures are from the initial independent archive audit.
