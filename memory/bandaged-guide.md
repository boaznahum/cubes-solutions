Saved 2027-01-02 01:47 UTC, commit 7077cbaad

**Bandaged 5x5 guide: state on 2 January 2027.** You make and change `guides/bandaged-5x5/` (page, pictures, both cheat sheets) and the guide's tools in `tools/bandaged-5x5/`. Work comes from `bandaged-qa` (the talk orange-orange-704); you report there.

**In work:** plan lines 16 to 20 (`tools/bandaged-5x5/PLAN.md`) are done in commit 7077cbaad on the role branch; reported to the QA (message guide:15). **Not on main: it waits for the QA's yes for exactly that commit.** After the yes: `git push origin HEAD:main` (main moved: merge, run the checks, ask again), look at the live page, `tools/picture-words.cjs bandaged-5x5`, `guide_same.py`, and the text "live, Boaz looks" for #219, #215, #289, #285 through the QA (only the manager writes to issues).

**Still open:** Step 2 cases 2, 10 and 11 have no link: the app's `src/link.js` finds no part of Step 2 in cubes that begin there. When the App has repaired it: links to c09 (2), c05 (10), c11 (11); `app_examples.mjs` gives the part numbers, `app_cases.mjs` proves them.
In #109: the pink outline when a 5x5 video is made again; Boaz's review of the 4-page colour sheet; what isn't tried on the real cube. Also Boaz: step 4's red-face case, the B&W sheet printed from the iPhone, 6b parity and 6c on the real cube. #125: the video stays as it is.

**Tests before a push** (`export NODE_PATH=$(npm root -g)`, all side by side, under a minute): `model.py`, `guide-check.py`, `guide-rules-check.py bandaged-5x5` (face3x3 and names without "front": old), `contact.py`, `contents-links.js`, `cheat-sheet-fit.js`, the app's `test/page.mjs` and `test/link.mjs`, `tools/bandaged-5x5/app_cases.mjs`, `tools/picture-words-local.cjs bandaged-5x5`, `pictures-sharp.cjs bandaged-5x5`, `tools/cube-infra/logo_tap.cjs`, `scratch-scripts-check.py`, `start-size-check.py`.

**Good to know**
- Overlay or place of a cube changes: `real3d_guide.py --reuse --out DIR`, a second, no Blender; then copy DIR/img. A cube's size or colours change: `pip install bpy pillow`, then `real3d_guide.py --out DIR --cache DIR2 NAME.svg`.
- `figures.readable(...)` makes a picture's words large enough for a phone; a new picture on the page is called through it. `pictures_look.cjs` shows many pictures at phone size.
- A changed picture needs a new `?v=` on the page; then `cheat_sheet_page.py` and `bw_sheet.py`, never the sheets by hand where they have marked blocks.
- The app reads the page's words. Step 5: everything from its first list to the end, also captions. Step 6: all but the figures. Steps 1, 3, 4: the first list. A changed word there needs a new mark from the App session: tell the QA first.
- The colour sheet is full on Letter paper: one more picture gives a fifth page. Page 1 of the B&W sheet is nearly full too.
- Clone too shallow to merge: `git fetch --deepen=400 origin main claude/role-bandaged-guide`, then merge.

**What Boaz said:** Step 6 keeps its order 6a, 6b, 6c. A question is a discussion, not an order. No surprise rules in a step. The B&W sheet shows no 3x3 steps, except one line each for steps 1 and 5. Night of 2 January (through the QA): finish today, don't wait for him, decide by the files and write the choice in the plan.
