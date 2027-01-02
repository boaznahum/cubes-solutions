"""The guide's pictures with the flat Skewb, in a second and without Blender: to check where words and arrows stand, before
real3d_guide.py draws the real ones. Never into the guide itself. Look at them with picture_sheet.cjs.

    python3 -B tools/skewb/flat.py DIR
"""
import os
import sys

GUIDE = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "skewb"))
sys.path.insert(0, GUIDE)
import figures as G  # noqa: E402

if len(sys.argv) != 2 or os.path.realpath(sys.argv[1]).startswith(GUIDE):
    sys.exit(__doc__)
os.makedirs(sys.argv[1], exist_ok=True)
G.OUT = G.HERE = sys.argv[1]
for draw in (G.fig_hold, G.fig_moves, G.fig_whole_turns, G.fig_goal1, G.fig_step1, G.fig_goal2, G.fig_step2, G.fig_sledge_steps,
             G.fig_step3, G.fig_step4):
    draw()
