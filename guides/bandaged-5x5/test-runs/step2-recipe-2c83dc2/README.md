# Step 2 recipe as Boaz approved it (colour, side, Dw, source): robot test, watcher session, 2026-12-22

Preview page from branch `claude/practical-einstein-0pc592`, commit 2c83dc2, not on main. Same cases as 1b6a818; only the loop
order (side outside, Dw inside) and the recipe text changed. Diff checked: no cheating.
Robot: `tools/bandaged-5x5/step2_robot.py OUT/page.html new wN N wN.txt`, the same cubes as the 1b6a818 run.

| Cubes (+ Boaz's cube each time) | Finished | Failed | Cases per cube | Most cases | Colours played |
|---|---|---|---|---|---|
| 500 | **500** | 0 | 5.4 | 9 | green 2597, blue 123, grey 1 |
| 1000 | **1000** | 0 | 5.2 | 9 | green 4999, blue 189, grey 5 |
| 2000 | **2000** | 0 | 5.3 | 9 | green 10180, blue 421, grey 11 |
| 5000 | 4999 | **1 (in a circle)** | 5.3 | 60 (the failure) | green 25385, blue 1166, grey 14 |

Boaz's cube: after 3 y, 1 Dw: green 1m `l' Dw2 l Dw2 l`; after 3 y, 3 Dw: green 1 `r Dw2 r' Dw2 r'`.

Cube w500:227 finishes: after 1 y, 1 Dw: green 5m: l'; after 0 y, 1 Dw: blue 6: Lw2 Dw2 Lw Dw2 Lw2; after 0 y, 2 Dw: green 4m: Rw' Fw l Fw' Rw; after 1 y, 1 Dw: green 2: Fw d Fw'; after 1 y, 1 Dw: green 2m: Fw' d' Fw

**The failure is the same cube as in 1b6a818, w5000:1758** (8 down): blue 6m `Rw2 Dw2 Rw' Dw2 Rw2` after 2 Dw, then after 0 Dw, for
ever; no green case fits. The loop order doesn't change it. Full line in `w5000.txt`.

This tests the recipe and the outlines as data. It does not show that a person can read the pictures.
