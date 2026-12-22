#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity.

Writes the entry image (1024x1024 PNG, <= 1 MiB) to
$MAKEFUN_OUTPUT_DIR/entry.png, or /output/entry.png when the
environment variable is not set. Standard library only: the
artwork ships beside this file as entry.png and is copied verbatim.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.png")


if __name__ == "__main__":
    main()
