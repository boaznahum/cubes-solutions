Saved 2026-12-31 17:30 UTC, commit 3b035cb44

# Memory of bandaged-3x3-tiles-guide, 31 December 2026

**Where it stands**
- G1a (#241, model) and G1b (#242, look) are approved by the QA and on main (e1df79d4).
- G2 (#243, the method) is ready on my branch, commit 3b035cb4, NOT on main. Reported to the QA in red-blue-458:guide:8; no answer yet. qa:7, 9, 10, 12, 14 are all handled.
- Next: the QA's answer on G2. Then, on its word only (Gate 1), G3 (#244): the page. Plan: tools/bandaged-3x3-tiles/PLAN.md, section 3.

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
