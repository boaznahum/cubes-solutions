"""The pictures of the colour cheat sheet all have one scale: a cube with a shadow face makes a wider picture, not smaller
cubes. This writes each cube picture's width (--w, in stickers) and version into cheat-sheet.html.

    python3 -B tools/beginner-3x3/sheet_widths.py [VERSION]        # after figures.cheat_cubes changed; no Blender needed
"""
import os
import re
import sys

GUIDE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "beginner-3x3")
sys.path.insert(0, GUIDE)
import figures as G  # noqa: E402

WIDE = {}
G.Fig.save = lambda f, name: WIDE.__setitem__(name, f.w)
for fn in (G.fig_cross, G.fig_corners, G.fig_middle, G.fig_yellow_cross, G.fig_corner_cycle, G.fig_twist):
    fn()
page = os.path.join(GUIDE, "cheat-sheet.html")
s = open(page).read()


def one(m):
    version = sys.argv[1] if len(sys.argv) > 1 else m[2]
    return f'<figure style="--w:{WIDE[m[1]] / 30:.1f}"><img src="img/{m[1]}?v={version}"'


s, n = re.subn(r'<figure(?: style="[^"]*")?><img src="img/(cheat-[\w-]+\.svg)\?v=(\w+)"', one, s)
if len(sys.argv) > 1:
    s = re.sub(r'(cheat-swap\.svg\?v=)\w+', r"\g<1>" + sys.argv[1], s)
open(page, "w").write(s)
print(n, "pictures", sorted({round(w / 30, 1) for w in WIDE.values()}))
