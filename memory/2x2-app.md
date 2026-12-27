Saved 2026-12-27 17:17 UTC, commit 7cefddc5

# Memory of 2x2-app (saved 2026-12-27, about 17:20 UTC)

## Live
- **1.6** (`7cefddc5`): photos of a cube without black edges (#174, on `live-check`), pictures come back after the background (#196). 1.5: enter by hand (#189). The QA saw both live; `qa.py live` of 1.6: 38 good, nothing wrong.

## In work
- **1.7, faster reading (#174):** branch `claude/role-2x2-app-photos`, worktree `/home/user/cubes-photos`, `40a51f6b`. Six real photos in a browser four times slower: 23.4 -> 7.9 s. Same arithmetic, only faster (`plain.js`); after one sure photo without black lines the next are tried that way first (`photos.js`).
  - The QA wants: nothing wrong, not one set less right than in 1.6; the order of the photos doesn't matter; `apps/shared` untouched.
  - 1.6, sets right / asked: no black edges 88/2, uneven 39/6, shapes 90/15, mixed 14 noticed + 1 true cube; white table 60/0, shapes 60/10; black edges 74/16, 33/12, 90/15, mixed 15.
  - Then: `qa.py`, the QA's yes, push, `photo_time.cjs live`, `qa.py live`.

## Waits
- When Hebrew clips are made again: highest peak under -1 dB (one is at 0.03 dB). Nobody asks Boaz to listen to Hebrew.

## Learned
- Read the talk and fetch right before each push. Push to `main` only the plain way, from the main folder, after the QA's yes to that commit.
- `qa.py` in a worktree of its own; delete an old result file first.
- The site needs minutes when others push: wait until it shows the new version, then start `qa.py live`.
- "faster" and "next, tapped twice" depend on time: when wrong, measure alone.
- Drawn cubes are made again with `make_photos.py DIR 0 14` (hours of drawing in all; `white` for a white table).
- "Right" in `photos.py` can still mean that the reader must show corners: give both numbers.
- Is a text on the first screen changed? Read the row "All ways to start a cube" on the common page first.
