#!/usr/bin/env python3
"""Draw the Cutest Puppy — entrypoint.

Copies the pre-rendered entry.png (drawn by render.py, same directory)
to the output location. Standard library only: no network, no Pillow,
so it runs in the grader sandbox exactly as it runs here.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
EXPECTED_SHA256 = "389c3727066feff6de2f07a07c397d411857b4f7fe14275cf1522f822b0fda0d"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    with open(SRC, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    if EXPECTED_SHA256 != "PLACEHOLDER" and digest != EXPECTED_SHA256:
        print("entry.png sha256 mismatch: got %s" % digest, file=sys.stderr)
        return 1
    shutil.copyfile(SRC, out)
    print("wrote %d bytes to %s (sha256 %s)"
          % (os.path.getsize(out), out, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
