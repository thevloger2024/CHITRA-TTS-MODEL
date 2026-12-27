#!/usr/bin/env python3
"""Train Hindi-female neutral VITS from random initialization, locally."""
from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import random
import sys
from pathlib import Path

from chitra_tts.training_compat import (
    CPU_SMOKE_MAX_EVAL_SAMPLES,
    CPU_SMOKE_MAX_TRAIN_SAMPLES,
    GPU_SMOKE_DEFAULT_BATCH_SIZE,
    GPU_SMOKE_MAX_BATCH_SIZE,
    GPU_SMOKE_MAX_EVAL_SAMPLES,
    GPU_SMOKE_MAX_TRAIN_SAMPLES,
    limit_cpu_smoke_samples,
    limit_gpu_smoke_samples,
    require_cpu_smoke_settings,
    require_gpu_smoke_settings,
    require_tts_022_python,
)
from chitra_tts.local_io import write_file_exclusively
from chitra_tts.rasa_dataset import (
    RasaDatasetValidationError,
    validate_rasa_hindi_female_dataset,
)
from chitra_tts.language.hindi_inventory import (
    HINDI_TRAINING_CHARACTERS,
    missing_training_characters,
)
from chitra_tts.tokenizer_validation import (
    TokenizerPreflightError,
    validate_tokenizer_splits,
)

SPECIAL_TOKENS = ("_", "~", "^", "<BLNK>")
VITS_SMOKE_SENTENCES = (
    "नमस्ते, आज हम हिंदी में बात करेंगे।",
    "कृपया हर शब्द साफ़ और स्वाभाविक ढंग से बोलिए।",
    "क़लम, ख़बर, ग़ज़ल, ज़रूरत, फ़ोन और पढ़ाई।",
    "क्षमा, त्रिकोण, ज्ञान और श्रद्धा।",
)


def read_meta(path: Path) -> list[str]:
    if not path.is_file():
        raise SystemExit("Missing metadata: " + str(path))
    result: list[str] = []
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        columns = line.split("|", 2)
        if len(columns) != 3 or not columns[0] or not columns[2]:
            raise SystemExit("Invalid metadata line " + str(line_no) + " in " + str(path))
        result.append(columns[2])
    return result


def require_supported_python(version_info: tuple[int, ...]) -> None:
    """Fail early when the pinned legacy Coqui recipe runs on unsupported Python."""
    if tuple(version_info[:2]) not in {(3, 10), (3, 11)}:
        raise SystemExit(
            "The pinned TTS==0.22.0 VITS recipe requires Python 3.10 or 3.11. "
            "Create a separate .venv-vits; keep the Python 3.12 .venv-training "
            "for contract tests and preparation tools."
        )


def require_pinned_coqui_version() -> None:
    try:
        installed = importlib.metadata.version("TTS")
    except importlib.metadata.PackageNotFoundError as exc:
        raise SystemExit("Pinned TTS==0.22.0 is not installed in this environment.") from exc
    if installed != "0.22.0":
        raise SystemExit(
            "This tokenizer preflight is pinned to TTS==0.22.0; "
            "the installed TTS distribution version does not match."
        )


def _read_and_validate_dataset(dataset_dir: Path) -> tuple[dict[str, list[str]], dict[str, object]]:
    try:
        report = validate_rasa_hindi_female_dataset(dataset_dir)
    except RasaDatasetValidationError as exc:
        raise SystemExit("Dataset integrity validation failed: " + str(exc)) from exc
    splits = {
        "train": read_meta(dataset_dir / "metadata_train.csv"),
        "validation": read_meta(dataset_dir / "metadata_validation.csv"),
        "test": read_meta(dataset_dir / "metadata_test.csv"),
    }
    for split_name, texts in splits.items():
        if not texts:
            raise SystemExit(split_name + " metadata must not be empty.")
        for line_number, text in enumerate(texts, 1):
            missing = missing_training_characters(text)
            if missing:
                # Never include transcript text in this diagnostic.
                codepoints = ", ".join(f"U+{ord(char):04X}" for char in missing)
                raise SystemExit(
                    f"{split_name} line {line_number} has unsupported grapheme code points: {codepoints}"
                )
    return splits, report


