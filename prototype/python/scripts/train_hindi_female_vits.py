#!/usr/bin/env python3
"""Train Hindi-female neutral VITS from random initialization, locally."""
from __future__ import annotations

import argparse
import importlib.metadata
import json
import random
import sys
from pathlib import Path

from chitra_tts.training_compat import require_tts_022_python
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


def main() -> int:
    require_supported_python(sys.version_info)
    try:
        require_tts_022_python(sys.version_info)
    except RuntimeError as exc:
        raise SystemExit(str(exc)) from exc

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset-dir", type=Path, default=Path("private_voice/rasa_hindi_female"))
    parser.add_argument("--output-dir", type=Path, default=Path("training/output/chitra_hi_female_vits"))
    parser.add_argument("--epochs", type=int, default=1000)
    parser.add_argument("--batch-size", type=int, default=12)
    parser.add_argument("--seed", type=int, default=20261226)
    parser.add_argument("--allow-cpu", action="store_true")
    parser.add_argument(
        "--validate-tokenizer-only",
        action="store_true",
        help="Validate all local dataset splits and fixed Hindi prompts; do not import audio or start training.",
    )
    args = parser.parse_args()

    if args.epochs < 1 or args.batch_size < 1:
        raise SystemExit("epochs and batch-size must be positive.")

    splits, dataset_report = _read_and_validate_dataset(args.dataset_dir)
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

    if args.output_dir.exists() and any(args.output_dir.iterdir()):
        raise SystemExit("Training output already exists; choose a fresh directory.")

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
        batch_size=args.batch_size,
        eval_batch_size=max(1, args.batch_size // 2),
        batch_group_size=5,
        num_loader_workers=4,
        num_eval_loader_workers=2,
        run_eval=True,
        test_delay_epochs=-1,
        epochs=args.epochs,
        text_cleaner=None,
        use_phonemes=False,
        use_speaker_embedding=False,
        compute_input_seq_cache=True,
        print_step=25,
        print_eval=True,
        mixed_precision=False,
        output_path=str(args.output_dir.resolve()),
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

    if not torch.cuda.is_available() and not args.allow_cpu:
        raise SystemExit("CUDA GPU not found. Run on a CUDA workstation or explicitly use --allow-cpu.")

    random.seed(args.seed)
    np.random.seed(args.seed)
    torch.manual_seed(args.seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(args.seed)
    config.mixed_precision = bool(torch.cuda.is_available())

    ap = AudioProcessor.init_from_config(config)
    train_samples, eval_samples = load_tts_samples(data_config, eval_split=True)
    if not train_samples or not eval_samples:
        raise SystemExit("Coqui could not load train and validation samples.")

    # No checkpoint path or pretrained model is supplied: random initialization.
    args.output_dir.mkdir(parents=True, exist_ok=True)
    model = Vits(config, ap, configured_tokenizer, speaker_manager=None)
    trainer = Trainer(
        TrainerArgs(),
        config,
        str(args.output_dir.resolve()),
        model=model,
        train_samples=train_samples,
        eval_samples=eval_samples,
    )
    print("VITS from random initialization. No pretrained checkpoint. CUDA:", torch.cuda.is_available())
    if torch.cuda.is_available():
        print("GPU:", torch.cuda.get_device_name(0))
    trainer.fit()

    checkpoints = sorted(args.output_dir.glob("**/*.pth"))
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
        "epochs_requested": args.epochs,
        "seed": args.seed,
        "vocabulary_size": configured_report["vocab_size"],
        "tokenizer_preflight": configured_report,
        "checkpoints": [str(path.relative_to(args.output_dir)) for path in checkpoints],
        "voice_identity_note": "Rasa source voice, not ASSET-007; adapt separately after sufficient verified target audio.",
    }
    (args.output_dir / "training_result.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
