"""Local Coqui VITS adapter for an explicitly authorized ASSET-007 model pack.

No model is downloaded and no other speaker can be selected. The TTS package is
imported lazily only after the local bundle and permission declaration validate.
"""
from __future__ import annotations

import hashlib
import importlib.metadata
import io
import json
import math
import re
import sys
import threading
import wave
from array import array
from pathlib import Path, PurePosixPath
from typing import Any, Callable

from ..artifact_manifest import ArtifactManifestError, verify_artifact_manifest
from ..contracts import DEFAULT_VOICE_ASSET_ID, PreparedHindiRequest, VoiceAudio, VoiceStatus, VoiceUnavailableError
from ..inference import LocalRuntimeInfo
from ..prosody import plan_prosody

MODEL_ID = "chitra/hi-IN/ASSET-007/vits"
RUNTIME_NAME = "coqui-tts"
RUNTIME_VERSION = "0.22.0"
MODEL_METADATA_FILE = "model-metadata.json"
PERMISSION_FILE = "voice-permission.json"
MANIFEST_FILE = "model-manifest.json"
_COQUI_TRAILING_PAD_SAMPLES = 10_000
_SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")


def _safe_relative_path(value: object, field_name: str) -> PurePosixPath:
    """Accept only safe POSIX relative paths inside the private model pack."""
    """Accept only safe POSIX relative paths inside the model pack."""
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


