Saved 2026-12-27 14:38 UTC, commit 0757b41

**The new Step 2 of the 2x2 guide is approved by the QA (`7ba1830`, then `0757b41` for 320 px), on `claude/role-2x2-guide`, NOT on `main`.** Never push it alone: the live app reads the page and asks for the case `places-none`, which is gone. The App builds 1.3 on it and pushes page and app together, after the QA's yes.

**What Boaz decided (2026-12-27):** "no my way is for the beginner, rubik page is the advanced". Beginner, Step 2: count the corners in their places and act on it (one; two side by side: cycle U2 cycle U'; two across: cycle U' cycle, then U until it fits). Advanced: `R' F R' B2 R F' R' B2 R2 U'`, a section after Step 3. Nobody is sent to the 3x3 page for a step.

**Open**
- After the App's push: look at the live page (`tools/2x2/live.js OUTDIR guides/2x2`), then tell the QA.
- The link to the Rubik's PDF ("page 25"): the network refuses the host; the QA asked that Boaz taps it. Dead? Then only the link and "page 25" change, in the page (twice) and the README.
- #169: a photo for the top. It waits for a new photo from Boaz: solved, white on top, blue in front, three sides, bright light without flash, a table that isn't white. Then `tools/photo-cutout.py PHOTO OUT --look LOOK` (`pip install rembg onnxruntime`), at most 800 px, `guides/2x2/img/photo.png` under the title, "background removed" in the caption; the QA looks before the push; the README's "Still missing" goes.
- #164, #165, #170 have `live-check`: only Boaz closes. #181 is kept by the QA.

**The look:** `guides/2x2/look.json` is the one source, also for the app (copy `apps/2x2/src/look.js`) and the videos. Changed a number? Tell the QA. `apps/2x2/test/make_photos.py` uses `build`, `G` and `R.turned` of `real3d_guide.py`: keep these names.

**Pictures again:** `python3 -B tools/2x2/real3d_guide.py` (names for only some; `--out DIR` for a look), never `figures.py` alone. In the background; one cube with a shadow face takes about 40 s; needs `pip install bpy pillow numpy scikit-image`. It copies the files only at its very end: stopped early, nothing is there. Then `?v=` in both HTML files (new ones `1227e`, the rest `1227d`) and `V` in `tools/2x2/bw_sheet.py` (`1227e`), and run that.

**Checking** (`export NODE_PATH=$(npm root -g)`): `python3 model.py` in `guides/2x2` (35 to 55 s), `tools/guide-check.py`, `tools/guide-rules-check.py 2x2`, `tools/contents-links.js`, `tools/cheat-sheet-fit.js 2x2`, `tools/line-breaks.js 2x2`, `tools/2x2/marks.py --check`. `apps/2x2/test/page.mjs` tells whether the words that the app follows have changed. To look: `tools/2x2/shot.js OUTDIR`, `tools/2x2/sheets.sh OUTDIR`. Not tried: a real phone, a real printer.

**Keep:** the 10 marks in `index.html` come from `tools/2x2/marks.py`; a word changed in Steps 1 to 3 needs the App. The sheets are full: anything new needs something out.
