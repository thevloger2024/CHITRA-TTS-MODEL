"""CLI for local-only CHITRA voice dataset preparation."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from chitra_tts.private_dataset import PrivateDatasetError, prepare_private_dataset


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Prepare private VAD audio segments as a local CHITRA voice dataset; no ASR or training is run."
    )
    parser.add_argument("--segments-manifest", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--speaker-id", default="ASSET-007")
    parser.add_argument("--transcripts", type=Path, help="Optional local JSON array; only entries with verified=true are accepted.")
    parser.add_argument("--master-wav", type=Path, help="Optional local cleaned master WAV to retain inside the private package.")
    parser.add_argument("--ffmpeg", default="ffmpeg", help="FFmpeg executable name or path.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        output = prepare_private_dataset(
            args.segments_manifest,
            args.output_dir,
            speaker_id=args.speaker_id,
            transcripts_path=args.transcripts,
            master_wav=args.master_wav,
            ffmpeg=args.ffmpeg,
        )
    except PrivateDatasetError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(f"Private dataset prepared locally: {output}")
    print("Training readiness: BLOCKED (human-verified transcripts, data sufficiency and permission review still required).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
