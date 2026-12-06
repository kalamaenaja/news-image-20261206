#!/usr/bin/env python3
"""news-image-20261206 — stdlib-only porter (written 6 Dec 2026, post-opening).

Copies the pre-rendered entry.png held in this repository to
$MAKEFUN_OUTPUT_DIR/entry.png (fallback: next to this script), creating the
output directory if it is missing, and chmods the result 0644.

LESSON from 20261205 (must not repeat): the porter MUST honour
$MAKEFUN_OUTPUT_DIR — writing next to __file__ fails in the grader, where
the repo is read-only (/bot). Deterministic: a byte-identical copy, no
network, no PIL needed at run time. The image itself is drawn by
build_image.py (PIL) and ships as entry.png.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or HERE
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    os.chmod(dst, 0o644)
    print("wrote", dst)


if __name__ == "__main__":
    main()
