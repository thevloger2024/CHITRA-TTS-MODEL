"""Pinned IndicF5 model-file manifest and local integrity verification."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

MODEL_ID = "ai4bharat/IndicF5"
MODEL_REVISION = "fb652a96e508091045890dae5bb99fe511facbcf"
MANIFEST_NAME = "CHITRA-MODEL-MANIFEST.json"
REQUIRED_FILES = ("config.json", "model.py", "model.safetensors")
_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
_CHUNK_BYTES = 8 * 1024 * 1024


class ModelIntegrityError(RuntimeError):
    """The local model files do not match the pinned manifest."""


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while True:
            chunk = stream.read(_CHUNK_BYTES)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def _atomic_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            prefix=f".{path.name}.",
            suffix=".tmp",
            dir=str(path.parent),
            delete=False,
        ) as stream:
            temporary_path = Path(stream.name)
            json.dump(data, stream, ensure_ascii=False, indent=2, allow_nan=False)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary_path, path)
    except Exception:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)
        raise


def create_model_manifest(model_dir: str | Path) -> Path:
    """Hash the required local model files and record their pinned source identity."""
    directory = Path(model_dir).expanduser().resolve()
    files: dict[str, dict[str, int | str]] = {}
    for name in REQUIRED_FILES:
        path = directory / name
        if not path.is_file():
            raise ModelIntegrityError(f"Required pinned model file is missing: {name}")
        size = path.stat().st_size
        if size <= 0:
            raise ModelIntegrityError(f"Required pinned model file is empty: {name}")
        files[name] = {
            "size_bytes": size,
            "sha256": _sha256(path),
        }

    manifest: dict[str, Any] = {
        "schema_version": 1,
        "model_id": MODEL_ID,
        "revision": MODEL_REVISION,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "files": files,
        "integrity_note": (
            "SHA-256 values are local hashes captured after downloading the pinned "
            "revision. They detect later local changes; they are not an independent "
            "upstream signature or publisher attestation."
        ),
    }
    manifest_path = directory / MANIFEST_NAME
    _atomic_json(manifest_path, manifest)
    return manifest_path


def verify_model_manifest(
    model_dir: str | Path,
    *,
    verify_hashes: bool = False,
) -> tuple[bool, str]:
    """Verify pinned model identity, required file sizes and optionally SHA-256 hashes."""
    directory = Path(model_dir).expanduser()
    manifest_path = directory / MANIFEST_NAME
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return False, f"Integrity manifest is missing: {manifest_path}"
    except (OSError, UnicodeError, json.JSONDecodeError):
        return False, "Integrity manifest is unreadable or invalid JSON."

    if not isinstance(manifest, dict) or manifest.get("schema_version") != 1:
        return False, "Unsupported model integrity manifest schema."
    if manifest.get("model_id") != MODEL_ID:
        return False, "Model manifest repository ID does not match the pinned IndicF5 model."
    if manifest.get("revision") != MODEL_REVISION:
        return False, "Model manifest revision does not match the pinned IndicF5 revision."

    files = manifest.get("files")
    if not isinstance(files, dict):
        return False, "Model manifest has no valid file registry."

    for name in REQUIRED_FILES:
        record = files.get(name)
        if not isinstance(record, dict):
            return False, f"Model manifest is missing the {name} record."
        path = directory / name
        if not path.is_file():
            return False, f"Required model file is missing: {name}"
        try:
            expected_size = int(record.get("size_bytes", -1))
        except (TypeError, ValueError):
            return False, f"Model manifest has an invalid size for {name}."
        if expected_size <= 0 or path.stat().st_size != expected_size:
            return False, f"Local size does not match the model manifest: {name}"
        expected_hash = record.get("sha256")
        if not isinstance(expected_hash, str) or not _SHA256_RE.fullmatch(expected_hash):
            return False, f"Model manifest has an invalid SHA-256 for {name}."
        if verify_hashes and _sha256(path) != expected_hash:
            return False, f"Local SHA-256 does not match the model manifest: {name}"

    if verify_hashes:
        return True, "Pinned IndicF5 files passed SHA-256 verification."
    return True, "Pinned IndicF5 manifest and local file sizes are valid."


def _main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("create", "verify"))
    parser.add_argument("model_dir", type=Path)
    parser.add_argument("--hashes", action="store_true", help="Hash all files during verify.")
    args = parser.parse_args()

    try:
        if args.action == "create":
            manifest = create_model_manifest(args.model_dir)
            print(f"Created local model integrity manifest: {manifest}")
            return 0
        ok, message = verify_model_manifest(args.model_dir, verify_hashes=args.hashes)
        print(message)
        return 0 if ok else 1
    except (OSError, ModelIntegrityError) as exc:
        print(f"Model integrity operation failed: {type(exc).__name__}: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(_main())
