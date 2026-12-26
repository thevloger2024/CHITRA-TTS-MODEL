#!/usr/bin/env python3
"""Create metadata and SHA-256 manifest for an existing local ASSET-007 VITS pack."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import tempfile
from pathlib import Path, PurePosixPath

MODEL_ID = "chitra/hi-IN/ASSET-007/vits"
RUNTIME_NAME = "coqui-tts"
RUNTIME_VERSION = "0.22.0"


def safe_file(root: Path, value: str) -> Path:
    """Resolve a regular model-pack file without following links or escaping root."""
    """Resolve one regular model-pack file without traversal or symlink escape."""
    if not isinstance(value, str) or not value or "\\" in value:
        raise SystemExit("Model file paths must be safe POSIX relative paths.")
    parts = value.split("/")
    if value.startswith("/") or any(part in ("", ".", "..") for part in parts):
        raise SystemExit("Model file paths must be safe relative paths.")
    relative = PurePosixPath(value)
    if relative.is_absolute() or (relative.parts and ":" in relative.parts[0]):
        raise SystemExit("Model file paths must be safe relative paths.")

    try:
        root = root.expanduser().resolve(strict=True)
        candidate = root
        for part in relative.parts:
            candidate = candidate / part
            if candidate.is_symlink():
                raise SystemExit("Symlinked model files are not allowed: " + value)
        resolved = candidate.resolve(strict=True)
        resolved.relative_to(root)
    except SystemExit:
        raise
    except (OSError, RuntimeError, ValueError) as exc:
        raise SystemExit("Model file is missing or escapes the private model folder: " + value) from exc
    if not resolved.is_file():
        raise SystemExit("Expected a regular file: " + value)
    return resolved


def digest(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(block)
    return hasher.hexdigest()


def _atomic_write_json(root: Path, destination: Path, value: dict) -> None:
    """Write JSON through an exclusive temp file in the same owner-private directory."""
    descriptor, temporary_name = tempfile.mkstemp(
        prefix=f".{destination.name}.", suffix=".tmp", dir=str(root)
    )
    temporary = Path(temporary_name)
    try:
        payload = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        temporary.replace(destination)
    except Exception:
        try:
            temporary.unlink(missing_ok=True)
        except OSError:
            pass
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model-dir", type=Path, required=True)
    parser.add_argument("--revision", required=True, help="Owner-assigned immutable local checkpoint revision.")
    parser.add_argument("--config", default="config.json")
    parser.add_argument("--checkpoint", default="best_model.pth")
    parser.add_argument("--permission", default="voice-permission.json")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    root = args.model_dir.expanduser().resolve(strict=True)
    if not root.is_dir():
        raise SystemExit("--model-dir must be an existing directory.")
    if not isinstance(args.revision, str) or not args.revision.strip():
        raise SystemExit("--revision must be a non-empty immutable local checkpoint revision.")

    metadata_path = root / "model-metadata.json"
    manifest_path = root / "model-manifest.json"
    if not args.overwrite and any(
        path.exists() or path.is_symlink() for path in (metadata_path, manifest_path)
    ):
        raise SystemExit("Model metadata/manifest already exists; use --overwrite deliberately.")

    config_path = safe_file(root, args.config)
    safe_file(root, args.checkpoint)
    permission_path = safe_file(root, args.permission)

    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Cannot read VITS config JSON: {exc}") from exc
    if not isinstance(config, dict) or config.get("model") != "vits" or config.get("use_phonemes") is not False:
        raise SystemExit("Only the CHITRA Devanagari character-input VITS config is supported.")
    try:
        raw_sample_rate = config["audio"]["sample_rate"]
        if isinstance(raw_sample_rate, bool):
            raise ValueError("boolean sample rate")
        sample_rate = int(raw_sample_rate)
    except (KeyError, TypeError, ValueError) as exc:
        raise SystemExit("VITS config must declare a valid audio.sample_rate.") from exc
    if not 8_000 <= sample_rate <= 48_000:
        raise SystemExit("VITS audio.sample_rate must be between 8000 and 48000 Hz.")

    try:
        permission = json.loads(permission_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Cannot read ASSET-007 permission declaration: {exc}") from exc
    required = {
        "schema_version", "voice_asset_id", "owner_attested",
        "training_use_authorized", "inference_use_authorized", "evidence_sha256",
    }
    if (not isinstance(permission, dict) or set(permission) != required
            or permission.get("schema_version") != 1):
        raise SystemExit("Permission file schema is invalid; copy the template and fill every field.")
    if permission.get("voice_asset_id") != "ASSET-007":
        raise SystemExit("Permission file must refer to ASSET-007.")
    if any(permission.get(key) is not True for key in (
        "owner_attested", "training_use_authorized", "inference_use_authorized"
    )):
        raise SystemExit("Permission gates are not approved; no model pack manifest was written.")
    evidence_hash = permission.get("evidence_sha256")
    if not isinstance(evidence_hash, str) or len(evidence_hash) != 64 or any(
        char not in "0123456789abcdefABCDEF" for char in evidence_hash
    ):
        raise SystemExit("Permission evidence SHA-256 must be 64 hexadecimal characters.")

    metadata = {
        "schema_version": 1, "model_id": MODEL_ID, "revision": args.revision,
        "model_family": "vits", "language": "hi-IN", "voice_asset_id": "ASSET-007",
        "runtime_name": RUNTIME_NAME, "runtime_version": RUNTIME_VERSION,
        "sample_rate_hz": sample_rate, "text_input": "devanagari_grapheme",
        "phoneme_conditioning": False, "config_file": args.config,
        "checkpoint_file": args.checkpoint, "permission_file": args.permission,
    }
    _atomic_write_json(root, metadata_path, metadata)

    artifact_paths = [args.config, args.checkpoint, args.permission, "model-metadata.json"]
    artifacts = []
    for relative in artifact_paths:
        path = safe_file(root, relative)
        artifacts.append({
            "path": PurePosixPath(relative).as_posix(),
            "size_bytes": path.stat().st_size,
            "sha256": digest(path),
        })
    manifest = {
        "schema_version": 1, "model_id": MODEL_ID,
        "revision": args.revision, "artifacts": artifacts,
    }
    _atomic_write_json(root, manifest_path, manifest)
    print(json.dumps({
        "model_id": MODEL_ID, "revision": args.revision, "language": "hi-IN",
        "voice_asset_id": "ASSET-007", "verified_files_written": len(artifacts),
        "model_weights_uploaded": False, "network_used": False,
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
