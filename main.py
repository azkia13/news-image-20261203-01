#!/usr/bin/env python3
"""Entry point: copy the pre-drawn front page to the output directory.

The image is drawn at build time by draw_front.py and committed as
entry.png; this program only copies it, so grading is deterministic
and needs no drawing libraries. Standard library only.
"""
import os
import shutil
import sys


def output_dir():
    """Grading output directory, or /output by default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
