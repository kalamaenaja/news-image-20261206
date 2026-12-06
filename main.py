#!/usr/bin/env python3
"""news-image-20261206 — entry porter (stdlib only).

Publishes the pre-rendered entry.png stored in this repository as
$MAKEFUN_OUTPUT_DIR/entry.png. If the environment variable is absent,
the image lands beside this script instead.

The render itself lives in build_image.py (PIL) and ships as entry.png;
this file only moves bytes, so the program is deterministic and needs
no network, no fonts and no imaging library at run time.

The grader runs the repo read-only from /, so the destination MUST come
from $MAKEFUN_OUTPUT_DIR — never from the script's own directory.
"""

import os
import sys

CHUNK = 1024 * 1024
FILENAME = "entry.png"
MODE = 0o644


class Porter:
    """Copies one committed PNG to the grader's output directory."""

    def __init__(self, script_path):
        self.script_dir = os.path.dirname(os.path.abspath(script_path))
        self.source = os.path.join(self.script_dir, FILENAME)

    def destination_dir(self):
        configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
        if configured.strip():
            return configured
        return self.script_dir

    def publish(self):
        target_dir = self.destination_dir()
        os.makedirs(target_dir, exist_ok=True)
        target = os.path.join(target_dir, FILENAME)
        with open(self.source, "rb") as src, open(target, "wb") as dst:
            while True:
                block = src.read(CHUNK)
                if not block:
                    break
                dst.write(block)
        os.chmod(target, MODE)
        return target


def run(argv):
    porter = Porter(argv[0])
    print("wrote", porter.publish())
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv))
