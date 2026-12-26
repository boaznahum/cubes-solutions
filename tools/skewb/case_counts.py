"""How often each case of the Skewb guide comes up, over all 540 states with the white face done.

Step 2: how many corners show yellow on top. Step 3: is the yellow centre on top already.
Step 4: how many of the four side centres are right.
Run from the repository root:  python3 tools/skewb/case_counts.py
"""
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "skewb"))
import model as m

corners, centre, sides = Counter(), Counter(), Counter()
for st in m.white_face_states():
    corners[m.yellow_up(st)] += 1
    s = m.step2(st)
    centre[s[(m.U, m.U)] == m.U] += 1
    t = m.step3(s)
    sides[sum(t[(f, f)] == m.f_colour(t, f) for f in (m.F, m.R_, m.B, m.L_))] += 1
print("step 2, corners with yellow on top:", dict(sorted(corners.items())))
print("step 3, yellow centre on top already:", dict(centre))
print("step 4, side centres right:", dict(sorted(sides.items())))
