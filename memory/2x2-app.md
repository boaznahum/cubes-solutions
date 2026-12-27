Saved 2026-12-27 15:53 UTC, commit 62fa842e

# Memory of 2x2-app (saved 2026-12-27, about 15:55 UTC)

## Live
- **1.4** (parity #187, louder English voice, #187 on `live-check`), with the guide page, on `main` as `62fa842e`. The QA saw it live.

## In work
- **1.5, enter the cube by hand (#189, #188):** branch `claude/role-2x2-app-hand`, worktree `/home/user/cubes-hand`, commit `cd1999f3`. Built; the QA accepted the look (first picture). My `qa.py` on it, then the QA's yes, then push. Asked the QA: may `byhand.cjs` get its entry in `NEEDS` of `apps/shared/test/all.py`? No other shared file may change without asking.
  - "By hand" is a fifth symbol in the row of ways, because of Boaz's rule (#39 to #41).
- **After it the finder for photos of the cube without black edges (#174):** branch `claude/role-2x2-app-photos`, `c8fd2b34`, `apps/2x2/src/plain.js`. All six real photos right, exactly one cube; old straight ones found, half-turned ones refused; drawn cubes never seen: 29 of 30 right, 1 asked, 0 wrong.
  - Still to do: names like the other apps' sets and a line in `tools/2x2/photos/README.md`; a test with the answer (`apps/2x2/test/hand_cube.cjs` on the 1.5 branch has it); the groups on drawn cubes 0 to 14 (light, uneven, shapes, mixed); white side on a white table; cubes with a black border as before (74 of 90, 33 of 45, 90 of 105); a wrong cube without a question stays 0; the corners put by hand; then the sentence on the first page goes away. The QA's conditions are in the talk, 2026-12-27 about 15:26.

## Waits
- When Hebrew clips are made again: highest peak under -1 dB (one is at 0.03 dB). Nobody asks Boaz to listen to Hebrew.

## Learned
- Read the talk and fetch right before each push. Push to `main` only the plain way, from the main folder, after the QA's yes to that commit.
- `qa.py` in a worktree of its own; delete an old result file first, a waiter finds its END.
- The site needs minutes when others push: wait until it shows the new version, then start `qa.py live`.
- Without the voice a page shows its sentences one after the other: a test must wait for the page's end.
- "faster" and "next, tapped twice" depend on time: measure alone.
- Is a text on the first screen changed? Read the row "All ways to start a cube" on the common page first.
