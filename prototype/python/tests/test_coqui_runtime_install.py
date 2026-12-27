from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_coqui_runtime.py"
SPEC = importlib.util.spec_from_file_location("check_coqui_runtime", SCRIPT)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Could not load the CHITRA Coqui runtime diagnostic script.")
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class CoquiRuntimeContractTests(unittest.TestCase):
    def _valid_contract(self, **overrides):
        values = {
            "python_version": (3, 10),
            "tts_version": "0.22.0",
            "torch_version": "2.2.2+cpu",
            "torchaudio_version": "2.2.2+cpu",
            "cuda_build": False,
            "cuda_available": False,
            "synthesizer_parameters": {"self", "tts_checkpoint", "tts_config_path", "use_cuda"},
        }
        values.update(overrides)
        return values

    def test_accepts_matching_supported_cpu_runtime(self):
        MODULE.validate_runtime_contract(**self._valid_contract())

    def test_accepts_python_311(self):
        MODULE.validate_runtime_contract(**self._valid_contract(python_version=(3, 11)))

    def test_rejects_python_312_training_environment(self):
        with self.assertRaisesRegex(RuntimeError, "Python 3.10/3.11"):
            MODULE.validate_runtime_contract(**self._valid_contract(python_version=(3, 12)))

    def test_rejects_wrong_tts_version(self):
        with self.assertRaisesRegex(RuntimeError, "Expected TTS==0.22.0"):
            MODULE.validate_runtime_contract(**self._valid_contract(tts_version="0.23.0"))

    def test_rejects_mismatched_torch_and_torchaudio(self):
        with self.assertRaisesRegex(RuntimeError, "versions must match"):
            MODULE.validate_runtime_contract(**self._valid_contract(torchaudio_version="2.3.0+cpu"))

    def test_rejects_cuda_build_and_cuda_device(self):
        for overrides in ({"cuda_build": True}, {"cuda_available": True}):
            with self.subTest(overrides=overrides), self.assertRaisesRegex(RuntimeError, "CPU-only"):
                MODULE.validate_runtime_contract(**self._valid_contract(**overrides))

    def test_rejects_adapter_api_drift(self):
        params = {"self", "tts_checkpoint", "use_cuda"}
        with self.assertRaisesRegex(RuntimeError, "tts_config_path"):
            MODULE.validate_runtime_contract(**self._valid_contract(synthesizer_parameters=params))

    def test_live_runtime_import_and_signature(self):
        if sys.version_info[:2] not in MODULE.SUPPORTED_PYTHON:
            self.skipTest("Live Coqui import is restricted to the isolated Python 3.10/3.11 workflow.")
        try:
            report = MODULE.inspect_runtime()
        except (ImportError, ModuleNotFoundError) as exc:
            self.skipTest(f"Optional Coqui runtime not installed in this environment: {exc}")
        self.assertEqual(report["tts"], "0.22.0")
        self.assertEqual(report["device_profile"], "cpu-only")
        self.assertEqual(report["synthesizer_import"], "PASS")
        self.assertFalse(report["model_loaded"])
        self.assertFalse(report["training_started"])


if __name__ == "__main__":
    unittest.main()
