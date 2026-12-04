#!/usr/bin/env python3
"""news-image-20261204 entrypoint (Python 3.13, standard library only).

Copies the pre-drawn entry.png shipped in this repository to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png). Deterministic:
a plain byte copy, so both runs write identical bytes.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
