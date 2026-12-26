#!/usr/bin/env python3
"""Validate a local ASSET-007 R5 archive without extracting private contents."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from chitra_tts.asset007_archive import Asset007ArchiveError, validate_asset007_r5_archive


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, required=True, help="Private local R5 ZIP archive.")
    parser.add_argument("--json-report", type=Path, help="Optional sanitized JSON report; never overwrites.")
    args = parser.parse_args(argv)
    try:
        report = validate_asset007_r5_archive(str(args.archive))
    except (Asset007ArchiveError, OSError) as exc:
        print(json.dumps({
            "status": "INVALID_ARCHIVE",
            "error": str(exc),
            "private_content_emitted": False,
        }, ensure_ascii=False), file=sys.stderr)
        return 2

    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    print(rendered)
    if args.json_report is not None:
        destination = args.json_report.expanduser()
        if destination.exists():
            print("Report path already exists; no overwrite was performed.", file=sys.stderr)
            return 2
        if not destination.parent.is_dir():
            print("Report folder must already exist.", file=sys.stderr)
            return 2
        try:
            with destination.open("x", encoding="utf-8", newline="\n") as stream:
                stream.write(rendered + "\n")
        except OSError as exc:
            print("Sanitized report write failed: " + type(exc).__name__, file=sys.stderr)
            return 2
    return 0 if report["training_readiness"]["ready"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
