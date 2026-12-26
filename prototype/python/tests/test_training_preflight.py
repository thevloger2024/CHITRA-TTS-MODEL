import unittest

from chitra_tts.training_preflight import parse_meminfo, parse_nvidia_smi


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


if __name__ == "__main__":
    unittest.main()
