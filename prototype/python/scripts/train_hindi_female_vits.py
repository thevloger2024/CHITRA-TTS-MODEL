#!/usr/bin/env python3
"""Train Hindi-female neutral VITS from random initialization, locally."""
from __future__ import annotations
import argparse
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
    HINDI_TRAINING_CHARACTERS, TRAINING_PUNCTUATION, missing_training_characters
)
from chitra_tts.tokenizer_validation import (
    TokenizerPreflightError,
    validate_tokenizer_splits,
)

def read_meta(path: Path) -> list[str]:
    if not path.is_file():
        raise SystemExit("Missing metadata: " + str(path))
    result = []
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        columns = line.split("|", 2)
        if len(columns) != 3 or not columns[0] or not columns[2]:
            raise SystemExit("Invalid metadata line " + str(line_no) + " in " + str(path))
        result.append(columns[2])
    return result

def require_supported_python(version_info: tuple[int, ...]) -> None:
    """Fail early when the pinned legacy Coqui recipe runs on an unsupported Python."""
    if tuple(version_info[:2]) not in {(3, 10), (3, 11)}:
        raise SystemExit(
            "The pinned TTS==0.22.0 VITS recipe requires Python 3.10 or 3.11. "
            "Create a separate .venv-vits; keep the Python 3.12 .venv-training "
            "for contract tests and preparation tools."
        )


