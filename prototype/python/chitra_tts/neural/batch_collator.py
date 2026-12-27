"""Deterministic Hindi variable-length batch collator and local WAV loader.

Reads validated CHITRA ``metadata_*.csv`` entries (``id|raw_text|spoken_text``)
and mono PCM-16 WAV files at the configured sample rate, tokenizes Devanagari
text via a caller-configured ``HindiCharacterVocabulary``, right-pads batches,
and enforces ``estimated_frames >= text_length`` so monotonic alignment always
remains feasible.

No network access, no dataset download, and no transcript text is printed in
diagnostic errors.
"""
from __future__ import annotations

import array
import json
import sys
import unicodedata
import wave
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

import torch
from torch import Tensor

from chitra_tts.language.hindi_inventory import HINDI_TRAINING_CHARACTERS
from chitra_tts.language.text_tokenizer import HindiTextTokenizer
from chitra_tts.language.token_ids import HindiCharacterVocabulary

DEFAULT_PAD_TOKEN = "<PAD>"
DEFAULT_BOS_TOKEN = "<BOS>"
DEFAULT_EOS_TOKEN = "<EOS>"


def build_default_hindi_vocabulary(*, add_bos: bool = False, add_eos: bool = False) -> HindiCharacterVocabulary:
    """Build a caller-owned vocabulary over CHITRA's configured Hindi inventory.

    Filters to unique single-codepoint NFC symbols so every entry satisfies
    ``HindiCharacterVocabulary`` validation (precomposed nukta letters that
    decompose under NFC are represented by their base consonant + nukta sign,
    both of which are included in ``HINDI_TRAINING_CHARACTERS``). Always persist
    the exact saved vocabulary JSON alongside the training run.
    """
    nfc_symbols: list[str] = []
    seen: set[str] = set()
    for ch in HINDI_TRAINING_CHARACTERS:
        norm = unicodedata.normalize("NFC", ch)
        if len(norm) == 1 and norm not in seen:
            seen.add(norm)
            nfc_symbols.append(norm)
    ordered = (DEFAULT_PAD_TOKEN, DEFAULT_BOS_TOKEN, DEFAULT_EOS_TOKEN, *nfc_symbols)
    return HindiCharacterVocabulary(
        ordered_symbols=ordered,
        pad_token=DEFAULT_PAD_TOKEN,
        bos_token=DEFAULT_BOS_TOKEN,
        eos_token=DEFAULT_EOS_TOKEN,
        add_bos=add_bos,
        add_eos=add_eos,
    )


def save_vocabulary_json(vocab: HindiCharacterVocabulary, path: str | Path) -> None:
    """Persist exact vocabulary ordering and boundary settings for reproducibility."""
    target = Path(path)
    payload = {
        "schema_version": 1,
        "ordered_symbols": list(vocab.ordered_symbols),
        "pad_token": vocab.pad_token,
        "bos_token": vocab.bos_token,
        "eos_token": vocab.eos_token,
        "add_bos": vocab.add_bos,
        "add_eos": vocab.add_eos,
    }
    target.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_vocabulary_json(path: str | Path) -> HindiCharacterVocabulary:
    """Restore an exact vocabulary ordering saved alongside a CHITRA run."""
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(raw, dict) or raw.get("schema_version") != 1:
        raise ValueError("Unsupported vocabulary JSON schema.")
    return HindiCharacterVocabulary(
        ordered_symbols=tuple(raw["ordered_symbols"]),
        pad_token=raw["pad_token"],
        bos_token=raw["bos_token"],
        eos_token=raw["eos_token"],
        add_bos=bool(raw["add_bos"]),
        add_eos=bool(raw["add_eos"]),
    )


@dataclass(frozen=True, slots=True)
class ChitraUtteranceSample:
    """One tokenized utterance and mono float32 waveform in ``[-1, 1]``."""

    sample_id: str
    token_ids: tuple[int, ...]
    waveform: Tensor  # 1D float32 [num_samples]


@dataclass(frozen=True, slots=True)
class ChitraManifestEntry:
    """Lightweight manifest pointer; WAV audio is loaded lazily per batch."""

    sample_id: str
    token_ids: tuple[int, ...]
    wav_path: Path
    sample_rate_hz: int


@dataclass(frozen=True, slots=True)
class CollatedChitraBatch:
    """Right-padded batch ready for ``ChitraFullModel.training_step``."""

    sample_ids: tuple[str, ...]
    token_ids: Tensor  # int64 [B, T_text]
    text_lengths: Tensor  # int64 [B]
    waveforms: Tensor  # float32 [B, S]
    sample_lengths: Tensor  # int64 [B]


