Saved 2026-12-27 15:18 UTC, commit 222372ac

**The new Step 2 and the advanced section are live since 2026-12-27, 15:17 UTC, together with app 1.3** (`c8cc2794` on `main`), checked on the site byte for byte. Nothing is in work.

**What Boaz decided (2026-12-27):** "no my way is for the beginner, rubik page is the advanced". Beginner, Step 2: count the corners in their places and act on it (one; two side by side: cycle U2 cycle U'; two across: cycle U' cycle, then U until it fits). Advanced: `R' F R' B2 R F' R' B2 R2 U'`, a section after Step 3. Nobody is sent to the 3x3 page for a step. The link to the Rubik's PDF stays: sequence and page 25 were compared with the original. "The application images are amazing": the look stays as it is.

**Open**
- #169: a photo for the top. It waits for a new photo from Boaz: solved, white on top, blue in front, three sides, bright light without flash, a table that isn't white. Then `tools/photo-cutout.py PHOTO OUT --look LOOK` (`pip install rembg onnxruntime`), at most 800 px, `guides/2x2/img/photo.png` under the title, "background removed" in the caption; the QA looks before the push; the README's "Still missing" goes.
- #164, #165, #170: only Boaz closes. #181 is kept by the QA.

**The app reads the live page:** a changed word in Steps 1 to 3 or a changed mark (`tools/2x2/marks.py`, 10 of them) needs the App, and both go live in one push. `apps/2x2/test/page.mjs` tells.

**The look:** `guides/2x2/look.json` is the one source, also for the app (copy `apps/2x2/src/look.js`) and the videos. `apps/2x2/test/make_photos.py` uses `build`, `G` and `R.turned` of `real3d_guide.py`: keep these names.

**Pictures again:** `python3 -B tools/2x2/real3d_guide.py` (names for only some; `--out DIR` for a look), never `figures.py` alone. In the background; a cube with a shadow face takes about 40 s; needs `pip install bpy pillow numpy scikit-image`. It copies the files only at its very end. Then `?v=` in both HTML files (new ones `1227e`, the rest `1227d`) and `V` in `tools/2x2/bw_sheet.py` (`1227e`), and run that.

**Checking** (`export NODE_PATH=$(npm root -g)`): `python3 model.py` in `guides/2x2` (35 to 55 s), `tools/guide-check.py`, `tools/guide-rules-check.py 2x2`, `tools/contents-links.js`, `tools/cheat-sheet-fit.js 2x2`, `tools/line-breaks.js 2x2`, `tools/2x2/marks.py --check`. After a push: `tools/2x2/live.js OUTDIR guides/2x2`. Not tried: a real phone, a real printer. The sheets are full: anything new needs something out.
