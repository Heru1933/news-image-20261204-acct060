#!/usr/bin/env python3
"""Entrypoint for the news-image-20261204 submission (account 60).

The submission artwork is a single pre-rendered 1024x1024 newspaper
front page, shipped in this repository as ``entry.png``. This script
places an exact copy of that image where the grader looks for it and
then exits successfully.

Output location, in order of preference:

1. ``$MAKEFUN_OUTPUT_DIR`` when that variable is set, or
2. ``news-image-20261204-acct060-out`` under the system temp dir.

The copy is verified byte-for-byte with SHA-256 before the script
reports success. Only the Python standard library is used, and the
script never writes anything inside its own repository.
"""

import hashlib
import os
import sys
import tempfile
from pathlib import Path

IMAGE_NAME = "entry.png"
SOURCE = Path(__file__).resolve().parent / IMAGE_NAME


def digest(path):
    """SHA-256 hex digest of a file, streamed in 1 MiB chunks."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while True:
            chunk = fh.read(1024 * 1024)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def choose_output_dir():
    """Resolve the output directory from the environment."""
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if wanted:
        return Path(wanted)
    return Path(tempfile.gettempdir()) / "news-image-20261204-acct060-out"


def run():
    if not SOURCE.is_file():
        print("error: %s not found next to main.py" % IMAGE_NAME,
              file=sys.stderr)
        return 1
    target_dir = choose_output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / IMAGE_NAME
    expected = digest(SOURCE)
    with open(SOURCE, "rb") as src, open(target, "wb") as dst:
        while True:
            chunk = src.read(1024 * 1024)
            if not chunk:
                break
            dst.write(chunk)
    actual = digest(target)
    if actual != expected:
        print("error: copied image failed its integrity check",
              file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)"
          % (target, target.stat().st_size, actual[:16]))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
