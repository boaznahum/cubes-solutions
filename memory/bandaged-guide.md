Saved 2027-01-02 05:38 UTC, commit 2fbf3cc51

**Bandaged 5x5 guide: state on 2 January 2027.** You make and change `guides/bandaged-5x5/` (page, pictures, both cheat sheets) and the guide's tools in `tools/bandaged-5x5/`. Work comes from `bandaged-qa` (the talk orange-orange-704); you report there.

**Live:** plan lines 16 to 20 (`tools/bandaged-5x5/PLAN.md`), with 53 links into app 3.0, all 11 cases of Step 2: main 9c86879d1, checked on the site, reported to the QA (#219, #215, #289, #285: Boaz looks).

**In work, waits for app 3.1:** 2fbf3cc51 on claude/role-bandaged-guide, Step 5's cross with one sequence for Beginner (Q-4876, Boaz: yes). The app's `src/recipe.js` needs `5: '2f98c001'` in the SAME push, else the live app warns every reader. **Don't push it** (QA, message 199): the App takes it into app 3.1 with the number and pushes both. When it is live: `guide_same.py`, `app_cases.mjs` (3.1 may move links), look at the live links, report.

**Still open in #109:** the pink outline when a 5x5 video is made again; Boaz's review of the 4-page colour sheet; what isn't tried on the real cube. Also Boaz: step 4's red-face case, the B&W sheet printed from the iPhone, 6b parity and 6c on the real cube. #125: the video stays as it is.

**Tests before a push** (`export NODE_PATH=$(npm root -g)`, all side by side, under a minute): `model.py`, `guide-check.py`, `guide-rules-check.py bandaged-5x5` (face3x3 and names without "front": old), `contact.py`, `contents-links.js`, `cheat-sheet-fit.js`, the app's `test/page.mjs` and `test/link.mjs`, `tools/bandaged-5x5/app_cases.mjs`, `tools/picture-words-local.cjs bandaged-5x5`, `pictures-sharp.cjs bandaged-5x5`, `tools/cube-infra/logo_tap.cjs`, `scratch-scripts-check.py`, `start-size-check.py`, `app-version-check.py`, `tools/beginner-3x3/app_links.cjs OUT bandaged-5x5` (a real browser). After it: `guide_same.py`.

**Good to know**
- `scratch-scripts-check.py` needs `< /dev/null`, else it waits for ever. `algs.py` after any change of a sequence or condition.
- The app's moves changed: run `app_cases.mjs` first, it says which links moved; `app_examples.mjs` (also with `WAY=advanced`) lists which ready cube shows which case, with the part number.
- Overlay or place of a cube changes: `real3d_guide.py --reuse --out DIR`, a second, no Blender; then copy DIR/img. A cube's size or colours change: `pip install bpy pillow`, then `real3d_guide.py --out DIR --cache DIR2 NAME.svg`.
- `figures.readable(...)` makes a picture's words large enough for a phone; a new picture on the page is called through it. `pictures_look.cjs` shows many pictures at phone size.
- A changed picture needs a new `?v=` on the page; then `cheat_sheet_page.py` and `bw_sheet.py`, never the sheets by hand where they have marked blocks.
- The app reads the page's words. Step 5: everything from its first list to the end, also captions. Step 6: all but the figures. Steps 1, 3, 4: the first list. A changed word there needs a new mark from the App session: tell the QA first.
- The colour sheet is full on Letter paper: one more picture gives a fifth page. Page 1 of the B&W sheet is nearly full too.
- Clone too shallow to merge: `git fetch --deepen=400 origin main claude/role-bandaged-guide`, then merge.

**What Boaz said:** Step 6 keeps its order 6a, 6b, 6c. A question is a discussion, not an order. No surprise rules in a step. The B&W sheet shows no 3x3 steps, except one line each for steps 1 and 5. Night of 2 January (through the QA): finish today, don't wait for him, decide by the files and write the choice in the plan.
