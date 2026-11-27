#!/usr/bin/env python3
"""Entry point for make.fun news-image-20261126 (Thursday 26 Nov 2026).

Standard library only: the grader runs with no network and no third-party
packages installed, so this program only copies the pre-rendered image
(entry.png, drawn at build time by gen.py with Pillow) into the output
directory the grader provides. Deterministic: the same bytes every run.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    # The output directory comes from the environment; never write next to
    # main.py because the grader mounts the repository read-only.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    if not os.path.isfile(src):
        print("error: entry.png missing next to main.py", file=sys.stderr)
        return 1
    shutil.copyfile(src, dst)
    # copyfile preserves the exact bytes, so both grader runs are identical.
    print("wrote", dst, os.path.getsize(dst), "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
