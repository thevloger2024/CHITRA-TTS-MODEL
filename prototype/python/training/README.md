# Hindi Female VITS — local training recipe

Project: MARK 39 — CHITRA TTS MODEL  
Scope: one Hindi-only, female-source, neutral-style baseline. VITS starts from random initialization. This recipe does not use a pretrained voice checkpoint and does not provide a synthesis runtime.

**Training state:** recipe/scripts are present; gated data import is not complete; training has not run; no checkpoint exists. The AI4Bharat Rasa speaker is a separate studio speaker, not ASSET-007.

## 1. Dataset access

Rasa is distributed under CC-BY-4.0 but access is gated on Hugging Face:

https://huggingface.co/datasets/ai4bharat/Rasa

Sign in, review and accept the dataset terms in your own account, create a read token and set `HF_TOKEN` locally. Never paste the token into chat or commit it.

PowerShell:
~~~powershell
$env:HF_TOKEN = "hf_your_read_token"
~~~

## 2. Use a separate training environment

The VITS recipe pins `TTS==0.22.0`, which declares Python `>=3.9,<3.12`. The user's working contract environment is Python 3.12 and must remain untouched. Create a separate Python 3.10 or 3.11 venv.

From `prototype/python`:

~~~powershell
py -0p
py -3.11 -m venv .venv-vits
.\.venv-vits\Scripts\python.exe -m pip install --upgrade pip
~~~

Install a matching PyTorch/TorchAudio build using the official selector: https://pytorch.org/get-started/locally/

- Select Windows and **CPU** for a computer with no supported NVIDIA CUDA GPU.
- Select a CUDA wheel only when a compatible NVIDIA GPU and driver are actually present.
- Do not guess or copy old CUDA install commands.
- Then install the pinned trainer:

~~~powershell
.\.venv-vits\Scripts\python.exe -m pip install -r training/requirements-training.txt
~~~

The trainer checks the Python version before loading Coqui dependencies. Python 3.12 is valid for CHITRA contracts but not for this pinned TTS 0.22.0 recipe. **Windows training installation is not yet verified by CHITRA CI.** Upstream Coqui TTS 0.22.0 documents Ubuntu testing and its PyPI classifiers list POSIX/Linux; a successful Python venv alone does not prove the full Windows training stack installs. First perform an install-only smoke check in the disposable .venv-vits environment. Do not import the whole dataset or start training until that succeeds. WSL2 Ubuntu is a possible separate environment to evaluate, not something configured by this repository.

## 3. Import the baseline corpus

Only after accepting the dataset terms and setting the local token:

Use a dedicated Python 3.10 or 3.11 environment. The pinned `TTS==0.22.0` recipe does not support Python 3.12; do not reuse the `.venv-training` environment used for Python 3.12 contract tests.

PowerShell, from `prototype/python`:

    py -0p
    py -3.11 -m venv .venv-vits
    .\.venv-vits\Scripts\python.exe -m pip install --upgrade pip

Install the matching PyTorch and TorchAudio builds using the official PyTorch selector. Choose **CPU** on a computer without an NVIDIA CUDA GPU; choose a CUDA build only when a compatible NVIDIA GPU and driver are present. Then install this recipe:

    .\.venv-vits\Scripts\python.exe -m pip install -r training/requirements-training.txt

Keep `.venv-vits` separate from `.venv-training`. Do not paste Hugging Face tokens into chat or commit them.
~~~powershell
.\.venv-vits\Scripts\python.exe scripts/import_rasa_hindi_female.py --output-dir private_voice/rasa_hindi_female
~~~

The importer pins revision `632f55c7ac590219d41cd7adffce5b440e4604f5`, filters Hindi/female/neutral records, converts audio to mono 22.05 kHz PCM-16 WAV, creates deterministic validation rows from train, preserves the official test split, and writes a manifest and per-file SHA-256 hashes. Partial imports are not trainable.

Every imported transcript is normalized into spoken Hindi before metadata is written. Devanagari/ASCII numerals, dates, times, currency and percentages are expanded into Hindi words; Latin-script text and other scripts are rejected. The VITS character inventory contains Devanagari Hindi graphemes and approved punctuation only—no English letters or ASCII digit tokens.

Before training, the trainer runs the dependency-free local dataset validator. It checks the pinned source/license/filter scope, manifest/metadata consistency, safe local paths, WAV properties, duplicate IDs/source files, exact audio hashes, Hindi-only text and nonempty train/validation/test splits. Do not edit imported files after validation; re-import to restore a trusted dataset if anything changes.

## 4. Run the real Coqui tokenizer preflight before training

