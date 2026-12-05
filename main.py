#!/usr/bin/env python3
"""Entry for make.fun news-image-20261205.

Copies the bundled front-page image (entry.png, 1024x1024) to the output
directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output. Standard
library only; no network. The output directory is created when missing
and is never deleted.
"""
import hashlib
import os
import shutil
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
EXPECTED_SHA256 = "98531bffa1e505079cd645e13493c20a8bb9f2110f764c5e1813129f6a8f177a"


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"missing bundled image: {source}", file=sys.stderr)
        return 1
    data = source.read_bytes()
    if not data.startswith(PNG_MAGIC):
        print("bundled image is not a PNG", file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("bundled image hash mismatch", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
