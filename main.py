#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity.

Writes the entry image (1024x1024 PNG, <= 1 MiB) to
$MAKEFUN_OUTPUT_DIR/entry.png, or /output/entry.png when the
environment variable is not set. Standard library only: the
artwork ships beside this file as entry.png and is copied verbatim.
"""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    data = source.read_bytes()
    # Guard the gate caps before writing: a whole PNG, at most 1 MiB.
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png is not a PNG file")
    if len(data) > 1_048_576:
        raise ValueError("entry.png exceeds the 1 MiB cap")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
