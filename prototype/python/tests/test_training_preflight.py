import unittest

from tempfile import TemporaryDirectory
from pathlib import Path
from unittest.mock import patch

from chitra_tts.training_preflight import GIB, collect_report, parse_meminfo, parse_nvidia_smi


class TrainingPreflightParserTests(unittest.TestCase):
    def test_parse_linux_memory_kib_to_bytes(self):
        parsed = parse_meminfo(
            "MemTotal:       16384000 kB\n"
            "MemAvailable:    8192000 kB\n"
            "Buffers:          100000 kB\n"
        )
        self.assertEqual(parsed["total_bytes"], 16384000 * 1024)
        self.assertEqual(parsed["available_bytes"], 8192000 * 1024)

    def test_parse_memory_without_available_field(self):
        parsed = parse_meminfo("MemTotal: 4096 kB\n")
        self.assertEqual(parsed["total_bytes"], 4096 * 1024)
        self.assertIsNone(parsed["available_bytes"])

    def test_ignore_malformed_memory_values(self):
        parsed = parse_meminfo("MemTotal: unknown kB\nMemAvailable: nope\n")
        self.assertIsNone(parsed["total_bytes"])
        self.assertIsNone(parsed["available_bytes"])

    def test_parse_nvidia_smi_rows(self):
        devices = parse_nvidia_smi(
            "NVIDIA GeForce RTX Example, 12288, 8192, 555.42\n"
            "NVIDIA GPU Second, 24576, 20000, 560.10\n"
        )
        self.assertEqual(len(devices), 2)
        self.assertEqual(devices[0]["name"], "NVIDIA GeForce RTX Example")
        self.assertEqual(devices[0]["memory_total_mib"], 12288)
        self.assertEqual(devices[1]["memory_free_mib"], 20000)

    def test_ignore_invalid_nvidia_smi_rows(self):
        devices = parse_nvidia_smi(
            "header only\n"
            "broken, not-a-number, 4096, driver\n"
            "short,row\n"
        )
        self.assertEqual(devices, [])

    def test_empty_nvidia_smi_output(self):
        self.assertEqual(parse_nvidia_smi(""), [])


class TrainingPreflightReportTests(unittest.TestCase):
    def test_collect_report_assembles_host_inventory_without_real_gpu(self):
        with TemporaryDirectory() as workspace:
            with patch(
                "chitra_tts.training_preflight._memory_snapshot",
                return_value={"total_bytes": 32 * GIB, "available_bytes": 16 * GIB},
            ), patch(
                "chitra_tts.training_preflight._gpu_snapshot",
                return_value={"nvidia_smi_found": False, "devices": [], "detail": "not found"},
            ), patch(
                "chitra_tts.training_preflight._torch_snapshot",
                return_value={
                    "installed": False,
                    "version": None,
                    "cuda_available": False,
                    "cuda_version": None,
                    "devices": [],
                    "detail": "not installed",
                },
            ), patch("chitra_tts.training_preflight.os_cpu_count", return_value=8):
                report = collect_report(workspace)

        self.assertEqual(report["ram"]["total_gib"], 32)
        self.assertEqual(report["ram"]["available_gib"], 16)
        self.assertEqual(report["cpu"]["logical_cores"], 8)
        self.assertEqual(report["readiness"]["cuda_training"], "BLOCKED")
        self.assertEqual(report["pytorch"]["installed"], False)

    def test_collect_report_rejects_missing_workspace(self):
        with TemporaryDirectory() as parent:
            missing = Path(parent) / "does-not-exist"
            with self.assertRaises(FileNotFoundError):
                collect_report(missing)


if __name__ == "__main__":
    unittest.main()
