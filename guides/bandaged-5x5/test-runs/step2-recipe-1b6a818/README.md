# Step 2 recipe, case 10 dropped, new case 6: robot test, watcher session, 2026-12-22

Preview page from branch `claude/practical-einstein-0pc592`, commit 1b6a818 (`python3 tools/bandaged-5x5/step2_human_page.py OUT`), not on main.
Robot: `tools/bandaged-5x5/step2_robot.py OUT/page.html new wN N wN.txt` on that commit, seeds w500, w1000, w2000, w5000 (the same cubes as
the 99c2917 run for w500, so w500:227 is in it).

Review of 99c2917..1b6a818 (robot, page, step2_reds.py): no cheating. Case 10 and the rescue line are gone; "no case fits" is now a
failure; the robot's own Dw and y turns while looking are asserted. Case 6 is "a tile standing low in front", no free slot, no red.

| Cubes (+ Boaz's cube each time) | Finished | Failed | Cases per cube | Most cases | Colours played |
|---|---|---|---|---|---|
| 500 (w500) | **500** | 0 | 5.4 | 9 | green 2591, blue 110, grey 2 |
| 1000 (w1000) | **1000** | 0 | 5.2 | 9 | green 5027, blue 180, grey 3 |
| 2000 (w2000) | **2000** | 0 | 5.3 | 9 | green 10146, blue 392, grey 5 |
| 5000 (w5000) | 4999 | **1 (in a circle)** | 5.3 | 60 (the failure) | green 25433, blue 1019, grey 17 |

Boaz's cube (line 1 of every file), finished: after 1 Dw, 3 y: green 1m `l' Dw2 l Dw2 l`; after 3 Dw, 3 y: green 1 `r Dw2 r' Dw2 r'`.

Cube w500:227 (the circle of 99c2917) now finishes: green 5m `l'`; blue 6m `Rw2 Dw2 Rw' Dw2 Rw2`; green 2 `Fw d Fw'`; green 3m `Lw' f Lw`;
green 2 `Fw d Fw'`; green 2m `Fw' d' Fw`.

**The failure, cube w5000:1758** (8 tiles down at the start): blue 6m `Rw2 Dw2 Rw' Dw2 Rw2` again and again (after 2 y, then after 0 y,
and so on): no green case ever fits, and case 6 on the front and on the back undo each other. Tiles at the end: B54 B44, D12 D22,
D25 D24, D54 D44, U14 U24, U21 U22, U45 U44, U52 U42. Full line in `w5000.txt`.

This tests the recipe and the outlines as data. It does not show that a person can read the pictures.
