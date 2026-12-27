Saved 2026-12-27 14:38 UTC, commit 931f7316

# Memory of 2x2-app (saved 2026-12-27, about 14:40 UTC)

## In work
- **1.2** (second tap on Next, #157): commit `931f7316` on `claude/role-2x2-app`, approved by the QA (14:35). It goes to `main` when my whole `qa.py` is through with only "common page" wrong. Then: `live.cjs`, `qa.py live`, the 2x2's cell for the second tap in `apps/HOW-TO-MAKE-AN-APP.md` to yes, a line to the QA. No issue of its own.
- **1.3** (new Step 2): branch `claude/role-2x2-app-step2`, a second worktree. Boaz, 14:28: Boaz's own way (the cycle twice, U2 or U' between) is Beginner, the Rubik's sequence is Advanced. The guide's page `7ba1830` (`claude/role-2x2-guide`) is approved, a small fix for 320 px follows; the words are final. Page and app go to `main` in ONE push, by me, after the QA's yes to 1.3.
  - Done: engine, test over all arrangements (`test/places.mjs`), the pages in English in both ways.
  - To do: Hebrew, clips in both languages (make them here, remove the unused ones), `stress.py` (its referee knows the old Step 2), version, notes, README, PLAN, `qa.py`.

## Waits
- **The photo reader for the real cube** comes after 1.3, a finder of its own in `apps/2x2/src/photos.js` (only `findFace` and `readFace` are needed). Conditions of the QA: a wrong cube without a question stays 0; when unsure it asks; cubes with a black border as well as before (74 of 90, 33 of 45, 90 of 105); at least 10 drawn cubes not used while building; white side on a white table; neighbours of one colour; the straight photos in `tools/2x2/photos/` found, the half-turned ones refused. Then the sentence about cubes without black edges goes away.
- Somebody must listen to the Hebrew clips. Six real photos of one scrambled cube are missing.

## Learned
- Read the talk right before each push.
- `qa.py` in a second worktree: work in the same folder during a run makes "version" wrong.
- "faster" and "next, tapped twice" depend on time. Measure alone before calling a failure load; 1.2 was really slow twice (it drew a cube that nobody saw).
- Drawing time here is without a graphics chip: 80 to 90 ms a frame.
- `make_photos.py` needs `scikit-image`.
- Boaz's `cubesolve` can be cloned without attaching it; `tools/2x2/swap_in_solver.py` needs numpy and matplotlib in a Python of its own.
