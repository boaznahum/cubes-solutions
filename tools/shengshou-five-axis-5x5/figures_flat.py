"""All pictures as figures.py draws them, flat, in a folder of their own: to compare a change of figures.py with the
guide's img/ without writing there.

    python3 -B tools/shengshou-five-axis-5x5/figures_flat.py DIR
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "shengshou-five-axis-5x5"))
import figures as G  # noqa: E402

G.OUT = sys.argv[1]
os.makedirs(os.path.join(G.OUT, "bw"), exist_ok=True)
G.main()
G.BW = True
G.main()
