"""Caller-configurable, character-level Hindi token IDs for CHITRA."""

from __future__ import annotations

import unicodedata
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Mapping

from .hindi_inventory import HINDI_TRAINING_CHARACTERS


class UnknownHindiSymbolError(ValueError):
    """Unknown input reported by Unicode code point, never by raw transcript text."""

    def __init__(self, position: int, symbol: str) -> None:
        self.position = position
        self.code_point = ord(symbol)
        super().__init__(
            f"Unsupported Hindi symbol at code-point position {position}: "
            f"U+{self.code_point:04X}."
        )


@dataclass(frozen=True, slots=True)
class HindiCharacterVocabulary:
    """Immutable character vocabulary with caller-controlled, order-derived IDs.

    ordered_symbols is a caller-selected ordered subset of single-codepoint
    Hindi inventory symbols plus each explicitly supplied special-token string
    exactly once. The caller controls the complete sequence and therefore every ID.
    No default vocabulary or canonical token-ID assignment is provided.

    The text bridge performs Unicode NFC normalization only. It deliberately
    does not expand numbers, transliterate, phonemize or alter spoken-Hindi
    normalization.
    """

    ordered_symbols: Sequence[str]
    pad_token: str
    bos_token: str
    eos_token: str
    add_bos: bool = False
    add_eos: bool = False
    _token_to_id: Mapping[str, int] = field(
        init=False,
        repr=False,
        compare=False,
        hash=False,
    )

    def __post_init__(self) -> None:
        if isinstance(self.ordered_symbols, (str, bytes)) or not isinstance(
            self.ordered_symbols, Sequence
        ):
            raise TypeError("ordered_symbols must be an ordered sequence of strings.")
        if not self.ordered_symbols:
            raise ValueError("ordered_symbols cannot be empty.")

        for name, value in (
            ("pad_token", self.pad_token),
            ("bos_token", self.bos_token),
            ("eos_token", self.eos_token),
        ):
            if not isinstance(value, str):
                raise TypeError(f"{name} must be a string.")
            normalized = unicodedata.normalize("NFC", value)
            if not normalized or normalized.isspace():
                raise ValueError(f"{name} must be a non-empty, non-whitespace token.")
            object.__setattr__(self, name, normalized)

        special_tokens = (self.pad_token, self.bos_token, self.eos_token)
        if len(set(special_tokens)) != 3:
            raise ValueError("PAD, BOS and EOS special-token identities must be distinct.")
        if any(token in HINDI_TRAINING_CHARACTERS for token in special_tokens):
            raise ValueError("Special-token strings cannot collide with Hindi inventory characters.")

        if not isinstance(self.add_bos, bool):
            raise TypeError("add_bos must be a bool.")
        if not isinstance(self.add_eos, bool):
            raise TypeError("add_eos must be a bool.")

        normalized_symbols: list[str] = []
        for position, raw_symbol in enumerate(self.ordered_symbols):
            if not isinstance(raw_symbol, str):
                raise TypeError(f"ordered_symbols[{position}] must be a string.")
            symbol = unicodedata.normalize("NFC", raw_symbol)
            if not symbol:
                raise ValueError(f"ordered_symbols[{position}] cannot be empty.")
            normalized_symbols.append(symbol)

        if len(set(normalized_symbols)) != len(normalized_symbols):
            raise ValueError("ordered_symbols must be unique after NFC normalization.")

        special_set = set(special_tokens)
        present_specials = {symbol for symbol in normalized_symbols if symbol in special_set}
        if present_specials != special_set:
            missing = special_set - present_specials
            missing_roles = []
            for role, token in (
                ("PAD", self.pad_token),
                ("BOS", self.bos_token),
                ("EOS", self.eos_token),
            ):
                if token in missing:
                    missing_roles.append(role)
            raise ValueError(
                "ordered_symbols must contain each reserved special token exactly once; "
                f"missing roles: {', '.join(missing_roles)}."
            )

        ordinary_symbols = [symbol for symbol in normalized_symbols if symbol not in special_set]
        if not ordinary_symbols:
            raise ValueError("ordered_symbols must include at least one Hindi inventory symbol.")

        for position, symbol in enumerate(normalized_symbols):
            if symbol in special_set:
                continue
            if len(symbol) != 1:
                raise ValueError(
                    f"ordered_symbols[{position}] must be one NFC Unicode code point "
                    "from the configured Hindi training inventory."
                )
            if symbol not in HINDI_TRAINING_CHARACTERS:
                raise ValueError(
                    f"ordered_symbols[{position}] is outside the configured Hindi "
                    "training inventory (U+{ord(symbol):04X})."
                )

        immutable_symbols = tuple(normalized_symbols)
        token_to_id = MappingProxyType(
            {symbol: index for index, symbol in enumerate(immutable_symbols)}
        )
        object.__setattr__(self, "ordered_symbols", immutable_symbols)
        object.__setattr__(self, "_token_to_id", token_to_id)

    @property
    def vocabulary_size(self) -> int:
        return len(self.ordered_symbols)

    @property
    def token_to_id(self) -> Mapping[str, int]:
        """Read-only mapping whose IDs follow the caller's ordered sequence."""
        return self._token_to_id

    @property
    def id_to_token(self) -> tuple[str, ...]:
        """Immutable reverse mapping."""
        return tuple(self.ordered_symbols)

    @property
    def pad_id(self) -> int:
        return self._token_to_id[self.pad_token]

    @property
    def bos_id(self) -> int:
        return self._token_to_id[self.bos_token]

    @property
    def eos_id(self) -> int:
        return self._token_to_id[self.eos_token]

    def encode(self, text: str) -> tuple[int, ...]:
        """NFC-normalize and map each Hindi code point to its configured ID."""
        if not isinstance(text, str):
            raise TypeError("text must be a string.")
        normalized = unicodedata.normalize("NFC", text)
        encoded: list[int] = []
        if self.add_bos:
            encoded.append(self.bos_id)

        for position, symbol in enumerate(normalized):
            token_id = self._token_to_id.get(symbol)
            if token_id is None:
                raise UnknownHindiSymbolError(position, symbol)
            if symbol in (self.pad_token, self.bos_token, self.eos_token):
                raise ValueError(
                    f"Input text cannot contain reserved special tokens at position {position}."
                )
            encoded.append(token_id)

        if self.add_eos:
            encoded.append(self.eos_id)
        return tuple(encoded)

    def decode(
        self,
        token_ids: Iterable[int],
        *,
        skip_special_tokens: bool = True,
    ) -> str:
        """Decode caller IDs; boundary/padding tokens are skipped by default."""
        if isinstance(token_ids, (str, bytes)):
            raise TypeError("token_ids must be an iterable of integer IDs.")
        if not isinstance(skip_special_tokens, bool):
            raise TypeError("skip_special_tokens must be a bool.")

        special_ids = {self.pad_id, self.bos_id, self.eos_id}
        decoded: list[str] = []
        for position, token_id in enumerate(token_ids):
            if isinstance(token_id, bool) or not isinstance(token_id, int):
                raise TypeError(f"token_ids[{position}] must be an integer.")
            if token_id < 0 or token_id >= self.vocabulary_size:
                raise ValueError(f"token_ids[{position}] is outside the configured vocabulary.")
            if skip_special_tokens and token_id in special_ids:
                continue
            decoded.append(self.ordered_symbols[token_id])
        return unicodedata.normalize("NFC", "".join(decoded))
