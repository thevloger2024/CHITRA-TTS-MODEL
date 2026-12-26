"""Fail-closed preflight for the configured Coqui TTS 0.22.0 tokenizer.

Coqui 0.22.0 discards OOV characters and prints the complete source text.
This wrapper captures output, inspects not_found_characters, validates the
configured vocabulary/blank token and checks every emitted token ID.
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping
from contextlib import redirect_stderr, redirect_stdout
from typing import Any


class TokenizerPreflightError(ValueError):
    """The configured Coqui tokenizer would lose or mis-index input symbols."""


class _DiscardOutput:
    """Writable sink preventing third-party tokenizer output from leaking text."""

    encoding = "utf-8"

    def write(self, value: str) -> int:
        return len(value)

    def flush(self) -> None:
        return None


def _codepoint_summary(symbols: Iterable[str]) -> str:
    codepoints: set[int] = set()
    for symbol in symbols:
        if isinstance(symbol, str):
            codepoints.update(ord(char) for char in symbol)
    return ", ".join(f"U+{value:04X}" for value in sorted(codepoints)) or "unknown"


def validate_tokenizer_configuration(
    tokenizer: Any,
    *,
    expected_characters: str,
    required_special_tokens: Iterable[str],
) -> dict[str, int]:
    """Validate exact Hindi alphabet, unique vocabulary and in-range blank ID."""
    characters = getattr(tokenizer, "characters", None)
    vocab = getattr(characters, "vocab", None)
    char_to_id = getattr(characters, "char_to_id", None)
    if not isinstance(vocab, (list, tuple)) or not callable(char_to_id) or not vocab:
        raise TokenizerPreflightError(
            "Configured Coqui tokenizer has no inspectable character vocabulary."
        )
    if any(not isinstance(symbol, str) or not symbol for symbol in vocab):
        raise TokenizerPreflightError("Coqui vocabulary contains an invalid symbol.")
    if len(vocab) != len(set(vocab)):
        raise TokenizerPreflightError("Coqui vocabulary contains duplicate symbols.")

    required = set(expected_characters)
    specials = tuple(required_special_tokens)
    if any(not isinstance(token, str) or not token for token in specials):
        raise TokenizerPreflightError("Configured special-token values are invalid.")
    required.update(specials)
    actual = set(vocab)
    add_blank = getattr(tokenizer, "add_blank", None)
    blank = getattr(characters, "blank", None)
    if add_blank is True and (not blank or blank not in actual):
        raise TokenizerPreflightError("Coqui add_blank is enabled but its blank token is missing.")
    missing = required - actual
    unexpected = actual - required
    if missing:
        raise TokenizerPreflightError(
            "Coqui vocabulary is missing required Hindi/special symbols "
            f"({_codepoint_summary(missing)})."
        )
    if unexpected:
        raise TokenizerPreflightError(
            "Coqui vocabulary contains symbols outside the approved Hindi alphabet "
            f"({_codepoint_summary(unexpected)})."
        )

    for symbol in required:
        try:
            token_id = char_to_id(symbol)
        except Exception:
            raise TokenizerPreflightError(
                f"Coqui vocabulary cannot map a configured symbol ({_codepoint_summary((symbol,))})."
            ) from None
        if isinstance(token_id, bool) or not isinstance(token_id, int):
            raise TokenizerPreflightError("Coqui character mapping returned a non-integer token ID.")
        if not 0 <= token_id < len(vocab) or vocab[token_id] != symbol:
            raise TokenizerPreflightError("Coqui character mapping returned an out-of-range or inconsistent token ID.")

    if getattr(tokenizer, "use_phonemes", None) is not False:
        raise TokenizerPreflightError("The Hindi VITS tokenizer must use grapheme tokens, not phonemes.")
    if getattr(tokenizer, "text_cleaner", None) is not None:
        raise TokenizerPreflightError("The Hindi VITS tokenizer must not apply an unreviewed text cleaner.")

    if not isinstance(add_blank, bool):
        raise TokenizerPreflightError("Coqui tokenizer blank-token configuration is not explicit.")
    if add_blank:
        blank_id = getattr(characters, "blank_id", None)
        if (
            isinstance(blank_id, bool)
            or not isinstance(blank_id, int)
            or not 0 <= blank_id < len(vocab)
            or vocab[blank_id] != blank
        ):
            raise TokenizerPreflightError("Coqui blank token ID is outside the model vocabulary.")

    return {"vocab_size": len(vocab), "blank_enabled": int(add_blank)}


def _validate_one(tokenizer: Any, text: str, label: str, vocab_size: int) -> int:
    if not isinstance(text, str) or not text.strip():
        raise TokenizerPreflightError(f"{label}: empty or non-text input; contents redacted.")

    missing = getattr(tokenizer, "not_found_characters", None)
    text_to_ids = getattr(tokenizer, "text_to_ids", None)
    characters = getattr(tokenizer, "characters", None)
    if not isinstance(missing, list) or not callable(text_to_ids):
        raise TokenizerPreflightError(
            "Configured Coqui tokenizer does not expose the required text_to_ids/"
            "not_found_characters interface."
        )
    vocab = getattr(characters, "vocab", None)
    if not isinstance(vocab, (list, tuple)) or len(vocab) != vocab_size:
        raise TokenizerPreflightError("Coqui vocabulary changed after configuration validation.")

    # Coqui stores unique OOV characters on the tokenizer instance. Reset before
    # each item so diagnostics are tied to this split/line, not earlier samples.
    missing.clear()
    try:
        sink = _DiscardOutput()
        with redirect_stdout(sink), redirect_stderr(sink):
            token_ids = text_to_ids(text)
        oov = tuple(missing)
        if oov:
            raise TokenizerPreflightError(
                f"{label}: Coqui tokenizer would discard out-of-vocabulary "
                f"characters ({_codepoint_summary(oov)}); source text redacted."
            )
        if not isinstance(token_ids, (list, tuple)) or not token_ids:
            raise TokenizerPreflightError(
                f"{label}: Coqui tokenizer returned no valid token IDs; source text redacted."
            )
        for token_id in token_ids:
            if (
                isinstance(token_id, bool)
                or not isinstance(token_id, int)
                or not 0 <= token_id < vocab_size
            ):
                raise TokenizerPreflightError(
                    f"{label}: Coqui tokenizer emitted an invalid/out-of-range token ID; source text redacted."
                )

        # This task's configured pipeline is grapheme-only, with no cleaner or
        # phonemizer. Coqui inserts one blank before/between/after each grapheme
        # when add_blank=True, so the emitted sequence length is deterministic.
        add_blank = bool(getattr(tokenizer, "add_blank", False))
        expected_count = len(text) * (2 if add_blank else 1) + (
            1 if add_blank else 0
        ) + (2 if getattr(tokenizer, "use_eos_bos", False) else 0)
        if len(token_ids) != expected_count:
            raise TokenizerPreflightError(
                f"{label}: Coqui token count does not match configured grapheme/blank settings; source text redacted."
            )
        return len(token_ids)
    except TokenizerPreflightError:
        raise
    except Exception as exc:
        # Third-party exception strings can contain the full transcript.
        raise TokenizerPreflightError(
            f"{label}: Coqui tokenization failed ({type(exc).__name__}); source text redacted."
        ) from None
    finally:
        missing.clear()


def validate_tokenizer_splits(
    tokenizer: Any,
    split_texts: Mapping[str, Iterable[str]],
    *,
    smoke_sentences: Iterable[str],
    expected_characters: str,
    required_special_tokens: Iterable[str],
) -> dict[str, int]:
    """Tokenize every train/validation/test line and fixed smoke prompt."""
    if not isinstance(split_texts, Mapping):
        raise TokenizerPreflightError("Split text input must be a mapping.")

    vocabulary = validate_tokenizer_configuration(
        tokenizer,
        expected_characters=expected_characters,
        required_special_tokens=required_special_tokens,
    )
    counts: dict[str, int] = {}
    total_token_ids = 0
    for split in ("train", "validation", "test"):
        if split not in split_texts:
            raise TokenizerPreflightError(f"Missing required tokenizer split: {split}.")
        texts = split_texts[split]
        if isinstance(texts, (str, bytes)):
            raise TokenizerPreflightError(f"Tokenizer split is not a sequence of transcript lines: {split}.")
        count = 0
        try:
            for line_number, text in enumerate(texts, start=1):
                total_token_ids += _validate_one(
                    tokenizer, text, f"split={split} line={line_number}", vocabulary["vocab_size"]
                )
                count += 1
        except TypeError:
            raise TokenizerPreflightError(f"Tokenizer split is not iterable: {split}.") from None
        if count == 0:
            raise TokenizerPreflightError(f"Required tokenizer split is empty: {split}.")
        counts[split] = count

    smoke_count = 0
    for line_number, text in enumerate(smoke_sentences, start=1):
        total_token_ids += _validate_one(
            tokenizer, text, f"smoke line={line_number}", vocabulary["vocab_size"]
        )
        smoke_count += 1
    if smoke_count == 0:
        raise TokenizerPreflightError("No fixed Coqui tokenizer smoke sentences were supplied.")

    return {
        "train": counts["train"],
        "validation": counts["validation"],
        "test": counts["test"],
        "smoke_sentences": smoke_count,
        "vocab_size": vocabulary["vocab_size"],
        "blank_enabled": vocabulary["blank_enabled"],
        "token_ids_validated": total_token_ids,
        "oov_characters": 0,
    }
