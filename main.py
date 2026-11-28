#!/usr/bin/env python3
"""news-image-20261127 entry.

Copies the rendered front page (entry.png, drawn in this session from
reporting dated Friday 27 November 2026) to /output/entry.png.

The program takes no input, uses no network and writes the same bytes on
every run: the image is a fixed file in this repository.
"""

import os
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    data = src.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if len(data) > 1048576:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    dst.write_bytes(data)
    print(f"wrote {dst} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
