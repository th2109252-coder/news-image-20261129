"""News-image entry for make.fun (Python 3.13, standard library only).

The entry image is the entry.png beside this file; the program copies it
to /output/entry.png. Outside the grader's container, MAKEFUN_OUTPUT_DIR
stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")

MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def png_size(path):
    """Width and height from a PNG's IHDR chunk, or None if not a PNG."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def refusals(path):
    """Gate limits this picture is past, as one line each (none if within)."""
    found = []
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        found.append(f"picture cap: entry.png is {size} bytes (max {MAX_BYTES})")
    dims = png_size(path)
    if dims is None:
        found.append("picture: entry.png is not a PNG whose size can be read")
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        found.append(
            f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels "
            f"(max {MAX_WIDTH}x{MAX_HEIGHT})"
        )
    return found


os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, DST)
print(f"copied entry.png ({os.path.getsize(DST)} bytes) to {DST}", file=sys.stderr)
for line in refusals(DST):
    print(f"main.py: {line}", file=sys.stderr)
