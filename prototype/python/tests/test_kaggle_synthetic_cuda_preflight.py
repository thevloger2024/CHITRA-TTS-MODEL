from __future__ import annotations

import ast
import json
import unittest
from pathlib import Path

NOTEBOOK = (
NOTEBOOK_PATH = (
    Path(__file__).resolve().parents[1]
    / "notebooks"
    / "kaggle_synthetic_cuda_preflight.ipynb"
)


class KaggleSyntheticCudaPreflightTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
        cls.code_cells = [
            cell for cell in cls.notebook.get("cells", [])
            if cell.get("cell_type") == "code"
        ]
        cls.code = "\n\n".join(
            "".join(cell.get("source", [])) for cell in cls.code_cells
        )

    def test_notebook_has_valid_nbformat_and_clean_outputs(self):
        self.assertEqual(self.notebook.get("nbformat"), 4)
        self.assertGreaterEqual(self.notebook.get("nbformat_minor", 0), 5)
        self.assertTrue(self.code_cells)
        for cell in self.code_cells:
            self.assertIsNone(cell.get("execution_count"))
            self.assertEqual(cell.get("outputs"), [])

    def test_every_code_cell_parses_as_python(self):
        for index, cell in enumerate(self.code_cells):
            source = "".join(cell.get("source", []))
            with self.subTest(cell=index):
                ast.parse(source)

    def test_notebook_reports_required_runtime_and_result_fields(self):
        required = {
            "python_version",
            "pytorch_version",
            "torchaudio_version",
            "tts_version",
            "cuda_runtime_version",
            "cuda_visible_to_pytorch",
            "cuda_devices",
            "kaggle_working_free_bytes",
            "cuda_synthetic_step",
            "pinned_chitra_trainer_stack",
        }
        for field in required:
            with self.subTest(field=field):
                self.assertIn(f'"{field}"', self.code)

    def test_cuda_and_trainer_results_are_separate(self):
        self.assertIn('"cuda_synthetic_step"', self.code)
        self.assertIn('"pinned_chitra_trainer_stack"', self.code)
        self.assertIn('"PASS"', self.code)
        self.assertIn('"BLOCKED"', self.code)
        all_source = "\n".join(
            "".join(cell.get("source", [])) for cell in self.notebook["cells"]
        )
        self.assertIn("TTS 0.22.0", all_source)

    def test_synthetic_step_uses_cuda_and_optimizer_only(self):
        tree = ast.parse(self.code)
        call_names = {
            ast.unparse(node.func)
            for node in ast.walk(tree)
            if isinstance(node, ast.Call)
        }
        self.assertIn("torch.randn", call_names)
        self.assertIn("torch.nn.Linear", call_names)
        self.assertIn("torch.optim.SGD", call_names)
        self.assertIn("loss.backward", call_names)
        self.assertIn("optimizer.step", call_names)
        self.assertIn("torch.cuda.synchronize", call_names)
        self.assertIn('torch.device("cuda:0")', self.code)
        self.assertNotIn('torch.device("cpu")', self.code)

    def test_notebook_code_has_no_install_network_secret_or_data_access(self):
        forbidden = (
            "HF_TOKEN",
            "os.environ",
            "kaggle_secrets",
            "requests.",
            "urllib.",
            "socket.",
            "subprocess.",
            "pip install",
            "!pip",
            "%pip",
            "wget ",
            "curl ",
            "huggingface_hub",
            "drive.mount",
            "torch.save",
            "torch.load",
            "torchaudio.save",
            "open(",
            ".write_text(",
            ".write_bytes(",
            "private_voice",
            "ASSET-007",
            "rasa",
        )
        lowered = self.code.lower()
        for item in forbidden:
            with self.subTest(item=item):
                self.assertNotIn(item.lower(), lowered)

    def test_storage_check_is_limited_to_kaggle_working(self):
        self.assertIn('Path("/kaggle/working")', self.code)
        self.assertIn("shutil.disk_usage(working_path)", self.code)
        self.assertNotIn("Path.home()", self.code)
class KaggleSyntheticCudaNotebookTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
        cls.cells = cls.notebook["cells"]
        cls.code = "\n".join(
            "".join(cell.get("source", []))
            for cell in cls.cells
            if cell.get("cell_type") == "code"
        )

    def test_notebook_uses_valid_nbformat_and_python_kernel(self):
        self.assertEqual(self.notebook["nbformat"], 4)
        self.assertGreaterEqual(self.notebook["nbformat_minor"], 2)
        self.assertEqual(self.notebook["metadata"]["kernelspec"]["name"], "python3")
        self.assertEqual(self.notebook["metadata"]["kaggle"]["accelerator"], "GPU")
        self.assertTrue(self.notebook["metadata"]["kaggle"]["isGpuEnabled"])
        self.assertTrue(self.notebook["metadata"]["kaggle"]["dataSources"] == [])

    def test_all_python_cells_compile(self):
        code_cells = [
            "".join(cell.get("source", []))
            for cell in self.cells
            if cell.get("cell_type") == "code"
        ]
        self.assertGreaterEqual(len(code_cells), 1)
        for index, source in enumerate(code_cells):
            with self.subTest(cell=index):
                compile(source, f"<kaggle-notebook-cell-{index}>", "exec")

    def test_cuda_probe_runs_only_a_small_synthetic_optimizer_step(self):
        for required in (
            "torch.cuda.is_available()",
            "torch.randn((4, 32)",
            "torch.randn((4, 8)",
            "loss.backward()",
            "optimizer.step()",
            "torch.cuda.synchronize",
            "SYNTHETIC_CUDA_PASS",
        ):
            with self.subTest(required=required):
                self.assertIn(required, self.code)

    def test_trainer_stack_and_gpu_result_are_reported_separately(self):
        self.assertIn('"synthetic_cuda_step"', self.code)
        self.assertIn('"trainer_runtime_preflight"', self.code)
        self.assertIn("TTS==0.22.0", self.code)
        self.assertIn("SUPPORTED_CHITRA", self.code) if "SUPPORTED_CHITRA" in self.code else self.assertIn("(3, 10)", self.code)
        self.assertIn("synthesizer_api", self.code)
        self.assertIn("import torchaudio", self.code)
        self.assertIn("torchaudio_import_ok", self.code)
        self.assertIn('report["synthetic_cuda_step"]["status"] == "PASS"', self.code)

    def test_notebook_does_not_access_data_credentials_network_or_write_models(self):
        forbidden = (
            "HF_TOKEN",
            "ai4bharat/Rasa",
            "private_voice",
            "ASSET-007",
            "load_dataset",
            "huggingface_hub",
            "requests.",
            "urllib.",
            "urlopen(",
            "wget ",
            "pip install",
            "git clone",
            "torch.save(",
            "torch.load(",
            "synthesize_rasa",
            "soundfile",
            "torchaudio.save",
            "os.environ",
            "os.getenv(",
            "write_text(",
            "write_bytes(",
        )
        lowered = self.code.casefold()
        for token in forbidden:
            with self.subTest(token=token):
                self.assertNotIn(token.casefold(), lowered)

    def test_notebook_has_no_execution_outputs_saved(self):
        for cell in self.cells:
            if cell.get("cell_type") == "code":
                self.assertIsNone(cell.get("execution_count"))
                self.assertEqual(cell.get("outputs", []), [])


if __name__ == "__main__":
    unittest.main()
