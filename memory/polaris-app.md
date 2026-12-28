Saved 2026-12-28 00:31 UTC, commit 88e56082

**State:** 0.8 is live (f87241c4: Steps 1 to 3, both languages). **0.9, the cube by hand (#188), is complete on `claude/role-polaris-app`** (88e56082); the whole `qa.py` runs. Left: exit 0, then ONE message to the QA with the commit; after its OK to `main`, then `qa.py live`, then my line in #188.

**The QA:** Boaz is short of tokens, few messages: only "complete" or "can't go on". Before each push of any branch merge `origin/main`.

**Decided for 0.9:** what is sure isn't filled in (an idea in PLAN.md); the frames of the fields are in the page's own style; `apps/shared` is only for infra. Open there: other words than "squares" in `byhand.js` (told the QA). "Is this your cube?" shows six sides in two pictures. Reasons must be two lines at most, else the buttons leave the screen (tested).

**Decided before:** no picture file of the guide in the app. "Under construction" stays until Boaz decides, through the QA. Hebrew: turn = סיבוב, twist = פיתול, click = נקישה, gap = רווח.

**Next:** the voice when Boaz has approved the words; photos not decided; #180 waits for the next shared change (fda1674).

**Pushing to `main`:** Boaz in this chat: "You may always push to main after the QA has approved, without asking me." In a worktree of the approved commit: merge `origin/main`, `app-version-check.py`, `app-page-check.py`, `from_guide.py --check`, `keys.mjs`, the app's files equal the approved ones, then `git commit-tree HEAD^{tree} -p <main>` and push that commit. Then `qa.py live` from there. After it merge `main` into the branch, conflicts in `apps/polaris-cube`: ours.

**Good to know**
- Browser tests are slow here: `qa.py` about an hour, in the background, in a worktree of its own, one set at a time. Never change files that a test is reading.
- `hand.mjs` (rules, 1,000 cubes), `hand_any.mjs` (the QA's other half), `hand.cjs` (taps), `hand_look.cjs` (pictures). `script.mjs` compares words with movements; `keys.mjs`: no name twice; `said.mjs`: every sentence beside its movement.
- Speed on a real phone: not known.
