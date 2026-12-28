"""The pictures of Step 2 and Advanced with the drawn cube, in a second, to judge the layout before the slow real3d_guide.py.
Nothing in guides/2x2/img/ changes.

Run from the repository root:  python3 -B tools/2x2/flat.py OUTDIR
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "2x2"))
import figures as G  # noqa: E402

G.OUT = sys.argv[1]
os.makedirs(G.OUT, exist_ok=True)
G.fig_step2()
G.fig_swap()
