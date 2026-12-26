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

    def test_tester_launcher_does_not_require_prepared_reference_before_gui(self):
        script = (PYTHON_ROOT / "scripts" / "run_chitra_tts_tester.ps1").read_text(encoding="utf-8")
        self.assertIn("$Python", script)
        self.assertIn("$App", script)
        self.assertIn("Write-Warning", script)
        self.assertNotIn("$Reference", script)
        self.assertIn("foreach ($Required in @($Python, $App))", script)


if __name__ == "__main__":
    unittest.main()
