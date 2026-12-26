"""Steps 1 and 2 of the Skewb guide with shadow faces, a suggestion for Boaz: the pictures and a page to look at.

The hidden faces float beside the puzzle, seen through it, as in the bandaged 5x5: left, back and bottom in the goals,
the bottom in Step 1's twist cases. The site's own pictures in guides/skewb/img/ are not touched.
Run from the repository root:
    python3 -B tools/skewb/shadow_faces.py OUT_DIR
Then: NODE_PATH=$(npm root -g) node tools/skewb/part-shot.js PICTURE.png step1 step2 OUT_DIR/shadow.html
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
GUIDE = os.path.join(ROOT, "guides", "skewb")
sys.path.insert(0, GUIDE)
import figures

out = os.path.abspath(sys.argv[1])
os.makedirs(out, exist_ok=True)
figures.OUT, figures.SHADOWS = out, True
figures.fig_goal1()
figures.fig_step1()
figures.fig_goal2()

page = open(os.path.join(GUIDE, "index.html")).read()
page = page.replace("<head>", f'<head>\n<base href="file://{GUIDE}/">', 1)
page = re.sub(r"img/(goal1|s1-twist|goal2)\.svg\?v=\w+", rf"file://{out}/\1.svg", page)
for old, step in (("The goal of Step 1, seen a little from below. Grey pieces can be anything.", 1),
                  ("The goal of Step 2. Grey pieces can be anything.", 2)):
    assert old in page
    page = page.replace(old, f"The goal of Step {step}. The left, back and bottom faces are hidden, so they float "
                             "beside the puzzle, seen through it. Grey pieces can be anything.")
open(os.path.join(out, "shadow.html"), "w").write(page)
