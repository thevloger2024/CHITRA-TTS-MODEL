#!/usr/bin/env python3
"""Create metadata and SHA-256 manifest for an existing local ASSET-007 VITS pack."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath

MODEL_ID = "chitra/hi-IN/ASSET-007/vits"
RUNTIME_NAME = "coqui-tts"
RUNTIME_VERSION = "0.22.0"


def safe_file(root: Path, value: str) -> Path:
    if not isinstance(value, str) or not value or "\\" in value:
        raise SystemExit("Model file paths must be safe POSIX relative paths.")
    parts = value.split("/")
    if any(part in ("", ".", "..") for part in parts) or (parts and ":" in parts[0]):
        raise SystemExit("Model file paths must be safe POSIX relative paths.")
    relative = PurePosixPath(value)
    if relative.is_absolute():
        raise SystemExit("Model file paths must be safe POSIX relative paths.")
    path = root
    for part in relative.parts:
        path = path / part
        if path.is_symlink():
            raise SystemExit("Symlinked model files are not allowed: " + value)
    if value.startswith("/") or any(part in ("", ".", "..") for part in value.split("/")):
        raise SystemExit("Model file paths must be safe relative paths.")
    relative = PurePosixPath(value)
    if relative.is_absolute() or (relative.parts and ":" in relative.parts[0]):
        raise SystemExit("Model file paths must be safe relative paths.")
    try:
        root = root.expanduser().resolve(strict=True)
        path = root
        for part in relative.parts:
            path = path / part
            if path.is_symlink():
                raise SystemExit("Symlinked model files are not allowed: " + value)
        resolved = path.resolve(strict=True)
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
    metadata_path = root / "model-metadata.json"
    manifest_path = root / "model-manifest.json"
    if not args.overwrite and (metadata_path.exists() or manifest_path.exists()):
        raise SystemExit("Model metadata/manifest already exists; use --overwrite deliberately.")

    config_path = safe_file(root, args.config)
    safe_file(root, args.checkpoint)
    permission_path = safe_file(root, args.permission)
    config = json.loads(config_path.read_text(encoding="utf-8"))
    if not isinstance(config, dict) or config.get("model") != "vits" or config.get("use_phonemes") is not False:
        raise SystemExit("Only the CHITRA Devanagari character-input VITS config is supported.")
    try:
        sample_rate = int(config["audio"]["sample_rate"])
    except (KeyError, TypeError, ValueError) as exc:
        raise SystemExit("VITS config must declare audio.sample_rate.") from exc

    permission = json.loads(permission_path.read_text(encoding="utf-8"))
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

    if not isinstance(args.revision, str) or not args.revision.strip():
        raise SystemExit("--revision must be a non-empty immutable local checkpoint revision.")

    metadata = {
        "schema_version": 1, "model_id": MODEL_ID, "revision": args.revision,
        "model_family": "vits", "language": "hi-IN", "voice_asset_id": "ASSET-007",
        "runtime_name": RUNTIME_NAME, "runtime_version": RUNTIME_VERSION,
        "sample_rate_hz": sample_rate, "text_input": "devanagari_grapheme",
        "phoneme_conditioning": False, "config_file": args.config,
        "checkpoint_file": args.checkpoint, "permission_file": args.permission,
    }
    metadata_temp = root / "model-metadata.json.tmp"
    metadata_temp.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    metadata_temp.replace(metadata_path)

    artifact_paths = [args.config, args.checkpoint, args.permission, "model-metadata.json"]
    artifacts = []
    for relative in artifact_paths:
        path = safe_file(root, relative)
        artifacts.append({
            "path": PurePosixPath(relative).as_posix(),
            "size_bytes": path.stat().st_size, "sha256": digest(path),
        })
    manifest = {"schema_version": 1, "model_id": MODEL_ID, "revision": args.revision, "artifacts": artifacts}
    temporary = root / "model-manifest.json.tmp"
    temporary.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(manifest_path)
    print(json.dumps({
        "model_id": MODEL_ID, "revision": args.revision, "language": "hi-IN",
        "voice_asset_id": "ASSET-007", "verified_files_written": len(artifacts),
        "model_weights_uploaded": False, "network_used": False,
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
