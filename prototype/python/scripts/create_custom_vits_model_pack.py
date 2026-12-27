#!/usr/bin/env python3
"""Package a trained DEC-022 ASSET-007 checkpoint into a SHA-256 local model pack.

Fail-closed gates:
- Refuses to overwrite an existing output directory.
- Requires an explicit ASSET-007 voice-permission.json with owner permission,
  model terms acceptance, local_offline_synthesis scope, and 64-hex evidence_sha256.
- Verifies checkpoint metadata architecture_id == chitra.vits-inspired.full-custom.v1
  and checkpoint SHA-256 before copying.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path
from typing import Any

from chitra_tts.contracts import DEFAULT_VOICE_ASSET_ID

FULL_MODEL_ARCHITECTURE_ID = "chitra.vits-inspired.full-custom.v1"
MODEL_ID = "chitra/hi-IN/ASSET-007/chitra-custom-vits"
RUNTIME_NAME = "chitra-custom-vits"
RUNTIME_VERSION = "1.0"
_SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _read_json(path: Path, label: str) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read {label}: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError(f"{label} must contain a JSON object.")
    return data


def _validate_permission(doc: dict[str, Any], *, revision: str) -> None:
    if doc.get("schema_version") != 1:
        raise ValueError("Unsupported voice-permission.json schema_version.")
    if doc.get("voice_asset_id") != DEFAULT_VOICE_ASSET_ID:
        raise ValueError("voice-permission.json must target ASSET-007.")
    if doc.get("explicit_owner_permission") is not True or doc.get("model_terms_accepted") is not True:
        raise ValueError("explicit_owner_permission and model_terms_accepted must both be true.")
    if doc.get("allowed_use") != "local_offline_synthesis":
        raise ValueError("allowed_use must be 'local_offline_synthesis'.")
    if doc.get("model_id") != MODEL_ID or doc.get("revision") != revision:
        raise ValueError("voice-permission.json model_id/revision must match the target custom model pack.")
    evidence = doc.get("evidence_sha256")
    if not isinstance(evidence, str) or not _SHA256_RE.fullmatch(evidence):
        raise ValueError("voice-permission.json must include a 64-hex evidence_sha256.")


def build_custom_vits_model_pack(
    *,
    checkpoint_dir: str | Path,
    checkpoint_name: str,
    vocabulary_json: str | Path,
    permission_json: str | Path,
    output_dir: str | Path,
    revision: str,
) -> dict[str, Any]:
    if not revision.strip():
        raise ValueError("revision must be non-empty.")

    out_root = Path(output_dir).expanduser().resolve()
    if out_root.exists():
        raise FileExistsError(f"Refusing to overwrite existing output directory: {out_root}")

    ckpt_dir = Path(checkpoint_dir).expanduser().resolve()
    pt_path = ckpt_dir / f"{checkpoint_name}.pt"
    meta_path = ckpt_dir / f"{checkpoint_name}.meta.json"
    if not pt_path.is_file() or not meta_path.is_file():
        raise FileNotFoundError(f"Checkpoint files missing for '{checkpoint_name}' in {ckpt_dir}")

    meta = _read_json(meta_path, "checkpoint metadata")
    if meta.get("architecture_id") != FULL_MODEL_ARCHITECTURE_ID:
        raise ValueError(f"Unexpected architecture_id: {meta.get('architecture_id')!r}")
    expected_sha = meta.get("weights_sha256")
    if not isinstance(expected_sha, str) or _sha256(pt_path) != expected_sha:
        raise ValueError("Checkpoint SHA-256 does not match its .meta.json sidecar.")
    try:
        sample_rate_hz = int(meta["config"]["model"]["sample_rate_hz"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("Checkpoint metadata missing valid config.model.sample_rate_hz.") from exc
    if sample_rate_hz <= 0:
        raise ValueError("sample_rate_hz must be positive.")

    vocab_path = Path(vocabulary_json).expanduser().resolve()
    vocab_doc = _read_json(vocab_path, "vocabulary.json")
    if not isinstance(vocab_doc.get("ordered_symbols"), list) or not vocab_doc["ordered_symbols"]:
        raise ValueError("vocabulary.json must contain a non-empty ordered_symbols list.")

    perm_path = Path(permission_json).expanduser().resolve()
    perm_doc = _read_json(perm_path, "voice-permission.json")
    _validate_permission(perm_doc, revision=revision)

    out_root.mkdir(parents=True, exist_ok=False)
    out_ckpt_dir = out_root / "checkpoints"
    out_ckpt_dir.mkdir(parents=True, exist_ok=True)

    shutil.copy2(pt_path, out_ckpt_dir / f"{checkpoint_name}.pt")
    shutil.copy2(meta_path, out_ckpt_dir / f"{checkpoint_name}.meta.json")
    shutil.copy2(vocab_path, out_root / "vocabulary.json")
    (out_root / "voice-permission.json").write_text(
        json.dumps(perm_doc, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    model_metadata = {
        "schema_version": 1,
        "model_id": MODEL_ID,
        "revision": revision,
        "voice_asset_id": DEFAULT_VOICE_ASSET_ID,
        "language": "hi-IN",
        "runtime": RUNTIME_NAME,
        "runtime_version": RUNTIME_VERSION,
        "sample_rate_hz": sample_rate_hz,
        "checkpoint_stem": checkpoint_name,
        "checkpoint_file": f"checkpoints/{checkpoint_name}.pt",
        "checkpoint_meta_file": f"checkpoints/{checkpoint_name}.meta.json",
        "vocabulary_file": "vocabulary.json",
    }
    (out_root / "model-metadata.json").write_text(
        json.dumps(model_metadata, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    rel_paths = [
        "model-metadata.json",
        "voice-permission.json",
        "vocabulary.json",
        f"checkpoints/{checkpoint_name}.pt",
        f"checkpoints/{checkpoint_name}.meta.json",
    ]
    artifacts = []
    for rel in rel_paths:
        target = out_root / rel
        artifacts.append(
            {
                "path": rel,
                "size_bytes": target.stat().st_size,
                "sha256": _sha256(target),
            }
        )
    manifest = {
        "schema_version": 1,
        "model_id": MODEL_ID,
        "revision": revision,
        "artifacts": artifacts,
    }
    (out_root / "model-manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return {
        "status": "ok",
        "model_id": MODEL_ID,
        "revision": revision,
        "sample_rate_hz": sample_rate_hz,
        "artifact_count": len(artifacts),
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Package an authorized ASSET-007 DEC-022 checkpoint into a local CHITRA model pack."
    )
    parser.add_argument("--checkpoint-dir", required=True)
    parser.add_argument("--checkpoint-name", required=True)
    parser.add_argument("--vocabulary-json", required=True)
    parser.add_argument("--permission-json", required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--revision", required=True)
    args = parser.parse_args()

    result = build_custom_vits_model_pack(
        checkpoint_dir=args.checkpoint_dir,
        checkpoint_name=args.checkpoint_name,
        vocabulary_json=args.vocabulary_json,
        permission_json=args.permission_json,
        output_dir=args.output_dir,
        revision=args.revision,
    )
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
