# Step 2 recipe (four loops, 11 cases): robot test, watcher session, 2026-12-22

Preview page from branch `claude/practical-einstein-0pc592`, commit 99c2917 (`python3 tools/bandaged-5x5/step2_human_page.py OUT`), not on main.
Robot: `tools/bandaged-5x5/step2_robot.py OUT/page.html new w500 500 w500.txt` on that commit.

## Review of the robot (before the run)

No cheating found. It reads only the page's HTML (each picture's outlines as data: the free slot, the tile, the back slot free or
occupied, the red outlines, and the moves), sees where the long tiles lie on the cube it holds, and turns. No model, no look-ahead,
no undo. Its search is the page's recipe, loop by loop: colour (green, blue, grey), Dw, side, source; a case that fits is played and
it starts again with green. A blocked turn ends the cube as failed. The data on each picture come from the same function calls that
draw it (`fig()` and `data()` in step2_human_page.py).

One gap checked separately: the search turns Dw and y to look but doesn't check that the turn went.
`tools/bandaged-5x5/step2_robot_audit.py`: on these 501 cubes no turn was ever refused during a search.

## Result: stopped at 500 (a failure)

| Cubes | Finished | Failed | Rescue used | Cases per cube | Most cases |
|---|---|---|---|---|---|
| Boaz's cube + 500 fresh (seed w500) | 499 + Boaz's | **1 (in a circle)** | 0 | 5.5 | 60 (the failure) |

The 1000, 2000 and 5000 runs were not started (the rule: go on only if the size before had no failure).

**Line 1, Boaz's stuck cube:** `Boaz's stuck cube of 2026-12-22 | 2 down | finished | after 1 Dw, 3 y: green 1m: l' Dw2 l Dw2 l; after 3 Dw, 3 y: green 1: r Dw2 r' Dw2 r'`

**The failure, cube w500:227** (5 tiles down): green 5m (`l'`), then grey 10 (`Dw2 r2`) and grey 10m (`Dw2 l2`) take turns for ever:
the two moves undo each other, so the cube goes back and forth between two positions. The full line is in `w500.txt` (the line that
starts `cube w500:227`). The 11-picture list had the same loop at its Picture 10 (`l2 / r2` swapping two tiles back and forth); there it was
fixed by "not when a tile stands right under the empty place" ('not tile F42 F52' / 'not tile F44 F54').

Tiles down at the start: 2: 2, 3: 7, 4: 75, 5: 175, 6: 163, 7: 60, 8: 18. Cases played: green 2588, grey 131, blue 61.

This tests the recipe and the outlines as data. It does not show that a person can read the pictures.
