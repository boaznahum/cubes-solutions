Saved 2026-12-27 13:49 UTC, commit bb8e5fa

**The 2x2 guide shows Boaz's real cube, live since `c6c6bc3`** (2026-12-27). Boaz about the sample: "yes, this is my cube, draw everything like this". Nothing is half done, all is on `main` (`bb8e5fa`).

**Open**
- #169: a photo for the top of the page. **It waits for a new photo from Boaz; the QA has asked for it through the manager:** solved, white on top, blue in front, three sides showing, bright light without flash, a table that isn't white. `turning-1` and `turning-2` don't work: half the cube disappears (`tools/2x2/review/photo-cutout.png`). When it is there: `tools/photo-cutout.py PHOTO OUT --look LOOK` (needs `pip install rembg onnxruntime`), look on white and dark, at most 800 px, `guides/2x2/img/photo.png` under the title, "background removed" in the caption. Show the QA picture and commit before the push. Then the line in the README, "Still missing", goes.
- #170, #164, #165 have `live-check`. Only Boaz closes. #181 (guide, app and video follow the photos) is kept by the QA.
- `guides/2x2/README.md`, Sources: one link is marked "not checked yet", the network refused that host.

**The look**
- `guides/2x2/look.json` is the one source, also for the app (its copy is `apps/2x2/src/look.js`, with a test) and the videos. Changed a number? Tell the QA: the app has to build its copy again.
- `tools/2x2/cube3d.py` draws from it. `look_sample.py` puts the drawn cube beside the photos, `look_measure.py` shows where the numbers come from.
- The middle with the screws turns with the half that has one white corner: seen in the photo. White-red-green is chosen, not seen.
- Not on the real cube: the fine grey rim, so that white shows on a white page. The logo is left out.
- `apps/2x2/test/make_photos.py` uses `build`, `G` and `R.turned` of `real3d_guide.py`: keep these names.

**Drawing the pictures again**
- After a change to `figures.py` or `look.json`: `python3 -B tools/2x2/real3d_guide.py`, **never `figures.py` alone**. Only some: add their names. First a look: `--out DIR`. All 33: 3 to 4 minutes, in the background; needs `pip install bpy pillow numpy scikit-image` (look_sample also scipy, look_measure also opencv-python-headless). Two Blenders at once are slower here, not faster.
- Then raise `?v=` in `index.html` and `cheat-sheet.html` (now `1227d`), and `V` in `tools/2x2/bw_sheet.py` (`1227d`) and run that: it takes the shape of the pieces from `figures.py`.

**Checking** (with `export NODE_PATH=$(npm root -g)`)
- `python3 model.py` in `guides/2x2`, `tools/guide-check.py`, `tools/guide-rules-check.py 2x2`, `tools/contents-links.js`, `tools/cheat-sheet-fit.js 2x2`; all at the same time.
- `tools/2x2/qa/same_colours.cjs OLD_IMG NEW_IMG`: the 350 points of `cycle-2` (pale yellow under the arrows) are no fault.
- To look: `tools/2x2/shot.js OUTDIR`, `tools/2x2/sheets.sh OUTDIR`, `tools/svg-preview.js`. After the push: `tools/2x2/live.js OUTDIR guides/2x2`.
- Not tried: a real phone, a real printer.

**Keep**
- The App's 8 marks `data-case` in `index.html`, written by `tools/2x2/marks.py`; after a change of the sequences run it again.
- Step 2 is way A: turn `U` until exactly one corner is in its place, then `U R U' L' U R' U' L`. Ways B and C are only in the README and `model.py`.
