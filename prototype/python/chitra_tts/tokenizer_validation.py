"""Fail-closed preflight for the configured Coqui TTS character tokenizer.

Coqui TTS 0.22.0 discards OOV characters and prints the complete source text.
This wrapper captures/discards that output, inspects not_found_characters,
and reports only split/line identifiers plus Unicode code points.
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping
from contextlib import redirect_stdout
from typing import Any


class TokenizerPreflightError(ValueError):
    """Configured Coqui tokenizer would silently discard one or more characters."""


class _DiscardOutput:
    """Writable sink used to prevent Coqui's OOV diagnostic from printing transcripts."""

    def write(self, value: str) -> int:
        return len(value)

    def flush(self) -> None:
        return None


def _codepoint_summary(characters: Iterable[str]) -> str:
    codepoints: set[int] = set()
    for character in characters:
        if isinstance(character, str):
            codepoints.update(ord(value) for value in character)
    return ", ".join(f"U+{value:04X}" for value in sorted(codepoints)) or "unknown"


def _validate_one(tokenizer: Any, text: str, label: str) -> int:
    if not isinstance(text, str) or not text.strip():
        raise TokenizerPreflightError(f"{label}: empty or non-text input; contents redacted.")

    missing = getattr(tokenizer, "not_found_characters", None)
    text_to_ids = getattr(tokenizer, "text_to_ids", None)
    if not isinstance(missing, list) or not callable(text_to_ids):
        raise TokenizerPreflightError(
            "Configured Coqui tokenizer does not expose the required text_to_ids/"
            "not_found_characters interface."
        )

    # Coqui stores unique OOV characters on the tokenizer instance. Reset before
    # each item so diagnostics are tied to this split/line, not earlier samples.
    missing.clear()
    try:
        with redirect_stdout(_DiscardOutput()):
            token_ids = text_to_ids(text)
        oov = tuple(missing)
        if oov:
            raise TokenizerPreflightError(
                f"{label}: Coqui tokenizer would discard out-of-vocabulary "
                f"characters ({_codepoint_summary(oov)}); source text redacted."
            )
        try:
            token_count = len(token_ids)
        except (TypeError, AttributeError):
            raise TokenizerPreflightError(
                f"{label}: Coqui tokenizer returned an invalid token sequence; source text redacted."
            ) from None
        if token_count == 0:
            raise TokenizerPreflightError(
                f"{label}: Coqui tokenizer returned no token IDs; source text redacted."
            )
        return token_count
    except TokenizerPreflightError:
        raise
    except Exception as exc:
        # Third-party exceptions may include the full text. Do not echo their
        # message or chain into public logs; only report the exception class.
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
) -> dict[str, int]:
    """Tokenize all three approved splits and fixed smoke prompts with the real configured tokenizer."""
    if not isinstance(split_texts, Mapping):
        raise TokenizerPreflightError("Split text input must be a mapping.")

    counts: dict[str, int] = {}
    for split in ("train", "validation", "test"):
        if split not in split_texts:
            raise TokenizerPreflightError(f"Missing required tokenizer split: {split}.")
        texts = split_texts[split]
        count = 0
        for line_number, text in enumerate(texts, start=1):
            _validate_one(tokenizer, text, f"split={split} line={line_number}")
            count += 1
        if count == 0:
            raise TokenizerPreflightError(f"Required tokenizer split is empty: {split}.")
        counts[split] = count

    smoke_count = 0
    for line_number, text in enumerate(smoke_sentences, start=1):
        _validate_one(tokenizer, text, f"smoke line={line_number}")
        smoke_count += 1
    if smoke_count == 0:
        raise TokenizerPreflightError("No fixed Coqui tokenizer smoke sentences were supplied.")

    return {
        "train": counts["train"],
        "validation": counts["validation"],
        "test": counts["test"],
        "smoke_sentences": smoke_count,
        "oov_characters": 0,
    }
