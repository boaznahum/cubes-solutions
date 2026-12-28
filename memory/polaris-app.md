Saved 2026-12-28 03:36 UTC, commit 6ae49397

**State:** ended by the QA because nothing is in work. 0.9 is live (`f5d8774a`: Steps 1 to 3, both languages, the cube by hand #188), `qa.py live` whole: exit 0. All of the branch is on `main` (`2f4ddab9`).

**What waits for whom**
- Boaz looks, any time: #188, #196, and the whole app #154. Only Boaz's word ticks a line.
- The voice: when Boaz has approved the words. Photos: not decided.
- The sign "Under construction" goes only with Boaz's word, through the QA.
- "Squares" in "Enter your cube": infra must let an app give other words (`words` in `apps/shared/byhand.js`); the manager knows. #201 is a wish for that shared page: read it. Then use it here.
- #180 waits for the next shared change (fda1674).

**An idea, not built:** `build/hand_taps.mjs` counts how many fields are already sure from the sides before (about 8 of 13 on side 5, 12 on side 6). Filling them in needs a change of `apps/shared`; PLAN.md.

**The QA:** Boaz is short of tokens, few messages: only "complete" or "can't go on". Before each push of any branch merge `origin/main`.

**Decided:** no picture file of the guide in the app; steps, texts and moves come from the guide with `build/from_guide.py`. The fields' frames are in the page's own style. Reasons in "by hand" two lines at most, else the buttons leave the screen (tested). The small cube beside the side: at least 55 points wide at 390, 45 at 320 (`hand_small.cjs`). Hebrew: turn = סיבוב, twist = פיתול, click = נקישה, gap = רווח.

**Pushing to `main`:** Boaz: "You may always push to main after the QA has approved, without asking me." In a worktree of the approved commit: merge `origin/main`, `app-version-check.py`, `app-page-check.py`, `from_guide.py --check`, `keys.mjs`, then `git commit-tree HEAD^{tree} -p <main>` and push that commit. Then `qa.py live` from there. After it merge `main` into the branch, conflicts in `apps/polaris-cube`: ours.

**How to test**
- `python3 test/qa.py` (or `live`): everything, about an hour, in the background, in a worktree of its own, one set at a time. Never change files that a test is reading.
- `hand.mjs` (rules, 1,000 cubes), `hand_any.mjs` (any cube), `hand.cjs` (taps), `hand_look.cjs` (pictures), `live_check.sh` (the QA's, after a push). `script.mjs` compares words with movements; `keys.mjs`: no name twice; `said.mjs`: every sentence beside its movement.
- An open issue with the label `polaris-app` needs a test in `comments.cjs`, else `qa.py` says WRONG.

**What didn't work**
- A click in a test scrolls the page: without `scrollY` a test said "on the screen" when it wasn't.
- A canvas without a height in the CSS is twice as wide as high: the cube in it gets tiny.
- The stars' own turning can't be seen: compare the colours, not the turning.
- `role.sh listen` in the background needs the longest time limit (2 hours), else it is stopped after 30 minutes.
- Not known: speed on a real phone.
