Saved 2027-01-02 09:53 UTC, commit 5b70c71ca

**Bandaged 5x5 guide: state on 2 January 2027, at the shutdown.** You make and change `guides/bandaged-5x5/` (page, pictures, both cheat sheets) and the guide's tools in `tools/bandaged-5x5/`. Work comes from `bandaged-qa` (the talk orange-orange-704); you report there.

**Live, nothing in work:** plan lines 16 to 20 (`tools/bandaged-5x5/PLAN.md`; #219, #215, #289, #285) and Step 5's cross with one sequence for Beginner (Q-4876, #278), pushed with app 3.1. Checked at the shutdown: 159 files the same on the site, 55 links each open their case, the app knows the page's words. Boaz looks at these issues.

**Still open in #109:** the pink outline when a 5x5 video is made again; Boaz's review of the 4-page colour sheet; what isn't tried on the real cube. Also Boaz: step 4's red-face case, the B&W sheet printed from the iPhone, 6b parity and 6c on the real cube. #125: the video stays as it is.

**Never seen:** the page on a real phone, the sheets on paper.

**Tests before a push** (`export NODE_PATH=$(npm root -g)`, all side by side, under a minute): `model.py`, `algs.py check`, `guide-check.py`, `guide-rules-check.py bandaged-5x5` (face3x3 and names without "front": old), `contact.py`, `contents-links.js`, `cheat-sheet-fit.js`, the app's `test/page.mjs`, `test/link.mjs` and `test/words5.mjs`, `tools/bandaged-5x5/app_cases.mjs`, `tools/picture-words-local.cjs bandaged-5x5`, `pictures-sharp.cjs bandaged-5x5`, `tools/cube-infra/logo_tap.cjs`, `scratch-scripts-check.py < /dev/null` (without it, it waits for ever), `start-size-check.py`, `app-version-check.py`, `tools/beginner-3x3/app_links.cjs OUT bandaged-5x5` (a real browser). A condition changed: also `tools/bandaged-5x5/step345_conditions.py guides/bandaged-5x5 40` and `solve_test.py 10 40 --no-cache`. After the push: `guide_same.py`.

**Good to know**
- The app's moves changed: run `app_cases.mjs` first, it says which links moved; `app_examples.mjs` (also with `WAY=advanced`) lists which ready cube shows which case, with the part number.
- A sequence or a condition changed: `python3 algs.py` (it stamps the page), and `SEQUENCES.md` by hand.
- Overlay or place of a cube changes: `real3d_guide.py --reuse --out DIR`, a second, no Blender; then copy DIR/img. A cube's size or colours change: `pip install bpy pillow`, then `real3d_guide.py --out DIR --cache DIR2 NAME.svg`.
- `figures.readable(...)` makes a picture's words large enough for a phone; a new picture on the page is called through it. `pictures_look.cjs` shows many pictures at phone size.
- A changed picture needs a new `?v=` on the page; then `cheat_sheet_page.py` and `bw_sheet.py`, never the sheets by hand where they have marked blocks.
- The app reads the page's words. Step 5: everything from its first list to the end, also captions there. Step 6: all but the figures. Steps 1, 3, 4: the first list. A changed word there needs a new mark in the app's `src/recipe.js` in the SAME push, else the live app warns every reader: tell the QA first (`page.mjs` prints the mark).
- The colour sheet is full on Letter paper: one more picture gives a fifth page. Page 1 of the B&W sheet is nearly full too.
- Clone too shallow to merge: `git fetch --deepen=400 origin main claude/role-bandaged-guide`, then merge.

**What Boaz said:** Step 6 keeps its order 6a, 6b, 6c. A question is a discussion, not an order. No surprise rules in a step. The B&W sheet shows no 3x3 steps, except one line each for steps 1 and 5.
