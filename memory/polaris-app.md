Saved 2026-12-28 10:29 UTC, commit e1f741cf

**State:** 1.4 is live (`8a52aa45`), checked on the site: all ok. Closed cleanly: nothing in work, all of the branch is on `main`.

**Since 0.9:** 1.0 the flag "Under construction" is gone (#154); 1.1 by hand, a side may be held any way round (#203); 1.2 pink outline and "fields" (infra, #156, #201); 1.3 Back of "My cubes" in the top line (#204); 1.4 the named outline flashes, new English words (#202).

**What waits for whom**
- Boaz looks, any time: #154, #188, #196, #202, #204. Only Boaz's word ticks a line.
- With the QA and the manager: "noindex" in index.html (no other app has it); the guide's own flag in the list of guides; Back in "Choose a cube" too (#204)? Voice and photos: not decided.
- #154 keeps `working`: with `live-check` our test says WRONG while voice and photos are missing.

**The flash (#202):** `flash()` and `mix()` in `src/draw.js`, `FLASHES` and `namedIn()` in `src/app.js`. A sentence flashes its outline when it says "highlighted in pink" or "highlighted in cyan"; Hebrew is off with `FLASHES.he` until Boaz wants it. The cube is drawn twice and the pictures are mixed: one full picture takes a second without a graphics card. An English sentence that changes needs its key or pattern in `src/he.js`.

**By hand (#203):** `cubes()` in `src/hand.js` tries the four turns of each side; 13 of 21,600 cubes had two answers, then "No, another one". `test/hand_turned.mjs`, `hand.cjs turned`.

**An idea, not built:** `build/hand_taps.mjs`: fields that are sure from the sides before. PLAN.md.

**The QA:** few messages: "complete" or "can't go on".

**Decided:** no picture file of the guide in the app; steps, texts and moves come from the guide with `build/from_guide.py`. Reasons in "by hand" two lines at most, else the buttons leave the screen (tested). Small cube beside the side: at least 55 points wide at 390, 45 at 320. Hebrew: turn = סיבוב, twist = פיתול, click = נקישה, gap = רווח.

**Pushing to `main`,** after the QA's yes: merge `origin/main`, `app-version-check.py`, `app-page-check.py`, `from_guide.py --check`, `keys.mjs`, then `git commit-tree HEAD^{tree} -p origin/main`, push that commit, merge `main` back. Then `live_check.sh OUTDIR` in a worktree of it. `app-page-check.py` can fail for cells of other apps: leave them, tell the QA.

**How to test**
- `python3 test/qa.py` (or `live`): everything, about an hour, in the background, in a worktree of its own. Not run whole on 1.4 (not run: buttons.cjs, live.mjs, stress, the by-hand tests of the checkout; by hand was ok on the site). Never change files that a test is reading.
- `flash.cjs`: 1.5 minutes, draws discs for the pieces; with OUTDIR real pictures, slow. `first_look.cjs OUTDIR`: pictures to look at. `hand.cjs` needs 3 minutes, `guide.cjs walk` 14, `mixed` 10. `reader.mjs` is only for apps with photos.
- A new issue with the label `polaris-app` needs a test in `comments.cjs`, else WRONG.

**What didn't work**
- `live.mjs` ("the row of taps") fails on a busy machine, in every version: run it again when it is quiet.
- A click in a test scrolls the page: count `scrollY`.
- A canvas without a height in the CSS is twice as wide as high.
- `role.sh listen` ends after 110 quiet minutes with exit 1: start it again.
- Not known: speed and look on a real phone.
