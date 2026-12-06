#!/usr/bin/env python3
"""Entry point for the news-image-20261205 entry (Python 3.13, stdlib only).

Copies the entry.png beside this file to /output/entry.png (or to the
directory named by MAKEFUN_OUTPUT_DIR when set, for local runs), and
reports on stderr any gate limit the picture is past, so a local run
shows it before submission. The gate takes a whole PNG or JPEG of at
most 1 MiB and 1024 by 1024 pixels; the judge sees exactly the bytes
copied.

Local run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(head: bytes):
    """Width and height from a PNG IHDR or a JPEG frame header, else None."""
    png_magic = b"\x89PNG\r\n\x1a\n"
    if len(head) >= 24 and head[:8] == png_magic and head[12:16] == b"IHDR":
        width, height = struct.unpack(">II", head[16:24])
        return width, height
    if len(head) >= 3 and head[0] == 0xFF and head[1] == 0xD8 and head[2] == 0xFF:
        at = 2
        while at + 9 <= len(head) and head[at] == 0xFF:
            marker = head[at + 1]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                          0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                height, width = struct.unpack(">HH", head[at + 5:at + 9])
                return width, height
            length = struct.unpack(">H", head[at + 2:at + 4])[0]
            at += 2 + length
    return None


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = SRC.read_bytes()
    size = picture_size(data[: 4 * 1024 * 1024])
    refusals = []
    if len(data) > MAX_BYTES:
        refusals.append(
            f"picture cap: entry.png is {len(data):,} bytes "
            f"(max {MAX_BYTES:,})")
    if size is None:
        refusals.append(
            "picture: entry.png is neither a PNG nor a JPEG whose size "
            "can be read (by its first bytes, whatever its name says)")
    elif size[0] > MAX_WIDTH or size[1] > MAX_HEIGHT:
        refusals.append(
            f"picture cap: entry.png is {size[0]}x{size[1]} pixels "
            f"(max {MAX_WIDTH}x{MAX_HEIGHT})")
    facts = (f"{len(data):,} bytes" if size is None
             else f"{len(data):,} bytes, {size[0]}x{size[1]} pixels")
    if refusals:
        print(f"main.py: copied entry.png ({facts}), but the gate refuses "
              f"it ({len(refusals)} reason{'s' if len(refusals) != 1 else ''}):",
              file=sys.stderr)
        for line in refusals:
            print(f"  {line}", file=sys.stderr)
        return 1
    shutil.copyfile(SRC, out_dir / "entry.png")
    print(f"main.py: copied entry.png ({facts})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
