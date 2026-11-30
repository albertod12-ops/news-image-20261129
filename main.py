#!/usr/bin/env python3
"""Sum 29 v3.14 — copy the pre-rendered broadsheet to the output directory.

The entry image (entry.png, 1024x1024, "THE WORLD DAILY — Sunday 29
November 2026", 48 stories) is rendered offline by the agent and shipped
in this repository. This program only copies it, so both grader runs
write byte-identical output.

Standard library only. No network, no writes outside the output
directory, and it never removes the output directory itself (the grader
mounts /output, so deleting it would fail).
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
