"""Local CHITRA custom VITS (DEC-022) adapter for an authorized ASSET-007 pack.

No model is downloaded and no other speaker can be selected. PyTorch and the
neural subpackage are imported lazily only after the local bundle, SHA-256
manifest, and permission declaration validate.
"""
from __future__ import annotations

import hashlib
import io
import json
import math
import re
import sys
import threading
import wave
from array import array
from pathlib import Path, PurePosixPath
from typing import Any

from ..artifact_manifest import ArtifactManifestError, verify_artifact_manifest
from ..contracts import (
    DEFAULT_VOICE_ASSET_ID,
    PreparedHindiRequest,
    VoiceAudio,
    VoiceStatus,
    VoiceUnavailableError,
)
from ..inference import LocalRuntimeInfo
from ..prosody import plan_prosody

MODEL_ID = "chitra/hi-IN/ASSET-007/chitra-custom-vits"
RUNTIME_NAME = "chitra-custom-vits"
RUNTIME_VERSION = "1.0"
MODEL_METADATA_FILE = "model-metadata.json"
PERMISSION_FILE = "voice-permission.json"
MANIFEST_FILE = "model-manifest.json"
_SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")


def _safe_relative_path(value: object, field_name: str) -> PurePosixPath:
    if not isinstance(value, str) or not value or "\\" in value:
        raise VoiceUnavailableError(f"{field_name} must be a safe POSIX relative path.")
    parts = value.split("/")
    if value.startswith("/") or any(part in ("", ".", "..") for part in parts):
        raise VoiceUnavailableError(f"{field_name} contains an unsafe path.")
    path = PurePosixPath(value)
    if path.is_absolute() or (path.parts and ":" in path.parts[0]):
        raise VoiceUnavailableError(f"{field_name} contains an unsafe path.")
    return path


def _read_json(path: Path, label: str) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise VoiceUnavailableError(f"Cannot read {label}: {exc}") from exc
    if not isinstance(value, dict):
        raise VoiceUnavailableError(f"{label} must contain a JSON object.")
    return value


