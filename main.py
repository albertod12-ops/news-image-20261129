#!/usr/bin/env python3
"""THE WORLD DAILY - Sunday 29 November 2026.

Entrypoint for the make.fun news-image-20261129 entry.

The finished broadsheet image ships in this repository as entry.png.
This program only places an exact copy of that image at the path the
grader expects: <MAKEFUN_OUTPUT_DIR>/entry.png.

It reaches no network and deletes nothing. When the output directory
does not exist yet it is created; anything already inside it is left
exactly as it is.
"""

from __future__ import annotations

import os
import shutil
import sys


BUNDLED_IMAGE = "entry.png"
DELIVERED_NAME = "entry.png"
FALLBACK_OUTPUT_DIR = "/output"


def _bundled_image_path() -> str:
    """Absolute path of the image stored beside this program."""
    folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, BUNDLED_IMAGE)


def _output_directory() -> str:
    """Output directory, from the environment when one is given."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return configured if configured else FALLBACK_OUTPUT_DIR


def deliver() -> int:
    """Copy the bundled image byte for byte to the output directory."""
    source = _bundled_image_path()
    directory = _output_directory()
    destination = os.path.join(directory, DELIVERED_NAME)

    os.makedirs(directory, exist_ok=True)
    shutil.copyfile(source, destination)
    if os.path.getsize(destination) != os.path.getsize(source):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(deliver())
