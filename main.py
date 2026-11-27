#!/usr/bin/env python3
"""Entry point: copy the already-rendered entry.png to /output.

Standard library only. The poster is rendered at build time by render.py
(Pillow); this program only copies the finished image, so the run is
deterministic and byte-identical every time.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear the contents of the output directory, never the directory itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    os.chmod(dest, 0o644)
    print("wrote", dest)


if __name__ == "__main__":
    sys.exit(main())
