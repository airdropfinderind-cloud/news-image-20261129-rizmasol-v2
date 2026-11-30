#!/usr/bin/env python3
"""main.py — v2 entry program (copy-only, stdlib only).

Copies entry.png (the image this repo holds) to the output directory.
The image itself is built by draw.py; this program never redraws it,
so two runs always produce byte-identical output.

Output directory: $MAKEFUN_OUTPUT_DIR, or argv[1], or the current directory.
Output file: entry.png
"""
import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
MAX_BYTES = 1_048_576


def fail(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    return 1


def check_png(path):
    """Validate PNG magic, IHDR size 1024x1024, and file size <= 1 MiB."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        return f"{path} is {len(data)} bytes, over the 1 MiB limit"
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return f"{path} is not a PNG file"
    # IHDR: length 13, type IHDR, then width/height as big-endian uint32
    if len(data) < 33 or data[12:16] != b"IHDR":
        return f"{path} has no valid IHDR chunk"
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        return f"{path} is {width}x{height}, must be 1024x1024"
    return None


def main():
    if not SRC.is_file():
        return fail(f"source image missing: {SRC}")
    err = check_png(SRC)
    if err:
        return fail(err)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or
                   (sys.argv[1] if len(sys.argv) > 1 else ".")).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = (out_dir / "entry.png").resolve()
    if dst == SRC.resolve():
        return fail(f"output {dst} is the source file itself; "
                    "set MAKEFUN_OUTPUT_DIR to a different directory")
    src_bytes = SRC.read_bytes()
    src_sha = hashlib.sha256(src_bytes).hexdigest()
    shutil.copyfile(SRC, dst)
    # read back and confirm the copy is byte-identical to the source
    dst_bytes = dst.read_bytes()
    dst_sha = hashlib.sha256(dst_bytes).hexdigest()
    if dst_bytes != src_bytes or dst_sha != src_sha:
        return fail(f"copy mismatch: {dst} differs from {SRC}")
    print(f"copied {SRC} -> {dst}")
    print(f"sha256 source: {src_sha}")
    print(f"sha256 output: {dst_sha}")
    print(f"bytes: {dst.stat().st_size}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
