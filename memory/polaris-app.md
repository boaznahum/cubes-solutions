Saved 2026-12-28 09:15 UTC, commit defd6079

**State:** 1.3 is live (`f74463a6`), live_check.sh whole: ok. Nothing in work; all of the branch is on `main`.

**Since 0.9:** 1.0 the flag "Under construction" is gone (#154); 1.1 by hand, a side may be held any way round (#203); 1.2 pink outline and "fields" (infra, #156, #201); 1.3 Back of "My cubes" in the top line (#204).

**What waits for whom**
- Boaz looks, any time: #154, #188, #196, #204. Only Boaz's word ticks a line.
- With the QA and the manager: "noindex" in index.html (no other app has it); the guide's own flag in the list of guides; Back in "Choose a cube" too (#204)? Voice and photos: not decided.
- #202 (flashing outline, new English words): not begun; its test in `comments.cjs` is only a stand-in.
- #154 keeps `working`: with `live-check` our test says WRONG while voice and photos are missing.

**By hand (#203):** `cubes()` in `src/hand.js` tries the four turns of each side; 13 of 21,600 cubes had two answers, then "No, another one". `test/hand_turned.mjs`, `hand.cjs turned`.

**An idea, not built:** `build/hand_taps.mjs`: fields that are sure from the sides before. PLAN.md.

**The QA:** few messages: "complete" or "can't go on".

**Decided:** no picture file of the guide in the app; steps, texts and moves come from the guide with `build/from_guide.py`. Reasons in "by hand" two lines at most, else the buttons leave the screen (tested). Small cube beside the side: at least 55 points wide at 390, 45 at 320. Hebrew: turn = סיבוב, twist = פיתול, click = נקישה, gap = רווח.

**Pushing to `main`,** after the QA's yes: merge `origin/main`, `app-version-check.py`, `app-page-check.py`, `from_guide.py --check`, `keys.mjs`, then `git commit-tree HEAD^{tree} -p origin/main`, push that commit, merge `main` back. Then `live_check.sh OUTDIR` in a worktree of it.

**How to test**
- `python3 test/qa.py` (or `live`): everything, about an hour, in the background, in a worktree of its own. Two browser lanes and one for the computing tests fit on 4 cores. Never change files that a test is reading.
- `first_look.cjs OUTDIR`: pictures to look at. `hand.cjs` needs 3 minutes: no short time limit. Long guiding parts: `tools/cube-infra/guide_runs.sh`. `reader.mjs` is only for apps with photos. Not run on 1.3: the guiding parts "lost" and "mixed" (ok on 1.1).
- A new issue with the label `polaris-app` needs a test in `comments.cjs`, else WRONG.

**What didn't work**
- `live.mjs` ("the row of taps") fails on a busy machine, in every version: run it again when it is quiet.
- A click in a test scrolls the page: count `scrollY`.
- A canvas without a height in the CSS is twice as wide as high.
- `role.sh listen` ends after 110 quiet minutes with exit 1: start it again.
- Not known: speed on a real phone.
