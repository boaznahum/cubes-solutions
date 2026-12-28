"""Which pictures of the Skewb guide does a new drawing change, apart from the Blender pictures themselves (their pixels
differ a little with each Blender version)? So that only those are copied into the guide.

Run from the repository root, after  python3 -B tools/skewb/real3d_guide.py --out DIR :
    python3 -B tools/skewb/drawn-changes.py DIR            # the list
    python3 -B tools/skewb/drawn-changes.py DIR --copy     # and copy those into guides/skewb/
"""
import os
import re
import shutil
import sys

GUIDE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "skewb")
new = sys.argv[1]


def bare(path):
    return re.sub(r"base64,[^\"]*", "", open(path).read()) if os.path.exists(path) else None


for folder, _, files in os.walk(new):
    for name in sorted(files):
        rel = os.path.relpath(os.path.join(folder, name), new)
        old = os.path.join(GUIDE, rel if name == "anim.js" else os.path.join("img", rel))
        if bare(old) != bare(os.path.join(folder, name)):
            print("changed:", rel)
            if "--copy" in sys.argv:
                shutil.copy(os.path.join(folder, name), old)