def read_mono_pcm16_wav(path: str | Path, *, expected_sample_rate_hz: int) -> Tensor:
    """Read a local mono PCM-16 WAV file into a 1D float32 tensor in ``[-1, 1]``."""
    wav_path = Path(path)
    if not wav_path.is_file():
        raise FileNotFoundError(f"WAV file not found: {wav_path.name}")
    with wave.open(str(wav_path), "rb") as reader:
        if reader.getnchannels() != 1:
            raise ValueError(f"Expected mono WAV (1 channel): {wav_path.name}")
        if reader.getsampwidth() != 2:
            raise ValueError(f"Expected 16-bit PCM WAV: {wav_path.name}")
        if reader.getframerate() != expected_sample_rate_hz:
            raise ValueError(
                f"Sample rate mismatch for {wav_path.name}: "
                f"got {reader.getframerate()}, expected {expected_sample_rate_hz}."
            )
        frames = reader.readframes(reader.getnframes())
    if not frames:
        raise ValueError(f"WAV file is empty: {wav_path.name}")
    samples = array.array("h")
    samples.frombytes(frames)
    if sys.byteorder != "little":
        samples.byteswap()
    tensor = torch.tensor(samples, dtype=torch.float32) / 32768.0
    if not torch.isfinite(tensor).all().item():
        raise ValueError(f"WAV contains non-finite values: {wav_path.name}")
    return tensor