class CoquiVitsBackend:
    """Single-speaker, local-only VITS runtime for the approved ASSET-007 pack.

    IPA strings from CHITRA's frontend are diagnostic metadata, not model input:
    this approved training recipe uses character-based Devanagari input.
    """
    def __init__(
        self, model_dir: str | Path, *, device: str = "cpu",
        voice_asset_id: str = DEFAULT_VOICE_ASSET_ID,
        synthesizer_factory: Callable[..., Any] | None = None,
    ) -> None:
        if voice_asset_id != DEFAULT_VOICE_ASSET_ID:
            raise ValueError("CHITRA permits only ASSET-007 for this runtime.")
        if device not in ("cpu", "cuda"):
            raise ValueError("device must be 'cpu' or 'cuda'.")
        self.model_dir = Path(model_dir).expanduser().resolve()
        self.device = device
        self.voice_asset_id = voice_asset_id
        self._factory = synthesizer_factory
        self._synthesizer: Any | None = None
        self._lock = threading.RLock()
        self._verified_manifest_sha256 = ""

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
            True, self.voice_asset_id, True, True,
            "Local ASSET-007 pack preflight passed; call InferenceEngine.load() to verify and load it.",
        )

    def runtime_info(self) -> LocalRuntimeInfo:
        metadata = self._read_model_metadata()
        self._read_permission(metadata)
        manifest_path = self.model_dir / MANIFEST_FILE
        try:
            manifest_sha = hashlib.sha256(manifest_path.read_bytes()).hexdigest()
        except OSError as exc:
            raise VoiceUnavailableError(f"Cannot read local model manifest: {exc}") from exc
        return LocalRuntimeInfo(
            model_id=metadata["model_id"], model_revision=metadata["revision"],
            runtime_name=f"{RUNTIME_NAME}-{RUNTIME_VERSION}", device=self.device,
            model_loaded=self._synthesizer is not None,
            artifacts_verified=self._synthesizer is not None and bool(self._verified_manifest_sha256),
            network_required=False, artifact_manifest_sha256=manifest_sha,
            artifact_root=str(self.model_dir), artifact_manifest_path=MANIFEST_FILE,
        )

    def load(self) -> LocalRuntimeInfo:
        """Verify the local model pack, then load its checkpoint without network access."""
        with self._lock:
            if self._synthesizer is not None:
                return self.runtime_info()
            metadata = self._read_model_metadata()
            self._read_permission(metadata)
            try:
                manifest = verify_artifact_manifest(self.model_dir, MANIFEST_FILE)
            except (ArtifactManifestError, OSError) as exc:
                raise VoiceUnavailableError(f"Local VITS files failed checksum verification: {exc}") from exc
            if manifest.model_id != metadata["model_id"] or manifest.revision != metadata["revision"]:
                raise VoiceUnavailableError("Model manifest identity/revision does not match model metadata.")

            required = {
                MODEL_METADATA_FILE, PERMISSION_FILE,
                metadata["config_file"], metadata["checkpoint_file"],
            }
            try:
                manifest_doc = _read_json(self.model_dir / MANIFEST_FILE, "model manifest")
                listed = {entry["path"] for entry in manifest_doc["artifacts"]}
            except (KeyError, TypeError) as exc:
                raise VoiceUnavailableError("Model manifest artifact list is malformed.") from exc
            if not required.issubset(listed):
                raise VoiceUnavailableError("Model manifest does not cover metadata, permission, config and checkpoint.")

            config_path = self._resolve_pack_file(metadata["config_file"], "config_file")
            checkpoint_path = self._resolve_pack_file(metadata["checkpoint_file"], "checkpoint_file")
            config = _read_json(config_path, "VITS config")
            if config.get("model") != "vits" or config.get("use_phonemes") is not False:
                raise VoiceUnavailableError("Only the Devanagari character-input VITS config is accepted.")
            try:
                sample_rate = int(config["audio"]["sample_rate"])
            except (KeyError, TypeError, ValueError) as exc:
                raise VoiceUnavailableError("VITS config has no valid audio sample rate.") from exc
            if sample_rate != metadata["sample_rate_hz"]:
                raise VoiceUnavailableError("Model metadata sample rate does not match the VITS config.")

            factory = self._factory
            if factory is None:
                try:
                    installed = importlib.metadata.version("TTS")
                except importlib.metadata.PackageNotFoundError as exc:
                    raise VoiceUnavailableError(f"Coqui TTS {RUNTIME_VERSION} is not installed locally.") from exc
                if installed != RUNTIME_VERSION:
                    raise VoiceUnavailableError(f"Expected Coqui TTS {RUNTIME_VERSION}; found {installed}.")
                if self.device == "cuda":
                    try:
                        import torch
                    except ImportError as exc:
                        raise VoiceUnavailableError("PyTorch is not installed for CUDA inference.") from exc
                    if not torch.cuda.is_available():
                        raise VoiceUnavailableError("CUDA unavailable; no CPU fallback was used.")
                try:
                    from TTS.utils.synthesizer import Synthesizer
                except ImportError as exc:
                    raise VoiceUnavailableError("Coqui TTS Synthesizer could not be imported.") from exc
                factory = Synthesizer

            try:
                self._synthesizer = factory(
                    tts_checkpoint=str(checkpoint_path),
                    tts_config_path=str(config_path),
                    use_cuda=(self.device == "cuda"),
                )
            except Exception as exc:
                self._synthesizer = None
                raise VoiceUnavailableError(f"Coqui VITS checkpoint failed to load locally: {exc}") from exc
            if getattr(self._synthesizer, "output_sample_rate", None) != metadata["sample_rate_hz"]:
                self._synthesizer = None
                raise VoiceUnavailableError("Loaded VITS output sample rate does not match model metadata.")
            self._verified_manifest_sha256 = manifest.manifest_sha256
            return self.runtime_info()

    def unload(self) -> None:
        with self._lock:
            self._synthesizer = None
            self._verified_manifest_sha256 = ""

    def synthesize(self, request: PreparedHindiRequest) -> VoiceAudio:
        if not isinstance(request, PreparedHindiRequest):
            raise TypeError("CoquiVitsBackend expects a PreparedHindiRequest.")
        if request.language != "hi-IN" or request.output_format != "wav":
            raise VoiceUnavailableError("This backend accepts hi-IN Hindi and WAV output only.")
        if any(("A" <= ch <= "Z") or ("a" <= ch <= "z") for ch in request.text):
            raise VoiceUnavailableError("Latin-script text is not supported by Hindi-only CHITRA.")
        with self._lock:
            if self._synthesizer is None or not self._verified_manifest_sha256:
                raise VoiceUnavailableError("Load a checksum-verified local ASSET-007 model before synthesis.")
            model = getattr(self._synthesizer, "tts_model", None)
            if model is None or not hasattr(model, "length_scale"):
                raise VoiceUnavailableError("Loaded VITS runtime does not expose duration control.")
            if not math.isclose(float(request.pitch), 1.0, abs_tol=1e-8):
                raise VoiceUnavailableError("Pitch control is not implemented by this VITS backend yet.")
            settings = request.prosody
            if settings.emotion != "neutral" or any(e != "neutral" for e in settings.sentence_emotions):
                raise VoiceUnavailableError("This neutral VITS checkpoint does not support emotion-conditioned synthesis yet.")
            if settings.breathing_markers:
                raise VoiceUnavailableError("Breathing audio is not synthesized by this backend.")
            plan = plan_prosody(request.text, rate=request.rate, pitch=request.pitch, settings=settings)
            return self._synthesize_plan(plan, request.rate)

    def _synthesize_plan(self, plan: Any, rate: float) -> VoiceAudio:
        synthesizer = self._synthesizer
        sample_rate = int(synthesizer.output_sample_rate)
        model = synthesizer.tts_model
        old_length_scale = float(model.length_scale)
        model.length_scale = 1.0 / float(rate)
        combined: list[float] = []
        try:
            for segment in plan.segments:
                for phrase, pause_ms in self._phrase_parts(segment):
                    if phrase:
                        output = synthesizer.tts(text=phrase, split_sentences=False)
                        samples = self._to_float_samples(output)
                        if len(samples) > _COQUI_TRAILING_PAD_SAMPLES and all(
                            value == 0.0 for value in samples[-_COQUI_TRAILING_PAD_SAMPLES:]
                        ):
                            samples = samples[:-_COQUI_TRAILING_PAD_SAMPLES]
                        if not samples or not all(math.isfinite(value) for value in samples):
                            raise VoiceUnavailableError("VITS returned empty or non-finite audio samples.")
                        gain = 10.0 ** (float(segment.loudness_db) / 20.0)
                        combined.extend(max(-1.0, min(1.0, value * gain)) for value in samples)
                    if pause_ms > 0:
                        combined.extend([0.0] * max(1, round(sample_rate * pause_ms / 1000.0)))
                if segment.pause_after_ms > 0:
                    combined.extend([0.0] * round(sample_rate * segment.pause_after_ms / 1000.0))
        except VoiceUnavailableError:
            raise
        except Exception as exc:
            raise VoiceUnavailableError(f"Local VITS synthesis failed: {exc}") from exc
        finally:
            model.length_scale = old_length_scale

        if not combined or max(abs(value) for value in combined) < 1e-6:
            raise VoiceUnavailableError("VITS produced empty or silent audio.")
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

    @staticmethod
    def _to_float_samples(output: Any) -> list[float]:
        if hasattr(output, "detach"):
            output = output.detach().cpu().tolist()
        elif hasattr(output, "tolist"):
            output = output.tolist()
        if isinstance(output, tuple):
            output = list(output)
        if not isinstance(output, (list, array)):
            raise VoiceUnavailableError("Coqui TTS returned an unsupported waveform object.")
        if output and isinstance(output[0], (list, tuple)):
            if len(output) != 1:
                raise VoiceUnavailableError("Coqui TTS returned an unexpected multi-channel waveform.")
            output = output[0]
        return [float(value) for value in output]

    @staticmethod
    def _phrase_parts(segment: Any) -> list[tuple[str, int]]:
        parts: list[tuple[str, int]] = []
        cursor = 0
        for event in segment.pause_events:
            phrase = segment.text[cursor:event.position].strip()
            if phrase:
                parts.append((phrase, event.duration_ms))
            cursor = event.position
        remainder = segment.text[cursor:].strip()
        if remainder:
            parts.append((remainder, 0))
        return parts or [(segment.text.strip(), 0)]

    def _read_model_metadata(self) -> dict[str, Any]:
        metadata = _read_json(self.model_dir / MODEL_METADATA_FILE, "model metadata")
        expected = {
            "schema_version", "model_id", "revision", "model_family", "language",
            "voice_asset_id", "runtime_name", "runtime_version", "sample_rate_hz",
            "text_input", "phoneme_conditioning", "config_file", "checkpoint_file",
            "permission_file",
        }
        if set(metadata) != expected or metadata.get("schema_version") != 1:
            raise VoiceUnavailableError("Local model metadata schema is invalid.")
        if metadata.get("model_id") != MODEL_ID or metadata.get("model_family") != "vits":
            raise VoiceUnavailableError("Model pack is not the approved CHITRA VITS model identity.")
        if metadata.get("language") != "hi-IN" or metadata.get("voice_asset_id") != self.voice_asset_id:
            raise VoiceUnavailableError("Model pack language or speaker identity does not match ASSET-007 Hindi.")
        if metadata.get("runtime_name") != RUNTIME_NAME or metadata.get("runtime_version") != RUNTIME_VERSION:
            raise VoiceUnavailableError("Model pack runtime must be Coqui TTS 0.22.0.")
        if metadata.get("text_input") != "devanagari_grapheme" or metadata.get("phoneme_conditioning") is not False:
            raise VoiceUnavailableError("Model pack must use Hindi Devanagari character-input VITS.")
        if not isinstance(metadata.get("revision"), str) or not metadata["revision"].strip():
            raise VoiceUnavailableError("Model pack revision is required.")
        if (isinstance(metadata.get("sample_rate_hz"), bool)
                or not isinstance(metadata.get("sample_rate_hz"), int)
                or not 8_000 <= metadata["sample_rate_hz"] <= 48_000):
            raise VoiceUnavailableError("Model pack sample_rate_hz is invalid.")
        _safe_relative_path(metadata.get("config_file"), "config_file")
        _safe_relative_path(metadata.get("checkpoint_file"), "checkpoint_file")
        if metadata.get("permission_file") != PERMISSION_FILE:
            raise VoiceUnavailableError("Model pack must use voice-permission.json.")
        return metadata

    def _read_permission(self, metadata: dict[str, Any]) -> dict[str, Any]:
        permission = _read_json(self.model_dir / metadata["permission_file"], "ASSET-007 permission declaration")
        expected = {
            "schema_version", "voice_asset_id", "owner_attested",
            "training_use_authorized", "inference_use_authorized", "evidence_sha256",
        }
        if set(permission) != expected or permission.get("schema_version") != 1:
            raise VoiceUnavailableError("ASSET-007 permission declaration schema is invalid.")
        if permission.get("voice_asset_id") != self.voice_asset_id:
            raise VoiceUnavailableError("Permission declaration refers to a different voice.")
        if any(permission.get(key) is not True for key in (
            "owner_attested", "training_use_authorized", "inference_use_authorized"
        )):
            raise VoiceUnavailableError("ASSET-007 owner, training-use and inference-use permission gates are not all approved.")
        if not isinstance(permission.get("evidence_sha256"), str) or not _SHA256_RE.fullmatch(permission["evidence_sha256"]):
            raise VoiceUnavailableError("A SHA-256 reference to private permission evidence is required.")
        return permission

    def _resolve_pack_file(self, relative: str, field_name: str) -> Path:
        safe = _safe_relative_path(relative, field_name)
        path = self.model_dir
        for part in safe.parts:
            path = path / part
            if path.is_symlink():
                raise VoiceUnavailableError(f"Symlinked model file is not allowed: {field_name}")
        try:
            resolved = path.resolve(strict=True)
            resolved.relative_to(self.model_dir.resolve(strict=True))
        except (OSError, ValueError) as exc:
            raise VoiceUnavailableError(f"Model file is missing or escapes its bundle: {field_name}") from exc
        if not resolved.is_file():
            raise VoiceUnavailableError(f"Model file is not a regular file: {field_name}")
        return resolved

    def stop(self) -> None:
        # Coqui's synchronous VITS call has no safe in-flight cancellation API.
        return None

    def close(self) -> None:
        self.unload()
