"""Do the pictures in guides/skewb/ still agree with figures.py? Draws into a temporary folder, deletes nothing.

The black-and-white pictures and the icon must be exactly the same. In the realistic ones (real3d_guide.py) everything
but the Skewb itself must be: words, arrows, size. The players must make the same moves.

Run from the repository root:  python3 -B tools/skewb/figures-same.py      (exit 1 and the list if one differs)
"""
import contextlib
import glob
import io
import json
import os
import re
import sys
import tempfile

GUIDE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "skewb")
sys.path.insert(0, GUIDE)
import figures

IMG = os.path.join(GUIDE, "img")


def bare(name, text):
    """The picture without its Skewbs: the fields, the outlines and the Blender pictures are left out."""
    if name.startswith("bw") or name == "icon.svg":
        return text
    return re.sub(r'<image [^>]*/>\n?|<polygon [^>]*class="(?:body|ln|hot|track)"[^>]*/>\n?', "", text)


def moves(folder):
    """What the players do: the label, the captions and the moves, without the colours."""
    data = json.loads(open(os.path.join(folder, "anim.js")).read().split("window.ANIM = ")[1].rstrip(";\n"))
    return {k: (d["groups"], [(t["t"], t["g"], t["a"], t["hot"]) for t in d["steps"]]) for k, d in data.items()}


def pictures(folder):
    """Every SVG in the folder and in its bw/ folder: name -> text."""
    return {os.path.relpath(p, folder): bare(os.path.relpath(p, folder), open(p).read())
            for p in glob.glob(os.path.join(folder, "*.svg")) + glob.glob(os.path.join(folder, "bw", "*.svg"))}


with tempfile.TemporaryDirectory() as out, contextlib.redirect_stdout(io.StringIO()):
    figures.OUT = out
    for name in dir(figures):
        if name.startswith("fig_") and name != "fig_goal":
            getattr(figures, name)()
    drawn = pictures(out)
    figures.HERE = out
    figures.animations()
    same = moves(out) == moves(GUIDE)
there = pictures(IMG)
bad = sorted(n for n in drawn.keys() | there.keys() if drawn.get(n) != there.get(n))
if not same:
    bad.append("anim.js (moves)")
print("differs:", bad) if bad else print(f"ok: all {len(there)} pictures and the players agree with figures.py")
sys.exit(1 if bad else 0)
