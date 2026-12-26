"""Read-only host diagnostics for a future, explicitly approved CHITRA training stack.

This module does not install packages, download weights, access hosted TTS services,
read private voice data, or start training.
"""
from __future__ import annotations

import argparse
import csv
import ctypes
import json
import platform
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


GIB = 1024 ** 3


def parse_meminfo(text: str) -> dict[str, int | None]:
    """Parse Linux /proc/meminfo values into bytes."""
    values: dict[str, int] = {}
    for line in text.splitlines():
        if ":" not in line:
            continue
        key, raw = line.split(":", 1)
        fields = raw.strip().split()
        if not fields:
            continue
        try:
            value = int(fields[0])
        except ValueError:
            continue
        # Linux reports kB (1024-byte units) for these fields.
        values[key] = value * 1024 if len(fields) > 1 and fields[1].lower() == "kb" else value

    return {
        "total_bytes": values.get("MemTotal"),
        "available_bytes": values.get("MemAvailable"),
    }


def parse_nvidia_smi(output: str) -> list[dict[str, Any]]:
    """Parse nvidia-smi CSV output; malformed rows are ignored."""
    devices: list[dict[str, Any]] = []
    for row in csv.reader(output.splitlines(), skipinitialspace=True):
        if len(row) < 4:
            continue
        name, memory_total, memory_free, driver = (part.strip() for part in row[:4])
        try:
            total_mib = int(memory_total)
            free_mib = int(memory_free)
        except ValueError:
            continue
        devices.append(
            {
                "name": name,
                "memory_total_mib": total_mib,
                "memory_free_mib": free_mib,
                "driver_version": driver,
            }
        )
    return devices


def _windows_memory() -> dict[str, int | None] | None:
    class MEMORYSTATUSEX(ctypes.Structure):
        _fields_ = [
            ("dwLength", ctypes.c_ulong),
            ("dwMemoryLoad", ctypes.c_ulong),
            ("ullTotalPhys", ctypes.c_ulonglong),
            ("ullAvailPhys", ctypes.c_ulonglong),
            ("ullTotalPageFile", ctypes.c_ulonglong),
            ("ullAvailPageFile", ctypes.c_ulonglong),
            ("ullTotalVirtual", ctypes.c_ulonglong),
            ("ullAvailVirtual", ctypes.c_ulonglong),
            ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
        ]

    status = MEMORYSTATUSEX()
    status.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
    try:
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
            return {
                "total_bytes": int(status.ullTotalPhys),
                "available_bytes": int(status.ullAvailPhys),
            }
    except (AttributeError, OSError):
        return None
    return None


def _memory_snapshot() -> dict[str, int | None]:
    if sys.platform.startswith("linux"):
        try:
            parsed = parse_meminfo(Path("/proc/meminfo").read_text(encoding="utf-8"))
            if parsed["total_bytes"] is not None:
                return parsed
        except OSError:
            pass

    if sys.platform == "win32":
        result = _windows_memory()
        if result is not None:
            return result

    # Optional fallback for macOS and other platforms. The core package remains
    # dependency-free when psutil is not installed.
    try:
        import psutil  # type: ignore[import-not-found]

        memory = psutil.virtual_memory()
        return {
            "total_bytes": int(memory.total),
            "available_bytes": int(memory.available),
        }
    except (ImportError, OSError, AttributeError):
        return {"total_bytes": None, "available_bytes": None}


