"""SHA-256-verified, fail-closed local checkpoint manager for CHITRA prototypes.

This module stores and restores locally initialized PyTorch module/optimizer
states with an exclusive-create guard and a companion JSON SHA-256 manifest.
It never downloads weights, overwrites an existing checkpoint, or loads an
unverified archive. Loading uses ``weights_only=True`` to avoid arbitrary
pickle execution.

Note: Saving a prototype checkpoint does NOT mean a model is trained or cleared
for speech synthesis. Real datasets and voice-rights gates remain separate.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import torch
from torch import nn

CHECKPOINT_SCHEMA_VERSION = 1
_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


class CheckpointError(RuntimeError):
    """Raised when a local prototype checkpoint fails safety or integrity checks."""


@dataclass(frozen=True, slots=True)
class CheckpointMetadata:
    """Verified metadata persisted alongside a CHITRA prototype checkpoint."""

    schema_version: int
    architecture_id: str
    step: int
    random_init_origin: bool
    weights_file: str
    weights_sha256: str
    weights_size_bytes: int
    config: dict[str, Any]
    notes: str = ""


def _sha256_file(path: Path) -> tuple[str, int]:
    digest = hashlib.sha256()
    total = 0
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
            total += len(chunk)
    return digest.hexdigest(), total


def _write_json_exclusively(path: Path, payload: dict[str, Any]) -> None:
    encoded = json.dumps(payload, indent=2, sort_keys=True).encode("utf-8") + b"\n"
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    fd = os.open(path, flags, 0o600)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(encoded)
    except Exception:
        try:
            path.unlink()
        except OSError:
            pass
        raise


def _validate_target_paths(checkpoint_dir: Path, name: str) -> tuple[Path, Path]:
    if not isinstance(name, str) or not name or "/" in name or "\\" in name or ".." in name:
        raise CheckpointError("Checkpoint name must be a safe single filename stem.")
    if not re.fullmatch(r"[A-Za-z0-9._-]+", name):
        raise CheckpointError("Checkpoint name may only contain letters, digits, '.', '_' and '-'.")
    weights_path = checkpoint_dir / f"{name}.pt"
    meta_path = checkpoint_dir / f"{name}.meta.json"
    return weights_path, meta_path


def save_prototype_checkpoint(
    checkpoint_dir: str | Path,
    name: str,
    *,
    architecture_id: str,
    step: int,
    config: dict[str, Any],
    modules: dict[str, nn.Module],
    optimizers: dict[str, torch.optim.Optimizer] | None = None,
    notes: str = "",
) -> CheckpointMetadata:
    """Save module/optimizer state dicts exclusively with a SHA-256 sidecar."""
    if not isinstance(architecture_id, str) or not architecture_id.strip():
        raise ValueError("architecture_id must be a non-empty string.")
    if isinstance(step, bool) or not isinstance(step, int) or step < 0:
        raise ValueError("step must be a non-negative integer.")
    if not isinstance(config, dict):
        raise TypeError("config must be a JSON-serializable dict.")
    if not isinstance(modules, dict) or not modules:
        raise ValueError("modules must be a non-empty mapping of names to nn.Module.")

    target_dir = Path(checkpoint_dir).expanduser().resolve()
    target_dir.mkdir(parents=True, exist_ok=True)
    weights_path, meta_path = _validate_target_paths(target_dir, name)
    if weights_path.exists() or meta_path.exists():
        raise CheckpointError(f"Refusing to overwrite existing checkpoint: {name}")

    # Validate JSON serializability before writing any bytes.
    try:
        json.dumps(config, sort_keys=True)
    except TypeError as exc:
        raise ValueError("config must be strictly JSON-serializable.") from exc

    payload: dict[str, Any] = {
        "schema_version": CHECKPOINT_SCHEMA_VERSION,
        "architecture_id": architecture_id,
        "step": step,
        "modules": {key: module.state_dict() for key, module in modules.items()},
        "optimizers": (
            {key: opt.state_dict() for key, opt in optimizers.items()}
            if optimizers
            else {}
        ),
    }

    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    fd = os.open(weights_path, flags, 0o600)
    try:
        with os.fdopen(fd, "wb") as handle:
            torch.save(payload, handle)
        sha256, size_bytes = _sha256_file(weights_path)
        metadata = CheckpointMetadata(
            schema_version=CHECKPOINT_SCHEMA_VERSION,
            architecture_id=architecture_id,
            step=step,
            random_init_origin=True,
            weights_file=weights_path.name,
            weights_sha256=sha256,
            weights_size_bytes=size_bytes,
            config=dict(config),
            notes=str(notes),
        )
        _write_json_exclusively(
            meta_path,
            {
                "schema_version": metadata.schema_version,
                "architecture_id": metadata.architecture_id,
                "step": metadata.step,
                "random_init_origin": metadata.random_init_origin,
                "weights_file": metadata.weights_file,
                "weights_sha256": metadata.weights_sha256,
                "weights_size_bytes": metadata.weights_size_bytes,
                "config": metadata.config,
                "notes": metadata.notes,
            },
        )
    except Exception:
        for candidate in (meta_path, weights_path):
            try:
                if candidate.exists():
                    candidate.unlink()
            except OSError:
                pass
        raise

    return metadata


def _read_and_verify_metadata(
    checkpoint_dir: Path,
    name: str,
    *,
    expected_architecture_id: str,
) -> tuple[Path, CheckpointMetadata]:
    weights_path, meta_path = _validate_target_paths(checkpoint_dir, name)
    if meta_path.is_symlink() or weights_path.is_symlink():
        raise CheckpointError("Symlinked checkpoint files are not permitted.")
    if not meta_path.is_file() or not weights_path.is_file():
        raise CheckpointError(f"Checkpoint files missing for '{name}'.")

    try:
        raw = json.loads(meta_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise CheckpointError(f"Cannot parse checkpoint metadata: {exc}") from exc
    if not isinstance(raw, dict):
        raise CheckpointError("Checkpoint metadata must be a JSON object.")

    required = {
        "schema_version",
        "architecture_id",
        "step",
        "random_init_origin",
        "weights_file",
        "weights_sha256",
        "weights_size_bytes",
        "config",
    }
    if not required.issubset(raw):
        raise CheckpointError("Checkpoint metadata is missing required fields.")
    if raw["schema_version"] != CHECKPOINT_SCHEMA_VERSION:
        raise CheckpointError("Unsupported checkpoint schema_version.")
    if raw["architecture_id"] != expected_architecture_id:
        raise CheckpointError("Checkpoint architecture_id does not match the target model.")
    if raw["random_init_origin"] is not True:
        raise CheckpointError("Only CHITRA random-init-origin prototype checkpoints are accepted.")
    if raw["weights_file"] != weights_path.name:
        raise CheckpointError("Checkpoint weights_file does not match expected filename.")
    if not isinstance(raw["weights_sha256"], str) or not _SHA256_RE.fullmatch(raw["weights_sha256"]):
        raise CheckpointError("Checkpoint metadata contains an invalid SHA-256 digest.")
    if isinstance(raw["step"], bool) or not isinstance(raw["step"], int) or raw["step"] < 0:
        raise CheckpointError("Checkpoint step must be a non-negative integer.")
    if (
        isinstance(raw["weights_size_bytes"], bool)
        or not isinstance(raw["weights_size_bytes"], int)
        or raw["weights_size_bytes"] < 1
    ):
        raise CheckpointError("Checkpoint weights_size_bytes must be a positive integer.")
    if not isinstance(raw["config"], dict):
        raise CheckpointError("Checkpoint config must be a JSON object.")

    actual_sha, actual_size = _sha256_file(weights_path)
    if actual_size != raw["weights_size_bytes"] or actual_sha != raw["weights_sha256"]:
        raise CheckpointError("Checkpoint integrity check failed (SHA-256 or size mismatch).")

    metadata = CheckpointMetadata(
        schema_version=raw["schema_version"],
        architecture_id=raw["architecture_id"],
        step=raw["step"],
        random_init_origin=True,
        weights_file=raw["weights_file"],
        weights_sha256=actual_sha,
        weights_size_bytes=actual_size,
        config=raw["config"],
        notes=str(raw.get("notes", "")),
    )
    return weights_path, metadata


def load_prototype_checkpoint(
    checkpoint_dir: str | Path,
    name: str,
    *,
    expected_architecture_id: str,
    modules: dict[str, nn.Module],
    optimizers: dict[str, torch.optim.Optimizer] | None = None,
    map_location: str | torch.device = "cpu",
) -> CheckpointMetadata:
    """Verify SHA-256 integrity, then restore module/optimizer states safely."""
    target_dir = Path(checkpoint_dir).expanduser().resolve()
    weights_path, metadata = _read_and_verify_metadata(
        target_dir,
        name,
        expected_architecture_id=expected_architecture_id,
    )

    try:
        payload = torch.load(weights_path, map_location=map_location, weights_only=True)
    except Exception as exc:
        raise CheckpointError(f"Failed to safely load checkpoint tensors: {exc}") from exc

    if not isinstance(payload, dict):
        raise CheckpointError("Checkpoint payload must be a dict.")
    if payload.get("architecture_id") != expected_architecture_id:
        raise CheckpointError("Inner checkpoint architecture_id mismatch.")
    if payload.get("step") != metadata.step:
        raise CheckpointError("Inner checkpoint step does not match metadata.")

    saved_modules = payload.get("modules")
    if not isinstance(saved_modules, dict):
        raise CheckpointError("Checkpoint payload missing modules mapping.")
    if set(saved_modules) != set(modules):
        raise CheckpointError("Checkpoint module keys do not match target model modules.")

    for key, module in modules.items():
        module.load_state_dict(saved_modules[key], strict=True)

    if optimizers:
        saved_opts = payload.get("optimizers", {})
        if not isinstance(saved_opts, dict) or not set(optimizers).issubset(saved_opts):
            raise CheckpointError("Checkpoint is missing required optimizer state(s).")
        for key, opt in optimizers.items():
            opt.load_state_dict(saved_opts[key])

    return metadata


__all__ = [
    "CHECKPOINT_SCHEMA_VERSION",
    "CheckpointError",
    "CheckpointMetadata",
    "load_prototype_checkpoint",
    "save_prototype_checkpoint",
]