def main() -> int:
    require_supported_python(sys.version_info)
    try:
        require_tts_022_python(sys.version_info)
    except RuntimeError as exc:
        raise SystemExit(str(exc)) from exc
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dataset-dir", type=Path, default=Path("private_voice/rasa_hindi_female"))
    p.add_argument("--output-dir", type=Path, default=Path("training/output/chitra_hi_female_vits"))
    p.add_argument("--epochs", type=int, default=1000)
    p.add_argument("--batch-size", type=int, default=12)
    p.add_argument("--seed", type=int, default=20261226)
    p.add_argument("--allow-cpu", action="store_true")
    args = p.parse_args()
    try:
        validation = validate_rasa_hindi_female_dataset(args.dataset_dir)
    except RasaDatasetValidationError as exc:
        raise SystemExit("Dataset integrity validation failed: " + str(exc)) from exc
    summary_path = args.dataset_dir / "import_summary.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    print("Validated local Hindi-female dataset:", json.dumps(validation, ensure_ascii=False))
    train_texts = read_meta(args.dataset_dir / "metadata_train.csv")
    val_texts = read_meta(args.dataset_dir / "metadata_validation.csv")
    test_texts = read_meta(args.dataset_dir / "metadata_test.csv")
    if not train_texts or not val_texts or not test_texts:
        raise SystemExit("Train, validation and held-out test must all be non-empty.")
    for split_name, texts in (("train", train_texts), ("validation", val_texts), ("test", test_texts)):
        for i, text in enumerate(texts, 1):
            missing = missing_training_characters(text)
            if missing:
                raise SystemExit(split_name + " line " + str(i) + " has unsupported graphemes: " + repr(missing))
    if args.epochs < 1 or args.batch_size < 1:
        raise SystemExit("epochs and batch-size must be positive.")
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
        from TTS.tts.utils.text.tokenizer import TTSTokenizer
        from TTS.utils.audio import AudioProcessor
    except ImportError as exc:
        raise SystemExit("Install training/requirements-training.txt in Python 3.10 or 3.11 first.") from exc

    if not torch.cuda.is_available() and not args.allow_cpu:
        raise SystemExit("CUDA GPU not found. Run on a CUDA workstation or explicitly use --allow-cpu.")
    random.seed(args.seed)
    np.random.seed(args.seed)
    torch.manual_seed(args.seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(args.seed)

    data_config = BaseDatasetConfig(
        formatter="ljspeech", dataset_name="rasa_hi_female_neutral",
        meta_file_train="metadata_train.csv", meta_file_val="metadata_validation.csv",
        path=str(args.dataset_dir.resolve()), language="hi",
    )
    characters = CharactersConfig(
        characters=HINDI_TRAINING_CHARACTERS, punctuations=TRAINING_PUNCTUATION,
        pad="_", eos="~", bos="^", is_unique=True,
    )
    config = VitsConfig(
        audio=VitsAudioConfig(sample_rate=22050, win_length=1024, hop_length=256,
                              num_mels=80, mel_fmin=0, mel_fmax=None),
        characters=characters, run_name="chitra-hi-female-vits-from-scratch",
        batch_size=args.batch_size, eval_batch_size=max(1, args.batch_size // 2),
        batch_group_size=5, num_loader_workers=4, num_eval_loader_workers=2,
        run_eval=True, test_delay_epochs=-1, epochs=args.epochs,
        text_cleaner=None, use_phonemes=False, use_speaker_embedding=False,
        compute_input_seq_cache=True, print_step=25, print_eval=True,
        mixed_precision=bool(torch.cuda.is_available()), output_path=str(args.output_dir.resolve()),
        datasets=[data_config], cudnn_benchmark=False,
        test_sentences=[
            ["नमस्ते, आज हम हिंदी में बात करेंगे।"],
            ["कृपया हर शब्द साफ़ और स्वाभाविक ढंग से बोलिए।"],
            ["क़लम, ख़बर, ग़ज़ल, ज़रूरत, फ़ोन और पढ़ाई।"],
            ["क्षमा, त्रिकोण, ज्ञान और श्रद्धा।"],
        ],
    )
    # No checkpoint path or pretrained model is supplied: random initialization.
    ap = AudioProcessor.init_from_config(config)
    tokenizer, config = TTSTokenizer.init_from_config(config)
    smoke_sentences = [
        sentence
        for group in config.test_sentences
        for sentence in (group if isinstance(group, (list, tuple)) else (group,))
    ]
    try:
        tokenizer_report = validate_tokenizer_splits(
            tokenizer,
            {
                "train": train_texts,
                "validation": val_texts,
                "test": test_texts,
            },
            smoke_sentences=smoke_sentences,
        )
    except TokenizerPreflightError as exc:
        raise SystemExit("Coqui tokenizer OOV preflight failed: " + str(exc)) from exc
    print("Coqui tokenizer preflight passed:", json.dumps(tokenizer_report, ensure_ascii=False))
    train_samples, eval_samples = load_tts_samples(data_config, eval_split=True)
    if not train_samples or not eval_samples:
        raise SystemExit("Coqui could not load train and validation samples.")
    # Do not create training output until the real configured tokenizer passes.
    args.output_dir.mkdir(parents=True, exist_ok=True)
    model = Vits(config, ap, tokenizer, speaker_manager=None)
    trainer = Trainer(TrainerArgs(), config, str(args.output_dir.resolve()),
                      model=model, train_samples=train_samples, eval_samples=eval_samples)
    print("VITS from random initialization. No pretrained checkpoint. CUDA:", torch.cuda.is_available())
    if torch.cuda.is_available():
        print("GPU:", torch.cuda.get_device_name(0))
    trainer.fit()
    checkpoints = sorted(args.output_dir.glob("**/*.pth"))
    if not checkpoints:
        raise SystemExit("Training ended without producing a checkpoint.")
    result = {
        "model": "VITS", "training": "from_random_initialization",
        "dataset": summary["dataset"], "dataset_revision": summary["revision"],
        "dataset_license": summary["license"], "language": "Hindi",
        "speaker_gender": "female", "style": "neutral", "sample_rate": 22050,
        "epochs_requested": args.epochs, "seed": args.seed,
        "checkpoints": [str(x.relative_to(args.output_dir)) for x in checkpoints],
        "voice_identity_note": "Rasa source voice, not ASSET-007; adapt separately after sufficient verified target audio.",
    }
    (args.output_dir / "training_result.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
