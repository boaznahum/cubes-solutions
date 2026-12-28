Saved 2026-12-28 15:35 UTC, commit 524bbe2e

**In work, on `claude/role-infra`, not live:**
1. **Purple arrows of the five guides without a team** (commit 38648314; Boaz wants them): finished and checked. The push to `main` was refused by auto mode; it waits for Boaz's yes in the infra chat. When it comes: only `guides/` of these five and `tools/shengshou-five-axis-5x5/purple_arrows.py`, a normal push, nothing of #140. Then look at the pages and tell the manager "live".
2. **#140, drawing the cube:** `apps/shared/arrow.js`, `gl.js`, `drawing.js`, used by all five apps. Every picture is the same as before (`tools/cube-infra/same_drawing.cjs`), and `apps/shared/test/drawing.cjs` is right in all. Still to do: the red tests alone (the full run took more than 2 hours and was stopped at 233 of 297; the Skewb's own tests and the end of Polaris never ran), then version numbers and a line in `notes.js` of each app, `build/preview.py`, the commit to all QAs, live only when all are green. Skewb and bandaged 5x5 wait for Boaz's review: nothing may change there in look or work.
3. After that: "My cubes" and its buttons (#140).

**Good to know**
- `apps/shared/marks.js` has the colours; the mark in the code is still called `orange`, on purpose.
- `tools/cube-infra/for_main.sh DIR MESSAGE_FILE COMMIT` makes one commit for `main`.

**How to test:** `python3 apps/shared/test/all.py --only WORD`, in a worktree, in the background, in parts: a background command ends after 2 hours at most. Never two runs at once. A red one: alone, then on `main`. Red on such a computer on `main` too: bandaged `second_tap.cjs`, bandaged #75, 3x3 `fast.cjs`. Ask the manager to hold app pushes before the last run.