RESUME_STATE_FILE = "chitra_training_state.json"
DATASET_FINGERPRINT_FILES = (
    "import_summary.json",
    "manifest.jsonl",
    "metadata_train.csv",
    "metadata_validation.csv",
    "metadata_test.csv",
)
DEFAULT_TRAINING_SETTINGS = {"epochs": 1000, "batch_size": 12, "seed": 20261226}


def dataset_fingerprint(dataset_dir: str | Path) -> str:
    """Hash the pinned dataset summary, manifest and all split metadata for resume."""
    root = Path(dataset_dir).expanduser().resolve(strict=True)
    if not root.is_dir():
        raise SystemExit("Dataset fingerprint path must be a directory.")
    digest = hashlib.sha256()
    for name in DATASET_FINGERPRINT_FILES:
        path = root / name
        if path.is_symlink() or not path.is_file():
            raise SystemExit(f"Resume fingerprint input is missing or unsafe: {name}")
        try:
            content = path.read_bytes()
        except OSError as exc:
            raise SystemExit(f"Cannot read dataset fingerprint input: {name}") from exc
        digest.update(name.encode("utf-8") + b"\0")
        digest.update(hashlib.sha256(content).digest())
    return digest.hexdigest()


def validate_resume_run(
    run_dir: str | Path,
    current_dataset_fingerprint: str,
    requested_settings: dict[str, int | None] | None = None,
) -> dict[str, object]:
    """Only resume a CHITRA run with a matching dataset, settings and checkpoint."""
    candidate = Path(run_dir).expanduser()
    if candidate.is_symlink():
        raise SystemExit("Refusing to resume through a symbolic-link run directory.")
    try:
        root = candidate.resolve(strict=True)
    except (OSError, RuntimeError) as exc:
        raise SystemExit("Resume run directory does not exist.") from exc
    if not root.is_dir():
        raise SystemExit("Resume path must be an existing training-run directory.")

    config_path = root / "config.json"
    state_path = root / RESUME_STATE_FILE
    result_path = root / "training_result.json"
    for path, label in (
        (config_path, "config.json"),
        (state_path, RESUME_STATE_FILE),
    ):
        if path.is_symlink() or not path.is_file():
            raise SystemExit(f"Resume is blocked: {label} is missing or unsafe.")
    if result_path.exists():
        raise SystemExit("This training run is already finalized; it cannot be resumed in-place.")

    checkpoints = [
        path for path in root.rglob("*.pth")
        if path.is_file() and not path.is_symlink()
    ]
    if not checkpoints:
        raise SystemExit("Resume is blocked: no saved .pth checkpoint exists in this run directory.")

    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
        state = json.loads(state_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise SystemExit("Resume config or state file is unreadable.") from exc
    if not isinstance(config, dict) or not isinstance(state, dict):
        raise SystemExit("Resume config and state must be JSON objects.")
    if state.get("schema_version") != 1:
        raise SystemExit("Unsupported CHITRA training-resume manifest version.")
    if state.get("dataset_fingerprint") != current_dataset_fingerprint:
        raise SystemExit(
            "Resume dataset fingerprint mismatch. Re-import/verify the original dataset "
            "or start a fresh training run; changed data cannot be resumed."
        )
    settings = state.get("training_settings")
    if not isinstance(settings, dict):
        raise SystemExit("Resume training settings are missing.")
    for key in DEFAULT_TRAINING_SETTINGS:
        if not isinstance(settings.get(key), int) or settings[key] < 1:
            raise SystemExit(f"Resume manifest has an invalid {key} value.")
        config_key = "training_seed" if key == "seed" else key
        if config.get(config_key) != settings[key]:
            raise SystemExit(f"Resume config does not match the recorded {key} setting.")
    requested_settings = requested_settings or {}
    for key, requested in requested_settings.items():
        if requested is not None and requested != settings.get(key):
            raise SystemExit(
                f"Resume {key} must match the original run ({settings.get(key)}); "
                "start a new run to change training settings."
            )
    return state


def _write_json_exclusively(path: Path, value: dict[str, object]) -> None:
    payload = json.dumps(value, indent=2, ensure_ascii=False).encode("utf-8") + b"\n"
    write_file_exclusively(path, lambda stream: stream.write(payload))


def main() -> int:
    require_supported_python(sys.version_info)
    try:
        require_tts_022_python(sys.version_info)
    except RuntimeError as exc:
        raise SystemExit(str(exc)) from exc

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset-dir", type=Path, default=Path("private_voice/rasa_hindi_female"))
    parser.add_argument("--output-dir", type=Path, default=None, help="Empty base folder for a new run.")
    parser.add_argument(
        "--continue-path", "--resume-from", dest="continue_path", type=Path,
        help="Resume an interrupted run from its exact folder containing config.json and checkpoints.",
    )
    parser.add_argument("--epochs", type=int, default=None)
    parser.add_argument("--batch-size", type=int, default=None)
    parser.add_argument("--seed", type=int, default=None)
    parser.add_argument("--allow-cpu", action="store_true")
    parser.add_argument(
        "--gpu-smoke",
        action="store_true",
        help=(
            "Run a bounded one-epoch CUDA-only Rasa pipeline smoke test "
            "(16 train / 4 validation samples maximum)."
        ),
    )
    parser.add_argument(
        "--validate-tokenizer-only",
        action="store_true",
        help="Validate all local dataset splits and fixed Hindi prompts; do not import audio or start training.",
    )
    args = parser.parse_args()

    for name in ("epochs", "batch_size", "seed"):
        value = getattr(args, name)
        if value is not None and value < 1:
            raise SystemExit(name + " must be positive.")
    if args.continue_path is not None and args.validate_tokenizer_only:
        raise SystemExit("--validate-tokenizer-only cannot be combined with --continue-path.")
    if args.gpu_smoke:
        if args.validate_tokenizer_only:
            raise SystemExit("--gpu-smoke cannot be combined with --validate-tokenizer-only.")
        if args.allow_cpu:
            raise SystemExit("--gpu-smoke cannot be combined with --allow-cpu.")
        if args.continue_path is None and args.output_dir is None:
            raise SystemExit(
                "--gpu-smoke requires an explicit --output-dir outside the Git checkout."
            )
        if args.epochs is not None and args.epochs != 1:
            raise SystemExit("--gpu-smoke is limited to exactly --epochs 1.")
        if args.batch_size is not None and not 1 <= args.batch_size <= GPU_SMOKE_MAX_BATCH_SIZE:
            raise SystemExit(
                f"--gpu-smoke requires --batch-size between 1 and {GPU_SMOKE_MAX_BATCH_SIZE}."
            )

    splits, dataset_report = _read_and_validate_dataset(args.dataset_dir)
    current_fingerprint = dataset_fingerprint(args.dataset_dir)
    requested_settings = {
        "epochs": args.epochs, "batch_size": args.batch_size, "seed": args.seed,
    }
    resume_state = None
    if args.continue_path is not None:
        resume_state = validate_resume_run(
            args.continue_path, current_fingerprint, requested_settings
        )
        recorded_mode = resume_state.get("experiment_mode", "standard")
        requested_mode = "gpu_smoke" if args.gpu_smoke else "standard"
        if recorded_mode != requested_mode:
            raise SystemExit(
                "Resume experiment mode mismatch. A GPU-smoke run must be resumed "
                "with --gpu-smoke; a standard run must be resumed without it."
            )
        training_settings = resume_state["training_settings"]
        output_base = args.continue_path.expanduser().resolve()
        if args.output_dir is not None and args.output_dir.expanduser().resolve() != output_base:
            raise SystemExit("--output-dir must point to the same folder as --continue-path.")
    else:
        if args.gpu_smoke:
            training_settings = {
                "epochs": args.epochs if args.epochs is not None else 1,
                "batch_size": (
                    args.batch_size
                    if args.batch_size is not None
                    else GPU_SMOKE_DEFAULT_BATCH_SIZE
                ),
                "seed": (
                    args.seed
                    if args.seed is not None
                    else DEFAULT_TRAINING_SETTINGS["seed"]
                ),
            }
        else:
            training_settings = {
                key: (value if value is not None else DEFAULT_TRAINING_SETTINGS[key])
                for key, value in requested_settings.items()
            }
        output_base = (args.output_dir or Path("training/output/chitra_hi_female_vits")).expanduser()
        if output_base.exists() and any(output_base.iterdir()):
            raise SystemExit("Training output base already contains files; choose a fresh --output-dir.")

    if args.gpu_smoke:
        if not output_base.is_absolute():
            raise SystemExit("--gpu-smoke requires an absolute private --output-dir path.")
        if output_base.is_symlink():
            raise SystemExit("--gpu-smoke refuses a symbolic-link output directory.")
        repo_root = Path(__file__).resolve().parents[3]
        resolved_output = output_base.expanduser().resolve()
        try:
            resolved_output.relative_to(repo_root)
        except ValueError:
            output_base = resolved_output
        else:
            raise SystemExit(
                "--gpu-smoke output must be outside the Git checkout so checkpoints "
                "cannot be committed accidentally."
            )

    require_pinned_coqui_version()

    try:
        from TTS.tts.utils.text.characters import Graphemes
        from TTS.tts.utils.text.tokenizer import TTSTokenizer
    except ImportError as exc:
        raise SystemExit("Install training/requirements-training.txt in Python 3.10 or 3.11 first.") from exc

    # Keep punctuation in the single configured character alphabet; do not add
    # it a second time via CharactersConfig.punctuations. VITS 0.22.0 defaults
    # add_blank=True, so an explicit in-range blank symbol is mandatory.
    coqui_characters = Graphemes(
        characters=HINDI_TRAINING_CHARACTERS,
        punctuations="",
        pad="_",
        eos="~",
        bos="^",
        blank="<BLNK>",
        is_unique=True,
        is_sorted=True,
    )
    tokenizer = TTSTokenizer(
        use_phonemes=False,
        text_cleaner=None,
        characters=coqui_characters,
        phonemizer=None,
        add_blank=True,
        use_eos_bos=False,
    )
    try:
        tokenizer_report = validate_tokenizer_splits(
            tokenizer,
            splits,
            smoke_sentences=VITS_SMOKE_SENTENCES,
            expected_characters=HINDI_TRAINING_CHARACTERS,
            required_special_tokens=SPECIAL_TOKENS,
        )
    except TokenizerPreflightError as exc:
        raise SystemExit("Coqui tokenizer OOV preflight failed: " + str(exc)) from exc

    print("Coqui TTS 0.22.0 tokenizer preflight passed:",
          json.dumps(tokenizer_report, ensure_ascii=False))
    if args.validate_tokenizer_only:
        print("Validation-only mode: audio samples were not passed to a trainer and training did not start.")
        return 0


    try:
        import numpy as np
        import torch
        from trainer import Trainer, TrainerArgs
        from TTS.tts.configs.shared_configs import BaseDatasetConfig, CharactersConfig
        from TTS.tts.configs.vits_config import VitsConfig
        from TTS.tts.datasets import load_tts_samples
        from TTS.tts.models.vits import Vits, VitsAudioConfig
        from TTS.utils.audio import AudioProcessor
    except ImportError as exc:
        raise SystemExit("Install training/requirements-training.txt in Python 3.10 or 3.11 first.") from exc

    # Recreate the trainer's exact config-driven Coqui tokenizer, validate it
    # again, and size the VITS embedding from the actual vocabulary. This
    # prevents the stock num_chars=100 default from clipping a larger Hindi set.
    data_config = BaseDatasetConfig(
        formatter="ljspeech",
        dataset_name="rasa_hi_female_neutral",
        meta_file_train="metadata_train.csv",
        meta_file_val="metadata_validation.csv",
        path=str(args.dataset_dir.resolve()),
        language="hi",
    )
    character_config = CharactersConfig(
        characters=HINDI_TRAINING_CHARACTERS,
        punctuations="",
        pad="_",
        eos="~",
        bos="^",
        blank="<BLNK>",
        is_unique=True,
        is_sorted=True,
    )
    config = VitsConfig(
        audio=VitsAudioConfig(
            sample_rate=22050,
            win_length=1024,
            hop_length=256,
            num_mels=80,
            mel_fmin=0,
            mel_fmax=None,
        ),
        characters=character_config,
        add_blank=True,
        enable_eos_bos_chars=False,
        run_name="chitra-hi-female-vits-from-scratch",
        batch_size=training_settings["batch_size"],
        eval_batch_size=max(1, training_settings["batch_size"] // 2),
        batch_group_size=5,
        num_loader_workers=4,
        num_eval_loader_workers=2,
        run_eval=True,
        test_delay_epochs=-1,
        epochs=training_settings["epochs"],
        training_seed=training_settings["seed"],
        text_cleaner=None,
        use_phonemes=False,
        use_speaker_embedding=False,
        compute_input_seq_cache=True,
        print_step=25,
        print_eval=True,
        mixed_precision=False,
        output_path=str(output_base.resolve()),
        datasets=[data_config],
        cudnn_benchmark=False,
        test_sentences=[[sentence] for sentence in VITS_SMOKE_SENTENCES],
    )
    configured_tokenizer, config = TTSTokenizer.init_from_config(config)
    try:
        configured_report = validate_tokenizer_splits(
            configured_tokenizer,
            splits,
            smoke_sentences=VITS_SMOKE_SENTENCES,
            expected_characters=HINDI_TRAINING_CHARACTERS,
            required_special_tokens=SPECIAL_TOKENS,
        )
    except TokenizerPreflightError as exc:
        raise SystemExit("VitsConfig tokenizer OOV preflight failed: " + str(exc)) from exc
    if configured_report != tokenizer_report:
        raise SystemExit("Direct and VitsConfig tokenizer reports differ; training is blocked.")
    config.model_args.num_chars = configured_report["vocab_size"]

    cuda_available = bool(torch.cuda.is_available())
    if args.gpu_smoke:
        try:
            require_gpu_smoke_settings(
                cuda_available=cuda_available,
                allow_cpu=args.allow_cpu,
                epochs=training_settings["epochs"],
                batch_size=training_settings["batch_size"],
            )
        except RuntimeError as exc:
            raise SystemExit(str(exc)) from exc

    try:
        require_cpu_smoke_settings(
            cuda_available=cuda_available,
            allow_cpu=args.allow_cpu,
            epochs=training_settings["epochs"],
            batch_size=training_settings["batch_size"],
        )
    except RuntimeError as exc:
        raise SystemExit(str(exc)) from exc

    random.seed(training_settings["seed"])
    np.random.seed(training_settings["seed"])
    torch.manual_seed(training_settings["seed"])
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(training_settings["seed"])
    # Keep the diagnostic smoke deterministic and easy to compare; AMP remains
    # enabled for an ordinary CUDA training run as before.
    config.mixed_precision = bool(cuda_available and not args.gpu_smoke)

    ap = AudioProcessor.init_from_config(config)
    train_samples, eval_samples = load_tts_samples(data_config, eval_split=True)
    if not train_samples or not eval_samples:
        raise SystemExit("Coqui could not load train and validation samples.")

    if args.gpu_smoke:
        train_samples, eval_samples = limit_gpu_smoke_samples(train_samples, eval_samples)
    else:
        train_samples, eval_samples = limit_cpu_smoke_samples(
            train_samples,
            eval_samples,
            cuda_available=cuda_available,
        )
    if not train_samples or not eval_samples:
        raise SystemExit("The selected training/validation smoke samples are empty.")
    if args.gpu_smoke:
        print(
            "CUDA GPU smoke cap applied:",
            f"train={len(train_samples)}/{GPU_SMOKE_MAX_TRAIN_SAMPLES},",
            f"validation={len(eval_samples)}/{GPU_SMOKE_MAX_EVAL_SAMPLES},",
            f"epochs={training_settings['epochs']},",
            f"batch_size={training_settings['batch_size']},",
            "mixed_precision=False",
        )
        print("This is a pipeline smoke test, not a speech-quality evaluation.")
    elif not cuda_available:
        print(
            "CPU smoke sample cap applied:",
            f"train={len(train_samples)}/{CPU_SMOKE_MAX_TRAIN_SAMPLES},",
            f"validation={len(eval_samples)}/{CPU_SMOKE_MAX_EVAL_SAMPLES}",
        )
    used_sample_counts = {
        "train": len(train_samples),
        "validation": len(eval_samples),
    }

    # New runs start from random initialization; resumed runs restore the
    # exact existing Trainer output directory via TrainerArgs.continue_path.
    output_base.mkdir(parents=True, exist_ok=True)
    model = Vits(config, ap, configured_tokenizer, speaker_manager=None)
    trainer_args = TrainerArgs(
        continue_path=str(args.continue_path.expanduser().resolve()) if args.continue_path else ""
    )
    trainer = Trainer(
        trainer_args,
        config,
        str(output_base.resolve()),
        model=model,
        train_samples=train_samples,
        eval_samples=eval_samples,
        parse_command_line_args=False,
    )
    run_dir = Path(trainer.output_path).expanduser().resolve()
    if args.continue_path is not None:
        if run_dir != args.continue_path.expanduser().resolve():
            raise SystemExit("Coqui Trainer did not restore the requested run directory.")
    else:
        state = {
            "schema_version": 1,
            "dataset": dataset_report["dataset"],
            "dataset_revision": dataset_report["revision"],
            "dataset_license": dataset_report["license"],
            "dataset_fingerprint": current_fingerprint,
            "training_settings": training_settings,
            "experiment_mode": "gpu_smoke" if args.gpu_smoke else "standard",
            "gpu_smoke_sample_limits": (
                {"train": GPU_SMOKE_MAX_TRAIN_SAMPLES, "validation": GPU_SMOKE_MAX_EVAL_SAMPLES}
                if args.gpu_smoke else None
            ),
            "voice_identity": "Rasa Hindi female-neutral baseline; not ASSET-007",
            "resume_method": "TrainerArgs.continue_path",
        }
        _write_json_exclusively(run_dir / RESUME_STATE_FILE, state)
    print(
        "Resuming the existing VITS run." if args.continue_path
        else "VITS from random initialization. No pretrained checkpoint.",
        "CUDA:", torch.cuda.is_available(),
    )
    if torch.cuda.is_available():
        print("GPU:", torch.cuda.get_device_name(0))
    trainer.fit()

    checkpoints = sorted(path for path in run_dir.rglob("*.pth") if path.is_file())
    if not checkpoints:
        raise SystemExit("Training ended without producing a checkpoint.")
    summary = json.loads((args.dataset_dir / "import_summary.json").read_text(encoding="utf-8"))
    result = {
        "model": "VITS",
        "training": "from_random_initialization",
        "dataset": summary["dataset"],
        "dataset_revision": summary["revision"],
        "dataset_license": summary["license"],
        "language": "Hindi",
        "speaker_gender": "female",
        "style": "neutral",
        "sample_rate": 22050,
        "epochs_requested": training_settings["epochs"],
        "batch_size": training_settings["batch_size"],
        "seed": training_settings["seed"],
        "resumed_existing_run": bool(args.continue_path),
        "experiment_mode": "gpu_smoke" if args.gpu_smoke else "standard",
        "samples_used": used_sample_counts,
        "gpu_smoke_sample_limits": (
            {"train": GPU_SMOKE_MAX_TRAIN_SAMPLES, "validation": GPU_SMOKE_MAX_EVAL_SAMPLES}
            if args.gpu_smoke else None
        ),
        "dataset_fingerprint": current_fingerprint,
        "vocabulary_size": configured_report["vocab_size"],
        "tokenizer_preflight": configured_report,
        "checkpoints": [str(path.relative_to(run_dir)) for path in checkpoints],
        "voice_identity_note": "Rasa source voice, not ASSET-007; adapt separately after sufficient verified target audio.",
    }
    _write_json_exclusively(run_dir / "training_result.json", result)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
