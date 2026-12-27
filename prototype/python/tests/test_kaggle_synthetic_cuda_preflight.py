from __future__ import annotations

import json
import unittest
from pathlib import Path

NOTEBOOK_PATH = (
    Path(__file__).resolve().parents[1]
    / "notebooks"
    / "kaggle_synthetic_cuda_preflight.ipynb"
)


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