class ChitraCustomVitsBackend:
    """Single-speaker, local-only DEC-022 custom VITS runtime for ASSET-007."""

    def __init__(
        self,
        model_dir: str | Path,
        *,
        device: str = "cpu",
        voice_asset_id: str = DEFAULT_VOICE_ASSET_ID,
        duration_temperature: float = 0.0,
        noise_scale: float = 0.0,
        seed: int = 20261227,
    ) -> None:
        if voice_asset_id != DEFAULT_VOICE_ASSET_ID:
            raise ValueError("CHITRA permits only ASSET-007 for this runtime.")
        if device not in ("cpu", "cuda"):
            raise ValueError("device must be 'cpu' or 'cuda'.")
        self.model_dir = Path(model_dir).expanduser().resolve()
        self.device = device
        self.voice_asset_id = voice_asset_id
        self.duration_temperature = float(duration_temperature)
        self.noise_scale = float(noise_scale)
        self.seed = int(seed)
        self._model: Any | None = None
        self._tokenizer: Any | None = None
        self._sample_rate_hz: int = 0
        self._lock = threading.RLock()
        self._verified_manifest_sha256 = ""

    def _resolve_pack_file(self, relative: str, field_name: str) -> Path:
        rel = _safe_relative_path(relative, field_name)
        candidate = (self.model_dir / Path(*rel.parts)).resolve()
        try:
            candidate.relative_to(self.model_dir)
        except ValueError as exc:
            raise VoiceUnavailableError(f"{field_name} escapes the local model directory.") from exc
        if not candidate.is_file():
            raise VoiceUnavailableError(f"Missing {field_name}: {relative}")
        return candidate

    def _read_model_metadata(self) -> dict[str, Any]:
        doc = _read_json(self.model_dir / MODEL_METADATA_FILE, "model metadata")
        if doc.get("schema_version") != 1:
            raise VoiceUnavailableError("Unsupported CHITRA custom model metadata schema.")
        if doc.get("model_id") != MODEL_ID or doc.get("voice_asset_id") != DEFAULT_VOICE_ASSET_ID:
            raise VoiceUnavailableError("Model metadata is not an approved ASSET-007 custom VITS pack.")
        if doc.get("language") != "hi-IN":
            raise VoiceUnavailableError("Model metadata must declare Devanagari hi-IN language.")
        if doc.get("runtime") != RUNTIME_NAME or doc.get("runtime_version") != RUNTIME_VERSION:
            raise VoiceUnavailableError(
                f"Model metadata requires {RUNTIME_NAME} {RUNTIME_VERSION}."
            )
        revision = doc.get("revision")
        if not isinstance(revision, str) or not revision.strip():
            raise VoiceUnavailableError("Model metadata must declare a non-empty revision.")
        try:
            sample_rate = int(doc["sample_rate_hz"])
        except (KeyError, TypeError, ValueError) as exc:
            raise VoiceUnavailableError("Model metadata has an invalid sample_rate_hz.") from exc
        if sample_rate <= 0:
            raise VoiceUnavailableError("Model metadata sample_rate_hz must be positive.")
        for key in ("checkpoint_stem", "checkpoint_file", "checkpoint_meta_file", "vocabulary_file"):
            val = doc.get(key)
            if not isinstance(val, str) or not val.strip():
                raise VoiceUnavailableError(f"Model metadata missing {key}.")
        return doc

    def _read_permission(self, metadata: dict[str, Any]) -> dict[str, Any]:
        doc = _read_json(self.model_dir / PERMISSION_FILE, "voice permission declaration")
        if doc.get("schema_version") != 1:
            raise VoiceUnavailableError("Unsupported voice permission declaration schema.")
        if doc.get("voice_asset_id") != DEFAULT_VOICE_ASSET_ID:
            raise VoiceUnavailableError("Voice permission declaration must target ASSET-007.")
        if doc.get("explicit_owner_permission") is not True or doc.get("model_terms_accepted") is not True:
            raise VoiceUnavailableError("Explicit owner permission and model terms acceptance are required.")
        if doc.get("allowed_use") != "local_offline_synthesis":
            raise VoiceUnavailableError("Voice permission declaration must restrict use to local_offline_synthesis.")
        if doc.get("model_id") != metadata["model_id"] or doc.get("revision") != metadata["revision"]:
            raise VoiceUnavailableError("Voice permission declaration does not match model metadata.")
        evidence = doc.get("evidence_sha256")
        if not isinstance(evidence, str) or not _SHA256_RE.fullmatch(evidence):
            raise VoiceUnavailableError("Voice permission declaration must include a valid evidence_sha256.")
        return doc

    def status(self) -> VoiceStatus:
        """Check local metadata and permission gates without loading model weights."""
        try:
            metadata = self._read_model_metadata()
            self._read_permission(metadata)
            if not (self.model_dir / MANIFEST_FILE).is_file():
                raise VoiceUnavailableError("The local model checksum manifest is missing.")
        except (VoiceUnavailableError, OSError) as exc:
            return VoiceStatus(False, self.voice_asset_id, True, False, str(exc))
        return VoiceStatus(
            True,
            self.voice_asset_id,
            True,
            True,
            "Local ASSET-007 custom VITS pack preflight passed; call InferenceEngine.load() to verify and load it.",
        )

    def runtime_info(self) -> LocalRuntimeInfo:
        metadata = self._read_model_metadata()
        self._read_permission(metadata)
        manifest_path = self.model_dir / MANIFEST_FILE
        try:
            manifest_sha = hashlib.sha256(manifest_path.read_bytes()).hexdigest()
        except OSError as exc:
            raise VoiceUnavailableError(f"Cannot read local model manifest: {exc}") from exc
        loaded = self._model is not None and self._tokenizer is not None
        return LocalRuntimeInfo(
            model_id=metadata["model_id"],
            model_revision=metadata["revision"],
            runtime_name=f"{RUNTIME_NAME}-{RUNTIME_VERSION}",
            device=self.device,
            model_loaded=loaded,
            artifacts_verified=loaded and bool(self._verified_manifest_sha256),
            network_required=False,
            artifact_manifest_sha256=manifest_sha,
            artifact_root=str(self.model_dir),
            artifact_manifest_path=MANIFEST_FILE,
        )

    def load(self) -> LocalRuntimeInfo:
        """Verify the local model pack, then load the DEC-022 checkpoint offline."""
        with self._lock:
            if self._model is not None and self._tokenizer is not None:
                return self.runtime_info()
            metadata = self._read_model_metadata()
            self._read_permission(metadata)
            try:
                manifest = verify_artifact_manifest(self.model_dir, MANIFEST_FILE)
            except (ArtifactManifestError, OSError) as exc:
                raise VoiceUnavailableError(f"Local custom VITS files failed checksum verification: {exc}") from exc
            if manifest.model_id != metadata["model_id"] or manifest.revision != metadata["revision"]:
                raise VoiceUnavailableError("Model manifest identity/revision does not match model metadata.")

            required = {
                MODEL_METADATA_FILE,
                PERMISSION_FILE,
                metadata["vocabulary_file"],
                metadata["checkpoint_file"],
                metadata["checkpoint_meta_file"],
            }
            try:
                manifest_doc = _read_json(self.model_dir / MANIFEST_FILE, "model manifest")
                listed = {entry["path"] for entry in manifest_doc["artifacts"]}
            except (KeyError, TypeError) as exc:
                raise VoiceUnavailableError("Model manifest artifact list is malformed.") from exc
            if not required.issubset(listed):
                raise VoiceUnavailableError(
                    "Model manifest does not cover metadata, permission, vocabulary, checkpoint, and checkpoint meta."
                )

            vocab_path = self._resolve_pack_file(metadata["vocabulary_file"], "vocabulary_file")
            ckpt_path = self._resolve_pack_file(metadata["checkpoint_file"], "checkpoint_file")
            self._resolve_pack_file(metadata["checkpoint_meta_file"], "checkpoint_meta_file")

            try:
                import torch
            except ImportError as exc:
                raise VoiceUnavailableError("PyTorch is not installed for CHITRA custom VITS inference.") from exc

            if self.device == "cuda" and not torch.cuda.is_available():
                raise VoiceUnavailableError("CUDA unavailable; no CPU fallback was used.")

            try:
                from ..language.text_tokenizer import HindiTextTokenizer
                from ..neural.batch_collator import load_vocabulary_json
                from ..neural.checkpoint import _read_and_verify_metadata, load_prototype_checkpoint
                from ..neural.vits_model import (
                    FULL_MODEL_ARCHITECTURE_ID,
                    ChitraFullModel,
                    ChitraFullModelConfig,
                )

                vocab = load_vocabulary_json(vocab_path)
                tokenizer = HindiTextTokenizer(vocab)
                _, meta = _read_and_verify_metadata(
                    ckpt_path.parent,
                    metadata["checkpoint_stem"],
                    expected_architecture_id=FULL_MODEL_ARCHITECTURE_ID,
                )
                model_cfg = ChitraFullModelConfig.from_dict(meta.config["model"])
                if model_cfg.sample_rate_hz != int(metadata["sample_rate_hz"]):
                    raise VoiceUnavailableError(
                        "Model metadata sample_rate_hz does not match checkpoint model config."
                    )
                model = ChitraFullModel(model_cfg).to(self.device)
                load_prototype_checkpoint(
                    ckpt_path.parent,
                    metadata["checkpoint_stem"],
                    expected_architecture_id=FULL_MODEL_ARCHITECTURE_ID,
                    modules=model.checkpoint_modules(),
                    map_location=self.device,
                )
                model.eval()
            except VoiceUnavailableError:
                self._model = None
                self._tokenizer = None
                raise
            except Exception as exc:
                self._model = None
                self._tokenizer = None
                raise VoiceUnavailableError(f"CHITRA custom VITS checkpoint failed to load locally: {exc}") from exc

            self._model = model
            self._tokenizer = tokenizer
            self._sample_rate_hz = model_cfg.sample_rate_hz
            self._verified_manifest_sha256 = manifest.manifest_sha256
            return self.runtime_info()

    def unload(self) -> None:
        with self._lock:
            self._model = None
            self._tokenizer = None
            self._sample_rate_hz = 0
            self._verified_manifest_sha256 = ""

    def stop(self) -> None:
        return None

    def close(self) -> None:
        self.unload()

    def synthesize(self, request: PreparedHindiRequest) -> VoiceAudio:
        if not isinstance(request, PreparedHindiRequest):
            raise TypeError("ChitraCustomVitsBackend expects a PreparedHindiRequest.")
        if request.language != "hi-IN" or request.output_format != "wav":
            raise VoiceUnavailableError("This backend accepts hi-IN Hindi and WAV output only.")
        if any(("A" <= ch <= "Z") or ("a" <= ch <= "z") for ch in request.text):
            raise VoiceUnavailableError("Latin-script text is not supported by Hindi-only CHITRA.")
        with self._lock:
            if self._model is None or self._tokenizer is None or not self._verified_manifest_sha256:
                raise VoiceUnavailableError("Load a checksum-verified local ASSET-007 model before synthesis.")
            if not math.isclose(float(request.rate), 1.0, abs_tol=1e-8):
                raise VoiceUnavailableError("Rate scaling is not implemented by this custom VITS backend yet.")
            if not math.isclose(float(request.pitch), 1.0, abs_tol=1e-8):
                raise VoiceUnavailableError("Pitch control is not implemented by this custom VITS backend yet.")
            settings = request.prosody
            if settings.emotion != "neutral" or any(e != "neutral" for e in settings.sentence_emotions):
                raise VoiceUnavailableError(
                    "This neutral custom VITS checkpoint does not support emotion-conditioned synthesis yet."
                )
            if settings.breathing_markers:
                raise VoiceUnavailableError("Breathing audio is not synthesized by this backend.")
            plan = plan_prosody(request.text, rate=request.rate, pitch=request.pitch, settings=settings)
            return self._synthesize_plan(plan)

    def _synthesize_plan(self, plan: Any) -> VoiceAudio:
        import torch

        model = self._model
        tokenizer = self._tokenizer
        sample_rate = int(self._sample_rate_hz)
        combined: list[float] = []
        try:
            for segment in plan.segments:
                phrase = segment.text.strip()
                if phrase:
                    tokenized = tokenizer.tokenize(phrase, "hi-IN")
                    if tokenized.token_count < 1:
                        raise VoiceUnavailableError("Tokenized Hindi input is empty.")
                    tokens = torch.tensor([tokenized.token_ids], dtype=torch.long, device=self.device)
                    lengths = torch.tensor([tokenized.token_count], dtype=torch.long, device=self.device)
                    gen = torch.Generator(device=self.device).manual_seed(self.seed)
                    out = model.synthesize(
                        tokens,
                        lengths,
                        duration_temperature=self.duration_temperature,
                        noise_scale=self.noise_scale,
                        generator=gen,
                    )
                    valid_len = int(out.waveform_lengths[0].item())
                    wav_list = out.waveforms[0, 0, :valid_len].detach().cpu().tolist()
                    if not wav_list or not all(math.isfinite(float(v)) for v in wav_list):
                        raise VoiceUnavailableError("Custom VITS returned empty or non-finite audio samples.")
                    gain = 10.0 ** (float(segment.loudness_db) / 20.0)
                    combined.extend(max(-1.0, min(1.0, float(v) * gain)) for v in wav_list)
                if segment.pause_after_ms > 0:
                    combined.extend([0.0] * round(sample_rate * segment.pause_after_ms / 1000.0))
        except VoiceUnavailableError:
            raise
        except Exception as exc:
            raise VoiceUnavailableError(f"Local custom VITS synthesis failed: {exc}") from exc

        if not combined or max(abs(value) for value in combined) < 1e-6:
            raise VoiceUnavailableError("Custom VITS produced empty or silent audio.")
        pcm = array("h", (max(-32768, min(32767, round(value * 32767))) for value in combined))
        if sys.byteorder != "little":
            pcm.byteswap()
        buffer = io.BytesIO()
        with wave.open(buffer, "wb") as writer:
            writer.setnchannels(1)
            writer.setsampwidth(2)
            writer.setframerate(sample_rate)
            writer.writeframes(pcm.tobytes())
        return VoiceAudio(buffer.getvalue(), "audio/wav", sample_rate, 1)


__all__ = [
    "ChitraCustomVitsBackend",
    "MANIFEST_FILE",
    "MODEL_ID",
    "MODEL_METADATA_FILE",
    "PERMISSION_FILE",
    "RUNTIME_NAME",
    "RUNTIME_VERSION",
]
