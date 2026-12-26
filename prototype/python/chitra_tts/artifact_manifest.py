"""Verify locally installed model files against an immutable SHA-256 manifest.

This module never downloads files or trusts a manifest's self-reported "verified" flag.
"""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path, PurePosixPath


class ArtifactManifestError(ValueError):
    """A local model artifact manifest or one of its files failed verification."""


@dataclass(frozen=True, slots=True)
class VerifiedArtifactManifest:
    model_id: str
    revision: str
    manifest_sha256: str
    verified_files: int
    total_bytes: int


def _safe_relative_path(value: object) -> PurePosixPath:
    if not isinstance(value, str) or not value or "\\" in value:
        raise ArtifactManifestError("artifact path must be a non-empty POSIX relative path")
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in ("", ".", "..") for part in path.parts):
        raise ArtifactManifestError(f"unsafe artifact path: {value!r}")
    if path.parts and ":" in path.parts[0]:
        raise ArtifactManifestError(f"drive-qualified artifact path is not allowed: {value!r}")
    return path


def verify_artifact_manifest(
    artifact_root: str | Path,
    manifest_path: str | Path = "model-manifest.json",
) -> VerifiedArtifactManifest:
    """Verify every listed file, size and SHA-256 without following symlinks.

    Manifest schema:
      {
        "schema_version": 1,
        "model_id": "publisher/model",
        "revision": "immutable-source-revision",
        "artifacts": [
          {"path": "config.json", "size_bytes": 123, "sha256": "<64 hex>"}
        ]
      }

    The SHA-256 returned for the manifest is computed from its exact on-disk bytes.
    """
    root = Path(artifact_root).expanduser().resolve(strict=True)
    if not root.is_dir():
        raise ArtifactManifestError("artifact_root must be an existing directory")

    supplied_manifest = Path(manifest_path)
    if supplied_manifest.is_absolute():
        manifest = supplied_manifest
    else:
        manifest = root / supplied_manifest
    if manifest.is_symlink():
        raise ArtifactManifestError("manifest symlinks are not allowed")
    try:
        manifest = manifest.resolve(strict=True)
        manifest.relative_to(root)
    except (OSError, ValueError) as exc:
        raise ArtifactManifestError("manifest must be an existing file inside artifact_root") from exc
    if not manifest.is_file():
        raise ArtifactManifestError("manifest_path must point to a regular file")

    raw = manifest.read_bytes()
    try:
        data = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ArtifactManifestError("manifest must be valid UTF-8 JSON") from exc
    if not isinstance(data, dict) or set(data) != {"schema_version", "model_id", "revision", "artifacts"}:
        raise ArtifactManifestError("manifest must contain only schema_version, model_id, revision and artifacts")
    if data.get("schema_version") != 1:
        raise ArtifactManifestError("unsupported artifact manifest schema_version")
    model_id, revision = data.get("model_id"), data.get("revision")
    if not isinstance(model_id, str) or not model_id.strip():
        raise ArtifactManifestError("manifest model_id is required")
    if not isinstance(revision, str) or not revision.strip():
        raise ArtifactManifestError("manifest revision must be a pinned non-empty string")
    artifacts = data.get("artifacts")
    if not isinstance(artifacts, list) or not artifacts:
        raise ArtifactManifestError("manifest artifacts must be a non-empty list")

    seen: set[str] = set()
    total_bytes = 0
    for entry in artifacts:
        if not isinstance(entry, dict) or set(entry) != {"path", "size_bytes", "sha256"}:
            raise ArtifactManifestError("each artifact entry must contain path, size_bytes and sha256 only")
        relative = _safe_relative_path(entry.get("path"))
        relative_key = relative.as_posix()
        if relative_key in seen:
            raise ArtifactManifestError(f"duplicate artifact path: {relative_key}")
        seen.add(relative_key)

        size = entry.get("size_bytes")
        digest = entry.get("sha256")
        if isinstance(size, bool) or not isinstance(size, int) or size < 0:
            raise ArtifactManifestError(f"invalid size_bytes for {relative_key}")
        if not isinstance(digest, str) or re.fullmatch(r"[0-9a-fA-F]{64}", digest) is None:
            raise ArtifactManifestError(f"invalid SHA-256 for {relative_key}")

        candidate = root
        for part in relative.parts:
            candidate = candidate / part
            if candidate.is_symlink():
                raise ArtifactManifestError(f"symlinked artifact path is not allowed: {relative_key}")
        try:
            resolved = candidate.resolve(strict=True)
            resolved.relative_to(root)
        except (OSError, ValueError) as exc:
            raise ArtifactManifestError(f"artifact is missing or escapes artifact_root: {relative_key}") from exc
        if not resolved.is_file():
            raise ArtifactManifestError(f"artifact is not a regular file: {relative_key}")
        actual_size = resolved.stat().st_size
        if actual_size != size:
            raise ArtifactManifestError(
                f"size mismatch for {relative_key}: manifest={size}, actual={actual_size}"
            )
        hasher = hashlib.sha256()
        with resolved.open("rb") as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                hasher.update(block)
        if hasher.hexdigest().lower() != digest.lower():
            raise ArtifactManifestError(f"SHA-256 mismatch for {relative_key}")
        total_bytes += actual_size

    return VerifiedArtifactManifest(
        model_id=model_id,
        revision=revision,
        manifest_sha256=hashlib.sha256(raw).hexdigest(),
        verified_files=len(seen),
        total_bytes=total_bytes,
    )
