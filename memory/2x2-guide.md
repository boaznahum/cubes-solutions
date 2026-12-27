Saved 2026-12-27 11:06 UTC, commit cb880d59

**The 2x2 guide is live and approved, with realistic pictures** (`cb880d59` on `main`, checked live 2026-12-27). Nothing is half done.

**Open**
- #169: a photo of a real 2x2 for the top of the page. It waits for Boaz; begin only on the QA's word. No people, no EXIF: the repository is public.
- #170: the realistic pictures are live, with `live-check`. Do what Boaz says about them. #164 and #165 have `live-check` too. Only he closes an issue.
- `guides/2x2/README.md`, Sources: one link is marked "not checked yet", the network refused that host.

**Drawing the pictures again**
- After a change to `guides/2x2/figures.py`: `python3 -B tools/2x2/real3d_guide.py`, **never `figures.py` alone**, it puts the drawn cubes back. Only some: add their names, `corner-1.svg`. First a look: `--out DIR`.
- It needs `pip install bpy pillow` (Python 3.13, about a minute). 33 pictures, 21 different cubes, about 7 seconds each: 3 to 4 minutes, in the background. No order to the hardware session is needed.
- The look (plastic, colours, light, camera) comes from `tools/beginner-3x3/real3d_guide.py`: a change there changes the 2x2's pictures at the next drawing.
- Then raise `?v=` in `index.html` and `cheat-sheet.html` (now `1227c`). The black-and-white sheet is separate: `python3 tools/2x2/bw_sheet.py`, with its own `V` (`1227b`).

**Checking** (with `export NODE_PATH=$(npm root -g)`)
- `python3 model.py` in `guides/2x2`, about 18 seconds. `tools/guide-check.py`, `tools/guide-rules-check.py 2x2`, `tools/contents-links.js`, `tools/cheat-sheet-fit.js 2x2` (each sheet 1 page). They can run at the same time.
- To look: `tools/2x2/shot.js OUTDIR` (page at 390 px, light and dark), `tools/2x2/sheets.sh OUTDIR` (sheets on a phone and printed), `tools/svg-preview.js` (pictures side by side). After the push: `tools/2x2/live.js OUTDIR guides/2x2`.
- Not tried: a real phone, a real printer.

**Keep**
- The App's 8 marks `data-case` on the sequences in `index.html`, written by `tools/2x2/marks.py`. They come to `main` with the App's first push. After a change of the sequences run it again.
- Step 2 is way A: turn `U` until exactly one corner is in its place, then `U R U' L' U R' U' L`. Ways B and C are only in the README and `model.py`, not on the page.
- The views from above, the black-and-white sheet and the icon stay drawn.