def load_manifest_entries(
    dataset_dir: str | Path,
    metadata_filename: str,
    *,
    tokenizer: HindiTextTokenizer,
    sample_rate_hz: int,
    wavs_subdir: str = "wavs",
    max_samples: int | None = None,
) -> list[ChitraManifestEntry]:
    """Tokenize metadata CSV upfront without loading all WAVs into RAM."""
    root = Path(dataset_dir).expanduser().resolve()
    meta_path = root / metadata_filename
    wav_root = root / wavs_subdir
    if not meta_path.is_file():
        raise FileNotFoundError(f"Missing metadata file: {metadata_filename}")
    if not wav_root.is_dir():
        raise FileNotFoundError(f"Missing wav directory: {wavs_subdir}")

    results: list[ChitraManifestEntry] = []
    for line_no, line in enumerate(meta_path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        columns = line.split("|", 2)
        if len(columns) != 3 or not columns[0].strip() or not columns[2].strip():
            raise ValueError(f"Invalid metadata format at {metadata_filename}:{line_no}.")
        sample_id = columns[0].strip()
        if "/" in sample_id or "\\" in sample_id or ".." in sample_id:
            raise ValueError(f"Unsafe sample ID at {metadata_filename}:{line_no}.")
        spoken_text = columns[2].strip()
        wav_name = sample_id if sample_id.endswith(".wav") else f"{sample_id}.wav"
        wav_path = wav_root / wav_name
        if not wav_path.is_file():
            raise FileNotFoundError(f"WAV file not found: {wav_path.name}")
        tokenized = tokenizer.tokenize(spoken_text, "hi-IN")
        results.append(
            ChitraManifestEntry(
                sample_id=sample_id,
                token_ids=tokenized.token_ids,
                wav_path=wav_path,
                sample_rate_hz=sample_rate_hz,
            )
        )
        if max_samples is not None and len(results) >= max_samples:
            break
    if not results:
        raise ValueError(f"No valid samples loaded from {metadata_filename}.")
    return results


def load_manifest_samples(
    dataset_dir: str | Path,
    metadata_filename: str,
    *,
    tokenizer: HindiTextTokenizer,
    sample_rate_hz: int,
    hop_length: int,
    wavs_subdir: str = "wavs",
    max_samples: int | None = None,
    skip_unalignable: bool = False,
) -> list[ChitraUtteranceSample]:
    """Load validated metadata CSV entries into memory-safe utterance samples."""
    entries = load_manifest_entries(
        dataset_dir,
        metadata_filename,
        tokenizer=tokenizer,
        sample_rate_hz=sample_rate_hz,
        wavs_subdir=wavs_subdir,
        max_samples=max_samples,
    )
    results: list[ChitraUtteranceSample] = []
    for entry in entries:
        waveform = read_mono_pcm16_wav(entry.wav_path, expected_sample_rate_hz=sample_rate_hz)
        estimated_frames = (waveform.numel() // hop_length) + 1
        if estimated_frames < len(entry.token_ids):
            if skip_unalignable:
                continue
            raise ValueError(
                f"Utterance {entry.sample_id} is too short for monotonic alignment "
                f"(frames={estimated_frames} < tokens={len(entry.token_ids)})."
            )
        results.append(
            ChitraUtteranceSample(
                sample_id=entry.sample_id,
                token_ids=entry.token_ids,
                waveform=waveform,
            )
        )
    if not results:
        raise ValueError(f"No valid samples loaded from {metadata_filename}.")
    return results


def collate_hindi_batch(
    samples: Sequence[ChitraUtteranceSample | ChitraManifestEntry],
    *,
    pad_token_id: int,
    hop_length: int,
    device: str | torch.device = "cpu",
    skip_unalignable: bool = False,
    max_token_length: int | None = None,
) -> CollatedChitraBatch:
    """Right-pad variable-length Hindi samples deterministically (lazy-loading disk entries)."""
    if not samples:
        raise ValueError("Cannot collate an empty batch.")
    if isinstance(pad_token_id, bool) or not isinstance(pad_token_id, int) or pad_token_id < 0:
        raise ValueError("pad_token_id must be a non-negative integer.")
    if isinstance(hop_length, bool) or not isinstance(hop_length, int) or hop_length < 1:
        raise ValueError("hop_length must be a positive integer.")
    if max_token_length is not None and (
        isinstance(max_token_length, bool) or not isinstance(max_token_length, int) or max_token_length < 1
    ):
        raise ValueError("max_token_length must be a positive integer when provided.")

    resolved: list[ChitraUtteranceSample] = []
    for item in samples:
        if isinstance(item, ChitraManifestEntry):
            waveform = read_mono_pcm16_wav(item.wav_path, expected_sample_rate_hz=item.sample_rate_hz)
            sample = ChitraUtteranceSample(
                sample_id=item.sample_id,
                token_ids=item.token_ids,
                waveform=waveform,
            )
        else:
            sample = item
        if not sample.token_ids:
            raise ValueError(f"Sample {sample.sample_id} has empty token_ids.")
        if any(t == pad_token_id for t in sample.token_ids):
            raise ValueError(f"Sample {sample.sample_id} contains pad_token_id in valid tokens.")
        if max_token_length is not None and len(sample.token_ids) > max_token_length:
            if skip_unalignable:
                continue
            raise ValueError(
                f"Sample {sample.sample_id} token length {len(sample.token_ids)} exceeds max_token_length={max_token_length}."
            )
        if sample.waveform.ndim != 1 or sample.waveform.numel() < hop_length:
            if skip_unalignable:
                continue
            raise ValueError(f"Sample {sample.sample_id} waveform is shorter than hop_length.")
        estimated_frames = (sample.waveform.numel() // hop_length) + 1
        if skip_unalignable and estimated_frames < len(sample.token_ids):
            continue
        resolved.append(sample)

    if not resolved:
        raise ValueError("No alignable samples remained in batch.")

    batch_size = len(resolved)
    text_lens = [len(s.token_ids) for s in resolved]
    wav_lens = [int(s.waveform.numel()) for s in resolved]
    max_text = max(text_lens)
    max_wav = max(wav_lens)
    token_tensor = torch.full((batch_size, max_text), pad_token_id, dtype=torch.long)
    wav_tensor = torch.zeros((batch_size, max_wav), dtype=torch.float32)
    for i, sample in enumerate(resolved):
        t_len = text_lens[i]
        w_len = wav_lens[i]
        token_tensor[i, :t_len] = torch.tensor(sample.token_ids, dtype=torch.long)
        wav_tensor[i, :w_len] = sample.waveform

    return CollatedChitraBatch(
        sample_ids=tuple(s.sample_id for s in resolved),
        token_ids=token_tensor.to(device=device),
        text_lengths=torch.tensor(text_lens, dtype=torch.long, device=device),
        waveforms=wav_tensor.to(device=device),
        sample_lengths=torch.tensor(wav_lens, dtype=torch.long, device=device),
    )


__all__ = [
    "DEFAULT_BOS_TOKEN",
    "DEFAULT_EOS_TOKEN",
    "DEFAULT_PAD_TOKEN",
    "ChitraManifestEntry",
    "ChitraUtteranceSample",
    "CollatedChitraBatch",
    "build_default_hindi_vocabulary",
    "collate_hindi_batch",
    "load_manifest_entries",
    "load_manifest_samples",
    "load_vocabulary_json",
    "read_mono_pcm16_wav",
    "save_vocabulary_json",
]