After the private corpus has been imported locally and its integrity validator passes, run the tokenizer-only check in the isolated Python 3.10/3.11 environment. From `prototype/python`:

~~~powershell
.\.venv-vits\Scripts\python.exe scripts/train_hindi_female_vits.py --dataset-dir private_voice\rasa_hindi_female --validate-tokenizer-only
~~~

This checks all train, validation and held-out test transcripts and the four fixed Hindi evaluation prompts against the installed, pinned `TTS==0.22.0` tokenizer. It also verifies that the vocabulary is unique and contains exactly the approved Hindi graphemes and special symbols, that the blank token ID is inside the vocabulary, and that every generated token ID is in range. OOV diagnostics report split/line and Unicode code points only; Coqui's transcript-printing diagnostic is suppressed.

This mode reads and integrity-checks the local corpus but does not pass audio samples into the model, create the training output directory, build VITS, or start training. It requires the gated corpus to already be present locally and never downloads it. A passing dependency-free fake-tokenizer test is not a substitute for running this command with the real Coqui package and the owner-approved local corpus.

The VITS character configuration keeps punctuation inside the single Hindi character inventory (`punctuations=""`) and sets an explicit `blank="<BLNK>"` while `add_blank=True`. Before model construction, `model_args.num_chars` is set from the actual validated tokenizer vocabulary size rather than Coqui's generic default.

## 5. Train only after the gates pass

Training requires a full integrity-verified import, human review of corpus quality/transcripts, confirmed intended-use rights, a reproducible environment and a separately authorized experiment.

CUDA workstation command:

~~~powershell
.\.venv-vits\Scripts\python.exe scripts/train_hindi_female_vits.py --dataset-dir private_voice/rasa_hindi_female --output-dir training/output/chitra_hi_female_vits --epochs 1000 --batch-size 12
~~~

The latest owner-PC preflight did not find NVIDIA hardware or PyTorch. CUDA training is BLOCKED there. The trainer has an explicit CPU-only escape hatch, but CPU speed and stability on that machine have **not** been benchmarked. CPU mode is enforced in code: when CUDA is unavailable, `--allow-cpu` is accepted only with exactly `--epochs 1 --batch-size 1`, and the actual sample lists passed to Coqui Trainer are capped at 8 training and 2 validation samples. The sample selection is deterministic; CUDA runs retain all loaded samples. This is only a bounded pipeline smoke test, not a useful final model. Do not start a long CPU run.

After all dataset, permission, and run-approval gates pass, launch on a compatible CUDA workstation:

    python scripts/train_hindi_female_vits.py --dataset-dir private_voice/rasa_hindi_female --output-dir training/output/chitra_hi_female_vits --epochs 1000 --batch-size 12

A CPU-only run is an explicit experimental option, not a performance-ready path. It requires a CPU PyTorch/TorchAudio build and `--allow-cpu`; no CPU training-speed benchmark has been completed on the owner's computer. The trainer limits this smoke run to at most 8 train and 2 validation samples after the dataset loader returns its metadata list. Run it only after the full dataset is approved and imported. A CPU run does not make the CUDA gate pass.

The trainer fails closed on incomplete data, incorrect scope, unsupported characters, missing splits or an existing output path. Test data is never passed to the trainer.
## 6. Speaker identity boundary

The Rasa studio voice is not ASSET-007. A trained Rasa baseline must not be called the owner's voice. ASSET-007 adaptation needs substantially more clean, same-speaker recordings, exact human-verified transcripts, multiple recording sessions, a leakage-safe held-out split and explicit training-use rights. The existing short one-session pilot is insufficient.

All audio, manifests, transcripts, tokens and checkpoints remain in gitignored local folders. No hosted TTS API is used. Training a baseline does not automatically create a VoiceKit inference provider; that requires a separate local/offline adapter and end-to-end WAV/listening tests.

## 6. Resume an interrupted training run

A new run writes `chitra_training_state.json` beside the Coqui `config.json` and checkpoint files. The state file binds the run to the exact imported Rasa manifest and split metadata fingerprint, the pinned dataset revision/licence, and the original epochs/batch-size/seed.

Find the exact run folder containing `config.json` and the saved `.pth` checkpoint. Resume it with:

~~~powershell
.\.venv-vits\Scripts\python.exe scripts/train_hindi_female_vits.py --dataset-dir private_voice\rasa_hindi_female --continue-path "training\output\chitra_hi_female_vits\<exact-run-folder>" --allow-cpu
~~~

