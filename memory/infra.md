Saved 2026-12-28 17:58 UTC, commit 602bc004

**In work, on `claude/role-infra`, not live:**
1. **Purple arrows of the five guides without a team** (commit 38648314; Boaz wants them): finished and checked. The push to `main` was refused by auto mode; it waits for Boaz's yes in the infra chat. When it comes: only `guides/` of these five and `tools/shengshou-five-axis-5x5/purple_arrows.py`, a normal push, nothing of #140. Then look at the pages and tell the manager "live".
2. **#140, drawing the cube:** commit 54be90b4, given to the QAs of 2x2, 3x3, bandaged, Skewb and Polaris on 28 December, 18:05 UTC. All five green: make one commit on main with `apps/` and `tools/cube-infra/` only (the purple arrows of `guides/` only after Boaz's yes), push, look at the site, tell the manager and the QAs. Another app push first: merge, new version numbers. Pictures same as main (`tools/cube-infra/same_drawing.cjs`). My own tests: right, or red on main too (bandaged #75, second_tap, 3x3 fast).
3. **#207:** `clip()` in `apps/shared/voice.js` has no time limit: a clip that hangs leaves Next off. After the drawing is live, with a test in `voice.mjs`.
4. After that: "My cubes" and its buttons (#140).

**Good to know**
- `apps/shared/marks.js` has the colours; the mark in the code is still called `orange`, on purpose.
- `tools/cube-infra/for_main.sh DIR MESSAGE_FILE COMMIT` makes one commit for `main`.

**How to test:** `python3 apps/shared/test/all.py --only WORD`, in a worktree, in the background, in parts: a background command ends after 2 hours at most. Never two runs at once. A red one: alone, then on `main`. Red on such a computer on `main` too: bandaged `second_tap.cjs`, bandaged #75, 3x3 `fast.cjs`. Ask the manager to hold app pushes before the last run.
- Write to the manager only with `bash tools/manager/wake.sh add infra < message.md`.
