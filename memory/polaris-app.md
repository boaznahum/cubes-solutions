Saved 2026-12-28 02:32 UTC, commit 42355900

**State:** 0.9 is live (`f5d8774a`: Steps 1 to 3, both languages, the cube by hand #188). `qa.py live` runs whole (started 02:40 UTC, an hour, in a worktree); its result goes to the QA in one line. Issue #188: my line is changed.

**The QA:** Boaz is short of tokens, few messages: only "complete" or "can't go on". Before each push of any branch merge `origin/main`.

**Decided for "by hand":** what is sure isn't filled in (an idea in PLAN.md); the frames of the fields are in the page's own style; `apps/shared` is only for infra. Open there: other words than "squares" in `byhand.js` (the QA passed it to the manager). Reasons must be two lines at most, else the buttons leave the screen (tested). The small cube beside the side: at least 55 points wide at 390, 45 at 320 (`hand_small.cjs`).

**Decided before:** no picture file of the guide in the app. "Under construction" stays until Boaz decides, through the QA. Hebrew: turn = סיבוב, twist = פיתול, click = נקישה, gap = רווח.

**Next:** wait for the QA. The voice when Boaz has approved the words; photos not decided; #180 waits for the next shared change (fda1674).

**Pushing to `main`:** Boaz in this chat: "You may always push to main after the QA has approved, without asking me." In a worktree of the approved commit: merge `origin/main`, `app-version-check.py`, `app-page-check.py`, `from_guide.py --check`, `keys.mjs`, then `git commit-tree HEAD^{tree} -p <main>` and push that commit. Then `qa.py live` from there. After it merge `main` into the branch, conflicts in `apps/polaris-cube`: ours.

**Good to know**
- Browser tests are slow here: `qa.py` about an hour, in the background, in a worktree of its own, one set at a time. Never change files that a test is reading.
- A click in a test scrolls the page: count `scrollY` when you ask if something is on the screen.
- `hand.mjs` (rules, 1,000 cubes), `hand_any.mjs` (the QA's other half), `hand.cjs` (taps), `hand_look.cjs` (pictures). `script.mjs` compares words with movements; `keys.mjs`: no name twice; `said.mjs`: every sentence beside its movement.
- An open issue with the label `polaris-app` needs a test in `comments.cjs`, else `qa.py` says WRONG.
- Speed on a real phone: not known.
