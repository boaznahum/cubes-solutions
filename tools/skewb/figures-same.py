"""Does figures.py draw exactly the pictures that are in guides/skewb/img/? Draws into a temporary folder, deletes nothing.

Run from the repository root:  python3 -B tools/skewb/figures-same.py      (exit 1 and the list if one differs)
"""
import contextlib
import glob
import io
import os
import sys
import tempfile

GUIDE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "skewb")
sys.path.insert(0, GUIDE)
import figures

IMG = os.path.join(GUIDE, "img")


def pictures(folder):
    """Every SVG in the folder and in its bw/ folder: name -> text."""
    return {os.path.relpath(p, folder): open(p).read()
            for p in glob.glob(os.path.join(folder, "*.svg")) + glob.glob(os.path.join(folder, "bw", "*.svg"))}


with tempfile.TemporaryDirectory() as out, contextlib.redirect_stdout(io.StringIO()):
    figures.OUT = out
    for name in dir(figures):
        if name.startswith("fig_") and name != "fig_goal":
            getattr(figures, name)()
    drawn = pictures(out)
there = pictures(IMG)
bad = sorted(n for n in drawn.keys() | there.keys() if drawn.get(n) != there.get(n))
print("differs:", bad) if bad else print(f"ok: all {len(there)} pictures are the ones that figures.py draws")
sys.exit(1 if bad else 0)
