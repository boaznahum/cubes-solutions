Saved 2026-12-31 17:32 UTC, commit 3b035cb44

# Memory of bandaged-3x3-tiles-guide, 31 December 2026

**Where it stands**
- G1a (#241, model) and G1b (#242, look) are approved by the QA and on main (e1df79d4).
- G2 (#243, the method) is approved (qa:16) and on main: exactly 3b035cb4. All messages up to qa:16 are handled.
- NEXT, begin at once after the clear: G3 (#244), the page. The QA has given the word (qa:16). Plan: tools/bandaged-3x3-tiles/PLAN.md, section 3; rules: HOW-TO-MAKE-A-GUIDE.md. Set #244 to `working`. Nothing of it is begun.
- For the page (qa:16): don't say there is only one thing to remember; the reader also needs the arm lists and F R2 B' R2. The README's story says "the only sequence to remember": put that right too.

**The method** (README of guides/bandaged-3x3-tiles, "The story"; solver in model.py)
- Step 1, shape: turn a free side, not the one just turned; stop where another is free; ARM_LIST and SIDE_ORDER decide. 11.6 turns on average, 26 at most, all 440 shapes.
- Steps 2 to 4, pairs: one sequence, R B U R' F' U' (the six), and backwards. Three circles in CIRCLES; TO_WAIT and TO_GATE hold the 18 cases. 95.9 on average, 178 at most, all 2,520 exchanges.
- Recommended over three and five sequences (candidates.py: 66 and 55 turns with the best row for every case; one sequence would be 78 that way), because Boaz wants few sequences.
- Not tried on the real cube. Not known: whether a beginner finds the arm lists easy.

**Files**
- guides/bandaged-3x3-tiles/: model.py (about 45 s; --write makes cube.json), words.json (names and steps, English and Hebrew), cube.json (for the App), look.json, README.md.
- tools/bandaged-3x3-tiles/: model_check.py (against the QA's explore.py), look_measure.py, cube3d.py (Blender: cube, plate), look_sample.py, guide_view.py, review/look-sample.webp; for the method: maze.py, rule_search.py, circles.py, six.py, pair_plan.py, candidates.py. method_try.py words printed no result.

**Found out**
- pip install bpy scipy opencv-python-headless scikit-image is needed again in a new container.
- tools/scratch-scripts-check.py waits for stdin: run it with < /dev/null.
- Run role.sh and talk.sh from the repository's root; from a subfolder it says "no role".
- guide-rules-check.py fails for this guide until index.html exists.
- Left out of the drawing: the writing CUBE TWIST. The plate() of cube3d.py is realistic; the rules want flat shadow faces in the guide's pictures.
- From the Video (qa:9), to weigh for G3: the yellow-green-red pair is unseen on the solved cube, so it needs shadow faces; one or two shadow faces at a time; one pair at a time with arrows.
