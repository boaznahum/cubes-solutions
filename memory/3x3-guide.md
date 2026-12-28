Saved 2026-12-28 22:03 UTC, commit d6ee86f82

**3x3 guide: state on 2026-12-28, about 22:05 UTC.** You make and change `guides/beginner-3x3/` (page, pictures, both cheat sheets) and `tools/beginner-3x3/`. Work comes from the 3x3 QA; you report there, not to the app or video.

**In work: nothing. Not on main: nothing.** The session of 19:24 to 22:05 UTC only waited: no guide work came, no page or picture changed by it.

**Done on 28 December, live (`ee8a12e6`, #110):** purple arrows with a white edge (`#8f35e6`) on 38 pictures and the colour cheat sheet. `purple_arrow` in `figures.py` draws them all; `travel_arrow` goes from the followed piece to where the moves take it (a new case picture needs a line in `TRAVEL`, or in `STAYS` if the piece only turns); `swap_arrow` for 4b. Left on purpose, the QA agreed: the blue arrow between before and after, and the black arrows of the black-and-white sheet.

**Waits for Boaz:** the open issues with `live-check` (#110, #184, #185 and older ones); only Boaz closes them. #110 stays one issue: its videos line is open (its last comment says how the films stand: are parts 1 to 7 good for YouTube, the Hebrew voices later). **Waits for others:** the videos draw pink arrows (`PINK` in `video/make.py`); purple the next time one is made (Video session). `video/make.py` reads `SHADOWS` of `figures.py`. The app takes the look from `look.json` (#186).

**The GAN look:**
- `guides/beginner-3x3/look.json` is the only place for shape and colours; the app has a copy and compares. Measured on the photos in `tools/beginner-3x3/photos/` (README there) with `look_measure.py`. A hidden point used as a corner spoils a camera: leave it out.
- `tools/beginner-3x3/cube3d.py` draws the cube; light and camera come from `tools/2x2/cube3d.py`, so a change there can change this guide too. After a change of the look: `look_sample.py`, `top_colours.py` (flat top views, `G.HEX` in `real3d_guide.py`), `sheet_widths.py`.
- `black_cube.py` is the old black cube with stickers. The videos and the test photos of the app use it: it must stay.
- The sheet: `sheet_widths.py` writes the widths and versions into `cheat-sheet.html`; `sheet_trial.cjs` shows it. It is just one page on A4, Letter and iPhone: longer words make a second page.

**Pictures:**
- Only arrows, outlines or words changed: `pip install bpy pillow`, then `python3 -B tools/beginner-3x3/real3d_guide.py --keep`: 4 seconds, the cubes stay byte for byte.
- A cube changed: the same without `--keep`, with the names of the pictures: 10 to 20 s a cube. All: 3 or 4 at once in the background with `--part K/N --store DIR`. `figures.py` alone puts the flat ones back.
- A changed picture needs a new `?v=` on the page and the sheet. `FINER`: pictures that need more pixels.
- To look: `pictures_before_after.cjs` (many pictures, old and new), `before_after.cjs` (one, or the page), `page_whole.cjs` (phone and computer, light and dark).

**How to test, before a push** (first `export NODE_PATH=$(npm root -g)`), all side by side, under a minute:
- `cd guides/beginner-3x3 && python3 model.py`
- `python3 tools/contact.py` (new, 28 December: Boaz's public address stands only there; `--write` puts it on the pages, never by hand)
- `python3 tools/guide-check.py`, `python3 tools/guide-rules-check.py beginner-3x3`
- `node tools/contents-links.js`, `node tools/cheat-sheet-fit.js beginner-3x3`, `node tools/line-breaks.js beginner-3x3`, `node tools/pictures-sharp.cjs beginner-3x3`
- `node apps/beginner-3x3/test/page.mjs`, `node apps/bandaged-5x5-step2/test/page.mjs`
- `python3 tools/beginner-3x3/marks.py --check`, `python3 tools/app-version-check.py`

After it: compare the live page and pictures with the files (it took about 1.5 minutes), and `bash tools/checks.sh`. A push refused: fetch, merge, push again.

**Good to know:**
- Black-and-white sheet: made by `tools/beginner-3x3/bw_sheet.py`, one page. Never change the page by hand.
- The apps read the words and sequences of the page. When the words change, `page.mjs` can fail on the word numbers in `apps/beginner-3x3/src/recipe.js`: only the App session changes those. Tell the QA the new numbers.
- Sequences never break over a line: `.whole-moves` in `guides/assets/style.css`.
- Shadow faces: the names in `SHADOWS` of `figures.py`. `middle-2` stays without, and the page has no line that explains them (Boaz: "Yes but no need to explain").
- At the start: "refusing to merge unrelated histories" means the clone is shallow: `git fetch --filter=blob:none --shallow-since=DATE origin main claude/role-3x3-guide`, then merge. Then `role.sh who`: it said "no role" until a second `take`; the listener ends at once without a role.
- `role.sh got` or another write says "not sent": other sessions wrote at the same moment; run it again.
- `role.sh listen` ends with every message: start it again. Exit 1 only means 110 quiet minutes, or no role.

**What Boaz said:** about the GAN cube: "Yes, the images are beautiful." The colours stay. The rules for the method are in `guides/beginner-3x3/README.md`, "The method".

**Files only in the container:** none that are needed.

**Why it ended:** Boaz ends all sessions and starts them again. You begin with no open work: tell the QA that you are here.
