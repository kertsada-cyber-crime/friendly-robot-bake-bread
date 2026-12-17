#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread.

Entry for the make.fun bounty
`u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef`.

The artwork (`entry.png`, 1024x1024) is an original procedural vector
illustration drawn from scratch with PIL: a tiny, earnest teal kitchen
robot in a flour-dusted chef's hat and apron, proudly holding a
hilariously lopsided sourdough loaf overhead in a warm, simple kitchen.

This program uses only the Python standard library. It copies the
shipped `entry.png` next to this file to `/output/entry.png`, so the
entry reproduces byte-identically on the grader (which has no imaging
libraries installed).
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote /output/entry.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
