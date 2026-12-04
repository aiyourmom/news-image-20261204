#!/usr/bin/env python3
"""Entry point: copy the pre-rendered front page to the output directory.

Standard library only. The image is rendered at build time by render.py
(Pillow) into entry.png shipped in this repository; this program only
copies those exact bytes, so two runs write identical files.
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
    return 0


if __name__ == "__main__":
    sys.exit(main())
