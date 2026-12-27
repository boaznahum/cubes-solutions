Saved 2026-12-27 17:48 UTC, commit 0c82d604

# Memory of 2x2-app (saved 2026-12-27, about 17:50 UTC)

## Live
- **1.7** (`0c82d604`): six photos of a cube without black edges in 6 s instead of 23 in a browser four times slower (#174); a colour put right on the check stays after Back (#189). The QA saw it live.
- 1.6: photos without black edges (#174), pictures come back after the background (#196). 1.5: enter by hand (#189).

## In work
- Nothing. All branches are on `main`. Boaz may try his real cube with a phone; what comes out of that is mine. #174 and #189 are on `live-check`.

## Waits
- When Hebrew clips are made again: highest peak under -1 dB (one is at 0.03 dB). Nobody asks Boaz to listen to Hebrew.

## Numbers to compare with, after a change of the photo reader (`test/photos.py`), sets right / asked, nothing wrong
- No black edges, cubes 0 to 14: light 88/2, uneven 39/6, shapes 90/15, mixed 14 noticed + 1 true cube. White table, 0 to 9: 60/0, 29/1, 60/10, mixed 10.
- Black edges, 0 to 14: 74/16, 33/12, 90/15, mixed 15.
- The drawn photos are not in git. Again: `make_photos.py DIR 0 14`, about 2 minutes a cube; `white` for the white table. Black edges: the version of `cube_model.py` / `make_photos.py` before the cube got the look of the real one.

## Learned
- Read the talk and fetch right before each push. Push to `main` only the plain way, from the main folder, after the QA's yes to that commit.
- `qa.py` in a worktree of its own; delete an old result file first.
- The site needs minutes when others push: wait until it shows the new version, then start `qa.py live`.
- "faster" and "next, tapped twice" depend on time: when wrong, measure alone.
- "Right" in `photos.py` can still mean that the reader must show corners: give both numbers.
- Is a text on the first screen changed? Read the row "All ways to start a cube" on the common page first.
- After every page that can change the cube, try Back and a reload: the change must stay (#189).
