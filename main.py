#!/usr/bin/env python3
"""Publish the front page for Sunday 6 December 2026.

The newspaper image is drawn in advance and shipped beside this
program as entry.png (a 1024 by 1024 PNG, under 1 MiB). This program
simply places that finished image where the grader collects it.

Run with the standard library only:

    python3 main.py

The destination folder comes from MAKEFUN_OUTPUT_DIR when it is set
and defaults to /output otherwise.
"""

import os
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
SHIPPED_IMAGE = REPO_ROOT / "entry.png"
TARGET_NAME = "entry.png"


def destination_folder() -> Path:
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(wanted)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def publish() -> Path:
    if not SHIPPED_IMAGE.is_file():
        print(f"missing shipped image: {SHIPPED_IMAGE}", file=sys.stderr)
        raise SystemExit(1)
    target = destination_folder() / TARGET_NAME
    shutil.copyfile(SHIPPED_IMAGE, target)
    # The grader collects the output as another user, so the finished
    # image must be readable by everyone, not just its owner.
    os.chmod(target, 0o644)
    return target


def main() -> None:
    placed = publish()
    size = placed.stat().st_size
    print(f"wrote {placed} ({size} bytes, mode 0644)")


if __name__ == "__main__":
    main()
