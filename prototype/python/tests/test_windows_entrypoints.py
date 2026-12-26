from pathlib import Path
import unittest


PROJECT_ROOT = Path(__file__).resolve().parents[3]
PYTHON_ROOT = PROJECT_ROOT / "prototype" / "python"


class WindowsEntrypointContractTests(unittest.TestCase):
    def test_root_setup_entrypoint_calls_pinned_setup_and_download(self):
        script = (PROJECT_ROOT / "SETUP-CHITRA-TEST.ps1").read_text(encoding="utf-8")
        self.assertIn(r'Join-Path $ProjectRoot "prototype\python"', script)
        self.assertIn(r'Join-Path $PythonRoot "scripts\setup_indicf5_windows.ps1"', script)
        self.assertIn(r'Join-Path $PythonRoot "scripts\download_indicf5_model.ps1"', script)
        self.assertIn("$PSScriptRoot", script)
        self.assertNotIn("ExecutionPolicy Bypass", script)
        self.assertNotIn("RunAs", script)
        self.assertNotIn("$IsWindows", script)  # Windows PowerShell 5.1 compatibility

    def test_root_start_entrypoint_calls_existing_tester_launcher(self):
        script = (PROJECT_ROOT / "START-CHITRA-TEST.ps1").read_text(encoding="utf-8")
        self.assertIn(r'Join-Path $ProjectRoot "prototype\python\scripts\run_chitra_tts_tester.ps1"', script)
        self.assertIn("$PSScriptRoot", script)
        self.assertNotIn("ExecutionPolicy Bypass", script)

    def test_root_setup_preflights_architecture_tools_and_disk_space(self):
        script = (PROJECT_ROOT / "SETUP-CHITRA-TEST.ps1").read_text(encoding="utf-8")
        for contract in (
            "Python Launcher",
            "-3.10",
            "struct.calcsize('P') * 8",
            'Get-Command "git"',
            '"ffmpeg", "ffprobe"',
            "AvailableFreeSpace",
            "8GB",
        ):
            self.assertIn(contract, script)
        self.assertNotIn("ExecutionPolicy Bypass", script)
        self.assertNotIn("RunAs", script)

    def test_download_pins_model_revision_and_verifies_local_hash_manifest(self):
        script = (PYTHON_ROOT / "scripts" / "download_indicf5_model.ps1").read_text(encoding="utf-8")
        self.assertIn('ai4bharat/IndicF5', script)
        self.assertIn('fb652a96e508091045890dae5bb99fe511facbcf', script)
        self.assertIn("1402789408", script)
        self.assertIn("chitra_tts.model_integrity create", script)
        self.assertIn("chitra_tts.model_integrity verify $ModelDir --hashes", script)
        self.assertIn("model.py", script)
        self.assertNotIn("ExecutionPolicy Bypass", script)

    def test_python_setup_checks_x64_and_records_resolved_versions(self):
        script = (PYTHON_ROOT / "scripts" / "setup_indicf5_windows.ps1").read_text(encoding="utf-8")
        self.assertIn("struct.calcsize('P') * 8", script)
        self.assertIn("64-bit Python 3.10", script)
        self.assertIn("CHITRA-runtime-freeze.txt", script)
        self.assertIn("pip check", script)

    def test_gui_invalidates_reference_transcript_when_source_or_crop_changes(self):
        app = (PYTHON_ROOT / "tester_app.py").read_text(encoding="utf-8")
        self.assertIn("reference_var.trace_add", app)
        self.assertIn("start_var.trace_add", app)
        self.assertIn("duration_var.trace_add", app)
        self.assertIn("reference_selection_signature", app)
        self.assertIn("_validated_reference_transcript", app)
        self.assertIn("फिर से Prepare & Listen दबाएँ", app)

    def test_tester_launcher_does_not_require_prepared_reference_before_gui(self):
        script = (PYTHON_ROOT / "scripts" / "run_chitra_tts_tester.ps1").read_text(encoding="utf-8")
        self.assertIn("$Python", script)
        self.assertIn("$App", script)
        self.assertIn("Write-Warning", script)
        self.assertNotIn("$Reference", script)
        self.assertIn("foreach ($Required in @($Python, $App))", script)


if __name__ == "__main__":
    unittest.main()
