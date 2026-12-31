Saved 2026-12-31 18:25 UTC, commit b050c18e5

# Memory of bandaged-3x3-tiles-guide, 31 December 2026, evening

**Where it stands**
- G1a, G1b, G2 (#241 to #243): approved, on main.
- G3 (#244), the page: written, pushed to my branch only, commit b050c18e5 (the work is 1807c5019). Reported to the QA as guide:10, rung. NOT on main: waits for the QA's yes to exactly that commit, then `git push origin HEAD:main`. #244 is `working`.
- All messages up to qa:22 are handled (qa:22: Boaz wants both ways on the page, ours first, Jaap's as the advanced one; done).
- Asked the QA: 130 phone screens long (Polaris 98); should turn-by-turn and the advanced way be pages of their own?
- NEXT, when the QA gives the word: G4 (#245), realistic pictures, then both cheat sheets. G5 (#246): list of guides, sitemap, README row, links into the app, a line in tools/cube-infra/logo_tap.cjs.

**How the page is made** (README of the guide says it too)
- index.html is written by tools/bandaged-3x3-tiles/page.py: change the text there. figures.py draws 189 SVGs (NAME.svg for a phone, NAME-wide.svg), about 15 s; with part of a name only those. Order: figures.py, page.py, page_test.py. A changed picture: raise V in page.py.
- page_test.py solves all 440 shapes and 2,520 exchanges with only the page. To look: page_shots.cjs OUTDIR, shots.cjs OUT.png names.
- Each case is one circle, then look again where the pair is: 16 single circles and two rows of four; same turns as the Solver.
- JAAP in model.py: his 19 sequences in our letters (his U F R L = our R U F B), 38.8 turns on average, 59 at most. Not checked, so only linked: his way to the shape, his solution 2.
- Facts used: a free side always holds the single corner; after a dead end exactly two sides are free. (facts.py)

**Found out**
- Not tried on the real cube; no person has read the page as a beginner. That the Bicube has its blocks in the same places is an assumption.
- guide-rules-check still names only: sitemap (G5), cheat sheets (G4).
- For G4: pip install bpy scipy opencv-python-headless scikit-image in a new container; cube3d.py draws the realistic cube, but its plate() is realistic: shadow faces must stay flat. rembg works (model downloads).
- scratch-scripts-check.py: run it with < /dev/null. role.sh and talk.sh: from the repository's root.
