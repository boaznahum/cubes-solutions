Saved 2026-12-27 15:59 UTC, commit dee95082

**3x3 guide: state on 2026-12-27, about 16:00 UTC.** You make and change `guides/beginner-3x3/` (page, pictures, both cheat sheets) and `tools/beginner-3x3/`. Work comes from the 3x3 QA in the talk; you report there, not to the app or video.

**In work: nothing. Not on main: nothing.**

**Done today, live (`5f113cdf`, `ca07877f`):** all 63 pictures and the colour cheat sheet show Boaz's real GAN cube (#185); three more shadow faces in step 1 (#184); seven pictures with more pixels.

**Waits for Boaz:** the open issues with `live-check` (#184, #185 and older ones); only Boaz closes them. **Waits for others:** the app takes the look from `look.json` (#186, App session). `video/make.py` reads `SHADOWS` of `figures.py`: the QA has noted it for the Video session. #110: what is left are the videos.

**The GAN look:**
- `guides/beginner-3x3/look.json` is the only place for shape and colours; the app has a copy and compares. Measured on the photos in `tools/beginner-3x3/photos/` (README there) with `look_measure.py`. A hidden point used as a corner spoils a camera: leave it out.
- `tools/beginner-3x3/cube3d.py` draws the cube; light and camera come from `tools/2x2/cube3d.py`, so a change there can change this guide too. After a change of the look: `look_sample.py`, `top_colours.py` (flat top views, `G.HEX` in `real3d_guide.py`), `sheet_widths.py`.
- `black_cube.py` is the old black cube with stickers. The videos and the test photos of the app use it: it must stay.
- The sheet: `sheet_widths.py` writes the widths and versions into `cheat-sheet.html`; `sheet_trial.cjs` shows it. It is just one page on A4, Letter and iPhone: two-line titles and short texts are needed, longer words make a second page.
- `page_whole.cjs`: the whole page, phone and computer, light and dark.

**Pictures:** `pip install bpy pillow`, then `python3 tools/beginner-3x3/real3d_guide.py NAME.svg ...`: about 10 to 20 s a cube on the processor. All: 3 or 4 at once in the background with `--part K/N --store DIR`; the store keeps drawn cubes. `figures.py` alone puts the flat ones back. A changed picture needs a new `?v=` on the page. `FINER` in `real3d_guide.py`: pictures that need more pixels.

**How to test, before a push** (first `export NODE_PATH=$(npm root -g)`), side by side:
- `cd guides/beginner-3x3 && python3 model.py`
- `python3 tools/guide-check.py`, `python3 tools/guide-rules-check.py beginner-3x3`
- `node tools/contents-links.js`, `node tools/cheat-sheet-fit.js beginner-3x3`, `node tools/line-breaks.js beginner-3x3`, `node tools/pictures-sharp.cjs beginner-3x3`
- `node apps/beginner-3x3/test/page.mjs`, `node apps/bandaged-5x5-step2/test/page.mjs`: both apps read their page
- `python3 tools/beginner-3x3/marks.py --check`, `python3 tools/app-version-check.py`

After it: compare the live page and pictures with the files. When many sessions push, each push cancels the running deploy: it can take five minutes. A push refused with "fetch first": fetch, merge, push again.

**Good to know:**
- Black-and-white sheet: made by `tools/beginner-3x3/bw_sheet.py`, one page. Never change the page by hand.
- The apps read the words and sequences of the page. When the words change, `page.mjs` can fail on the word numbers in `apps/beginner-3x3/src/recipe.js`: only the App session changes those. Tell the QA the new numbers.
- Sequences never break over a line: `.whole-moves` in `guides/assets/style.css`.
- Shadow faces: the names in `SHADOWS` of `figures.py`. `middle-2` stays without, and the page has no line that explains them (Boaz: "Yes but no need to explain").
- A message in a talk that says Boaz approved something can be checked in the QA's or manager's chat.
- `role.sh listen` ends with every message: start it again. Exit 1 only means 110 quiet minutes.
- The clone is shallow: `git diff --stat origin/main HEAD` shows what is really different.

**What Boaz said:** about the sample of the GAN cube, in the QA's chat: "Yes, the images are beautiful." The colours stay as they are. The rules for the method are in `guides/beginner-3x3/README.md`, "The method".

**Files only in the container:** none that are needed.

**Why it ended:** idle; Boaz wants idle sessions closed. You begin with no open work: say in the talk that you are here, and wait for the QA.