def _gpu_snapshot() -> dict[str, Any]:
    executable = shutil.which("nvidia-smi")
    if not executable:
        return {
            "nvidia_smi_found": False,
            "devices": [],
            "detail": "nvidia-smi was not found on PATH",
        }

    query = [
        executable,
        "--query-gpu=name,memory.total,memory.free,driver_version",
        "--format=csv,noheader,nounits",
    ]
    try:
        result = subprocess.run(
            query,
            check=False,
            capture_output=True,
            text=True,
            timeout=8,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {
            "nvidia_smi_found": True,
            "devices": [],
            "detail": f"nvidia-smi could not be queried: {type(exc).__name__}",
        }

    devices = parse_nvidia_smi(result.stdout) if result.returncode == 0 else []
    detail = "GPU query succeeded" if devices else (result.stderr.strip() or "No NVIDIA GPU was reported")
    return {
        "nvidia_smi_found": True,
        "devices": devices,
        "detail": detail,
    }


def _torch_snapshot() -> dict[str, Any]:
    try:
        import torch  # type: ignore[import-not-found]
    except ImportError:
        return {
            "installed": False,
            "version": None,
            "cuda_available": False,
            "cuda_version": None,
            "devices": [],
            "detail": "PyTorch is not installed in this Python environment",
        }
    except Exception as exc:  # A broken binary/driver install must be visible.
        return {
            "installed": None,
            "version": None,
            "cuda_available": False,
            "cuda_version": None,
            "devices": [],
            "detail": f"PyTorch import failed: {type(exc).__name__}: {exc}",
        }

    devices: list[dict[str, Any]] = []
    try:
        cuda_available = bool(torch.cuda.is_available())
        if cuda_available:
            for index in range(torch.cuda.device_count()):
                props = torch.cuda.get_device_properties(index)
                devices.append(
                    {
                        "index": index,
                        "name": props.name,
                        "memory_total_gib": round(props.total_memory / GIB, 2),
                    }
                )
        return {
            "installed": True,
            "version": str(torch.__version__),
            "cuda_available": cuda_available,
            "cuda_version": getattr(torch.version, "cuda", None),
            "devices": devices,
            "detail": "PyTorch import and CUDA probe completed",
        }
    except Exception as exc:
        return {
            "installed": True,
            "version": str(torch.__version__),
            "cuda_available": False,
            "cuda_version": getattr(torch.version, "cuda", None),
            "devices": devices,
            "detail": f"PyTorch device probe failed: {type(exc).__name__}: {exc}",
        }


def collect_report(workspace: str | Path = ".") -> dict[str, Any]:
    """Collect OS, Python, CPU, RAM, disk, NVIDIA and PyTorch facts."""
    path = Path(workspace).expanduser().resolve()
    if not path.exists():
        raise FileNotFoundError(f"Workspace does not exist: {path}")
    if not path.is_dir():
        raise NotADirectoryError(f"Workspace is not a directory: {path}")

    memory = _memory_snapshot()
    disk = shutil.disk_usage(path)
    torch_info = _torch_snapshot()
    python_ok = sys.version_info >= (3, 10)

    return {
        "scope": "read-only host inventory; not proof of model or dataset readiness",
        "os": platform.platform(),
        "python": {
            "version": platform.python_version(),
            "executable": sys.executable,
            "compatible_with_chitra_contracts": python_ok,
        },
        "cpu": {
            "logical_cores": os_cpu_count(),
            "architecture": platform.machine(),
            "processor": platform.processor() or "not reported",
        },
        "ram": {
            "total_gib": _to_gib(memory["total_bytes"]),
            "available_gib": _to_gib(memory["available_bytes"]),
        },
        "storage": {
            "workspace": str(path),
            "total_gib": round(disk.total / GIB, 2),
            "free_gib": round(disk.free / GIB, 2),
        },
        "nvidia": _gpu_snapshot(),
        "pytorch": torch_info,
        "readiness": {
            "python_contracts": "PASS" if python_ok else "BLOCKED",
            "pytorch_runtime": "PASS" if torch_info["installed"] is True else "BLOCKED",
            "cuda_training": "PASS" if torch_info["cuda_available"] else "BLOCKED",
            "note": (
                "A passing host probe does not approve a model, dataset, speaker use, "
                "training run, or release."
            ),
        },
    }


def os_cpu_count() -> int | None:
    # Kept separate for straightforward unit-test patching.
    import os

    return os.cpu_count()


def _to_gib(value: int | None) -> float | None:
    return round(value / GIB, 2) if value is not None else None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only CHITRA training host preflight")
    parser.add_argument("--workspace", default=".", help="Existing directory whose storage is measured")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    parser.add_argument(
        "--require-cuda",
        action="store_true",
        help="Return exit code 2 unless PyTorch can see a CUDA GPU",
    )
    args = parser.parse_args(argv)

    try:
        report = collect_report(args.workspace)
    except (OSError, ValueError) as exc:
        print(f"Preflight failed: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        print("CHITRA TRAINING HOST PREFLIGHT")
        print(f"OS: {report['os']}")
        print(f"Python: {report['python']['version']} ({report['python']['executable']})")
        print(f"CPU: {report['cpu']['logical_cores']} logical cores; {report['cpu']['architecture']}")
        print(f"RAM: {report['ram']['total_gib']} GiB total; {report['ram']['available_gib']} GiB available")
        print(f"Workspace free storage: {report['storage']['free_gib']} GiB at {report['storage']['workspace']}")
        print(f"NVIDIA: {report['nvidia']['detail']}")
        if report["nvidia"]["devices"]:
            for device in report["nvidia"]["devices"]:
                print(
                    f"  - {device['name']}: {device['memory_total_mib']} MiB VRAM "
                    f"({device['memory_free_mib']} MiB free), driver {device['driver_version']}"
                )
        print(
            "PyTorch: "
            f"{report['pytorch']['version'] or 'not available'}; "
            f"CUDA available={report['pytorch']['cuda_available']}; "
            f"CUDA build={report['pytorch']['cuda_version']}"
        )
        for name, state in report["readiness"].items():
            if name != "note":
                print(f"{name}: {state}")
        print(f"NOTE: {report['readiness']['note']}")

    if not report["python"]["compatible_with_chitra_contracts"]:
        return 2
    if args.require_cuda and not report["pytorch"]["cuda_available"]:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
