Saved 2027-01-02 09:53 UTC, commit e190242a6

# Memory of bandaged-planner, 2 January 2027

**Done:** the check of the Bandaged 5x5 and its plan, `tools/bandaged-5x5/PLAN.md`, 23 lines. By the issues and the list the app (3.1), the guide and the descriptions are live; `cube-check.py bandaged --quick` names for the app only free play (#279), which Boaz wants first in the 3x3. The state is in the issues and in the QA's memory, not here.

**In work:** nothing. No background job. Nobody waits for me.

**Boaz said:** "Yes, keep the one-sequence yellow cross" (Q-4876, told by the manager). It is in the plan, the guide and the app.

**Waits for Boaz** (plan, "What still needs Boaz"): the box "New (21 December 2026)" in the guide, may it go; the colour cheat sheet (#109); he pastes the new descriptions of the two YouTube films himself (#264).

**How to check again:** `python3 tools/cube-check.py bandaged --quick` (5 seconds). Without `--quick` it runs the browser tests one after the other and passes 10 minutes. Faster, side by side, three at a time: `apps/shared/test/outlines.cjs`, `_kept.mjs`, `model.py`, `test/comments.cjs live` with PART=1 to 5. On a loaded machine #75, #196 and #202 fail by time-out: repeat them alone; #202 needs more than 5 minutes.
My scripts: `tools/bandaged-5x5/app_arrows.mjs` (rows without an arrow), `app_walk.cjs` (a look at each step), `tools/picture-words.cjs` (size of the words in pictures).

**Two small things seen at the end, nobody asked for them yet:** #280 has no row in CAPABILITIES.md; `cube-check.py` still names #72 for this cube, though it is closed and part of #82.

**Only in the container:** screenshots and logs, not needed.
