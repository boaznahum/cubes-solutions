Saved 2026-12-27 20:48 UTC, commit 9f38e4aa

**State (2026-12-27).** Everything is live: `255ce167` (realistic pictures, #199) and `e52919da` (texts, 1a, 4b, sheets, photo, #200). Nothing in work.

**What Boaz said about the look.**
- "The black lines where they come from not from my pictures": a seam has the colour of its pieces; only the small holes between pieces are dark.
- To the sample after that: "Beautiful use them give me link to guide".

**How the pictures are made.**
1. Once in a new container: `pip install bpy pillow numpy` (Python 3.13); for the photo at the top also `rembg onnxruntime`.
2. Change `guides/shengshou-five-axis-5x5/figures.py`. See the flat result fast: `tools/shengshou-five-axis-5x5/figures_flat.py DIR`.
3. `python3 -B tools/shengshou-five-axis-5x5/real3d_guide.py --store DIR` (never `figures.py` alone, it puts the flat pictures back). It also draws the icon and `img/bw/`, both flat. Two at a time: `--share 0/2` and `--share 1/2` into the same store, then once without `--share`.
4. New `?v=` (now `1227b`) in `index.html` and `cheat-sheet.html`, and both values in `bw_sheet.py` (now `1227b` to `1227bwb`). Then `python3 bw_sheet.py` in the guide's folder: it makes the black-and-white sheet from the colour one.
5. Look: `look.cjs` (pictures side by side), `pages_look.cjs OUT` (phone, both sheets as PDF).
- The shape is measured on his photos: `shape.py`. A new look: raise `LOOK` in `real3d_guide.py`.

**Test.** `model.py`, `tools/guide-check.py`, `tools/guide-rules-check.py shengshou-five-axis-5x5`, `contents-links.js`, `cheat-sheet-fit.js` (2 pages also from an iPhone: the sheets have `phone-fit`). After the push `tools/guide-live-test.js`.

**Tried, didn't work.**
- Open seams with a dark core, and a dark plate behind the floating back face: black lines.
- The photo with red and green in front: the background removal keeps a piece of the white paper. Blue and red is clean.
- Swap arrows as one smooth curve through few points: kinks and bumps. Now straight legs, round corners (`_rounded`).
- Step 4 five across on the sheets: too small to read. Now 4 across.
- `scratch-scripts-check.py` by hand waits for input: add `</dev/null`.

**After Boaz has tried 1a, step 2, 4a and 4b on the puzzle.** It works: tick the last line of #111 and write the date in the guide's README; only he closes the issues. Something is wrong: first the hold and the notation (`T` = outer and inner layer, `M` = inner alone; the leaflet's `TU` is our `MU`), then the model. All four pass in the model; `README.md` says how each was found. 1a is our own recipe, new on this day.

**Decided:** in 4a no picture from below, the side colour can be seen (QA).

**Only in this container:** the store of finished Blender pictures. Not needed: step 3 draws all 89 again, some minutes.