Use `--allow-cpu` only for a deliberate CPU smoke run; it does not make CPU training fast or production-ready. Omit it on a CUDA workstation. Do not change the dataset, epochs, batch size or seed when resuming. If any fingerprint or configuration check fails, start a new run after restoring the approved immutable dataset. A run that already has `training_result.json` is finalized and cannot be resumed in place. Coqui Trainer's `continue_path` restores the latest checkpoint from that same output folder; CHITRA does not claim the real restore path has been executed until a local Coqui smoke test passes.

## 7. Listen to the Rasa baseline (not ASSET-007)

After a training run completes and writes `training_result.json`, the separate local evaluation CLI can produce a WAV:

~~~powershell
.\.venv-vits\Scripts\python.exe scripts/synthesize_rasa_baseline.py --run-dir "training\output\chitra_hi_female_vits\<exact-run-folder>" --text "नमस्ते, आज हम हिंदी में बात करेंगे।" --output "private_voice\rasa-baseline-sample.wav" --device cpu
~~~

Use `--text-file` instead of `--text` for a UTF-8 Hindi text file. The CLI writes a new file only and refuses to overwrite. It accepts only a verified CHITRA run manifest identifying `ai4bharat/Rasa` and the Rasa-from-scratch recipe. Its output is **Rasa baseline (not ASSET-007)**. It is a local evaluation utility only, not an ASSET-007 provider or a VoiceKit/JARVIS fallback. No WAV can be generated until a real local checkpoint and compatible Coqui Synthesizer are present.

## 8. Coqui fork migration decision

`TTS==0.22.0` remains the pinned legacy training/runtime profile. The `coqui-tts` fork is a different package; migration is not a package-name substitution. Test it in a separate virtual environment and verify its model, tokenizer, VITS config, Trainer resume and Synthesizer interfaces against CHITRA before changing dependencies. Never upgrade the production/owner venv in place. See [PyPI TTS 0.22.0](https://pypi.org/project/TTS/0.22.0/) and [PyPI coqui-tts](https://pypi.org/project/coqui-tts/).


## 9. Bounded CUDA GPU smoke run

Use this only after the owner has personally accepted the Rasa dataset terms, imported the complete pinned dataset into a private local folder, passed the integrity validator and real Coqui tokenizer preflight, reviewed the transcripts and confirmed the intended training use is allowed. This is a separate Rasa studio-speaker baseline, never ASSET-007.

The opt-in --gpu-smoke mode is deliberately bounded:
- Exactly one epoch.
- Default batch size 2; accepted range 1–4.
- At most 16 training and 4 validation samples.
- Requires torch.cuda.is_available() to be true; CPU is not a fallback.
- Keeps mixed precision disabled for this diagnostic run.
- Requires an absolute output directory outside the Git checkout.
- Stores only private run/checkpoint artefacts in that local output folder.
- Can be resumed only with --gpu-smoke; the run manifest records the mode and sample limits.

From prototype/python, after the environment and dataset gates pass:

~~~powershell
.\.venv-vits\Scripts\python.exe -m chitra_tts.training_preflight --workspace . --require-cuda
.\.venv-vits\Scripts\python.exe scripts/train_hindi_female_vits.py --dataset-dir private_voice\rasa_hindi_female --output-dir "D:/private/chitra/rasa-gpu-smoke-01" --gpu-smoke
~~~

Choose a new, empty private output folder for each new run. Do not place checkpoints inside the repository. The command does not import data, accept terms, create a cloud session or select a GPU provider. A GPU visible to nvidia-smi is not enough: PyTorch must also see CUDA.

If the bounded smoke run is interrupted, resume the same run folder and keep the mode flag:

~~~powershell
.\.venv-vits\Scripts\python.exe scripts/train_hindi_female_vits.py --dataset-dir private_voice\rasa_hindi_female --continue-path "D:/private/chitra/rasa-gpu-smoke-01/<exact-run-folder>" --gpu-smoke
~~~

A successful run proves only that the selected environment can execute the bounded training loop and write a checkpoint. It does not establish useful convergence, pronunciation, naturalness, speaker similarity or training adequacy. Only after separately reviewing the checkpoint and training evidence should the owner decide whether to authorize a longer experiment.

After a real completed run writes training_result.json, use the existing scripts/synthesize_rasa_baseline.py command in section 7 to create and listen to a local sample. The output must remain labelled **Rasa baseline (not ASSET-007)**. Do not add WAV files, checkpoints, imported audio, transcripts or tokens to Git.

For Colab, Kaggle or any other hosted GPU, first review the provider's current terms, storage/retention and data-handling conditions. Do not upload the gated corpus, a Hugging Face token, private ASSET-007 recordings or checkpoints to a hosted notebook until the owner explicitly approves that provider and data path. Prefer testing the notebook environment with synthetic data first. The repository does not choose or start a hosted service.
