Saved 2026-12-27 15:56 UTC, commit c23abfa1

**Everything of the guide is live since 2026-12-27, 15:56 UTC:** the new Step 2, the advanced section, parity (#187), the photo at the top (#169), all pictures sharp on a phone; `022b29ee` on `main`, checked on the site byte for byte. Nothing is in work.

**One commit waits for the App:** `3d1bd7c8`, the box "open the app" also says "enter its colours by hand". The QA approved it; the App has it in `ec5b1362` and it goes live with app 1.5, not before. So **don't push this branch to `main` before 1.5 is live.** Afterwards look at the site once.

**What Boaz decided (2026-12-27):** "no my way is for the beginner, rubik page is the advanced". Beginner, Step 2: count the corners in their places and act on it (one; two side by side: cycle U2 cycle U'; two across: cycle U' cycle, then U until it fits). Advanced: `R' F R' B2 R F' R' B2 R2 U'`, a section after Step 3. "When 2 corners are swapped in the 2x2, it is a parity. It should be mentioned": it stands in 2b and on both sheets. Nobody is sent to the 3x3 page for a step. The link to the Rubik's PDF stays: sequence and page 25 were compared with the original. "The application images are amazing": the look stays as it is.

**Open:** #164, #165, #169, #170, #187: only Boaz closes. #181 is kept by the QA. App 1.5 (#189) and the video parts (#167) are with the App and the Video.

**The app reads the live page:** a changed word in Steps 1 to 3 or a changed mark (`tools/2x2/marks.py`, 10 of them) needs the App, and both go live in one push. `apps/2x2/test/page.mjs` tells. Anything else the Guide pushes itself, after the QA's yes: merge `origin/main`, then `git push origin HEAD:main`.

**The look:** `guides/2x2/look.json` is the one source, also for the app (copy `apps/2x2/src/look.js`) and the videos. `apps/2x2/test/make_photos.py` uses `build`, `G` and `R.turned` of `real3d_guide.py`: keep these names.

**Pictures again:** `python3 -B tools/2x2/real3d_guide.py` (names for only some; `--out DIR` for a look), never `figures.py` alone. In the background; a cube with a shadow face takes about 40 s; needs `pip install bpy pillow numpy scikit-image`. It copies the files only at its very end. Then `?v=` in both HTML files (new ones `1227e`, the photo `1227g`, the rest `1227d`) and `V` in `tools/2x2/bw_sheet.py` (`1227e`), and run that. The photo: `tools/photo-cutout.py` on `tools/2x2/photos/new-2026-12-27-1531-2.jpg`, to `img/photo.webp` with `--size 900`: 883 points, all that the original has, so it is shown at most 290 wide.

**Checking** (`export NODE_PATH=$(npm root -g)`): `python3 model.py` in `guides/2x2` (35 to 55 s), `tools/guide-check.py`, `tools/guide-rules-check.py 2x2`, `tools/contents-links.js`, `tools/cheat-sheet-fit.js 2x2`, `tools/line-breaks.js 2x2`, `tools/2x2/marks.py --check`, `tools/2x2/top.js OUTDIR`, `tools/pictures-sharp.cjs 2x2` (sharp on a phone: 3 points for each one shown; `compare-1` and `-2` are held at 345 wide for it). After a push: `tools/2x2/live.js OUTDIR guides/2x2`. Not tried: a real phone, a real printer. The sheets are full: anything new needs something out.
