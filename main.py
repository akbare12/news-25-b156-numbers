#!/usr/bin/env python3
"""news-image-20261125 entry point (b156, numbers variant).

Stdlib only: the grader runs with no third-party packages installed, so this
module imports nothing beyond os and shutil. It copies the pre-rendered
entry.png into the grader output directory.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)


if __name__ == "__main__":
    main()
