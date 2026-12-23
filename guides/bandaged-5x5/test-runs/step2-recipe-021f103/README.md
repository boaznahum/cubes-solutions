# Step 2 recipe, new grey case 11 (021f103): robot test, watcher session, 2026-12-23

Preview page from branch `claude/practical-einstein-0pc592`, commit 021f103, not on main. Diff 9655ced..021f103 checked: no cheating
(new case 11 "lying across", Lw2 Dw2 Lw Dw2 Lw2 / Rw2 Dw2 Rw' Dw2 Rw2; texts and ranks; the robot's docstring only).
Twice as many cubes as the 9655ced run, same seeds (the first half of each is last time's cubes). w = the cubes of the earlier runs, x = new.

| Cubes (+ Boaz's cube each time) | w: finished | x: finished |
|---|---|---|
| 1000 | **1000/1000** | **1000/1000** |
| 2000 | **2000/2000** | **2000/2000** |
| 4000 | **4000/4000** | **4000/4000** |
| 10000 | **10000/10000** (most cases 11) | **10000/10000** (most cases 10) |

About 5.3 cases a cube. No failure in 34,000 cubes.

Boaz's cube: after 3 y, 1 Dw: green 1m `l' Dw2 l Dw2 l`; after 3 y, 3 Dw: green 1 `r Dw2 r' Dw2 r'`.

    cube w500:227 | 5 down | finished | after 1 y, 1 Dw: green 5m: Fw2 r' Fw2; after 1 y, 0 Dw: green 1m: l' Dw2 l Dw2 l; after 0 y, 2 Dw: green 1: r Dw2 r' Dw2 r'; after 1 y, 1 Dw: green 1: r Dw2 r' Dw2 r'
    cube w5000:1758 | 8 down | finished | after 0 y, 0 Dw: green 5m: Fw2 r' Fw2; after 1 y, 0 Dw: green 4m: l'; after 0 y, 1 Dw: green 2: Dw2 r2; after 1 y, 1 Dw: green 5: Fw2 l Fw2; after 2 y, 2 Dw: green 1: r Dw2 r' Dw2 r'

The 4 stuck cubes (`step2_robot.py PAGE.html tools/bandaged-5x5/step2_stuck_cubes.json`, 3 robots each): **12/12 finished**, no
blocked turn, 7.1 cases a cube, most 9; case 11 used once on each.

Every real position (`step2_every_way.py PAGE.html`): 3,786,730 ways the tiles can lie on a real cube; no green case fits in 999;
**no case at all: 0; a circle or dead end possible: 0.**

Is "real" fair? `step2_every_way.py` leaves out ways that the solved cube can't reach with the sequences in its list SPREAD.
If that list were too short, it would call real positions "not real" and hide failures. Its own test (`step2_real_cubes.py`)
already tries 214,000 more sequences. The watcher's own check, `tools/bandaged-5x5/step2_real_audit.py`: 5000 more scrambled cubes
(seed a), followed through step 2 by the robot, every position recorded after every turn (whole-cube turns and cases):
**55,848 different positions, all 55,848 in the list.** So the list holds every position that real cubes met. It is a sample,
not a proof: a real position no cube met could still be missing.

Cases: on how many cubes each was used (`tools/bandaged-5x5/step2_case_counts.py`):

```
w (17000 cubes)
case  1:  10396 cubes   61.2%  1 in 2
case  2:   7154 cubes   42.1%  1 in 2
case  3:  11008 cubes   64.8%  1 in 2
case  4:   5529 cubes   32.5%  1 in 3
case  5:   4637 cubes   27.3%  1 in 4
case  6:  12281 cubes   72.2%  1 in 1
case  7:   6186 cubes   36.4%  1 in 3
case  8:   5084 cubes   29.9%  1 in 3
case  9:   3142 cubes   18.5%  1 in 5
case 10:     60 cubes    0.4%  1 in 283
case 11:      9 cubes    0.1%  1 in 1889
x (17000 cubes)
case  1:  10486 cubes   61.7%  1 in 2
case  2:   7190 cubes   42.3%  1 in 2
case  3:  10872 cubes   64.0%  1 in 2
case  4:   5601 cubes   32.9%  1 in 3
case  5:   4750 cubes   27.9%  1 in 4
case  6:  12164 cubes   71.6%  1 in 1
case  7:   6125 cubes   36.0%  1 in 3
case  8:   5279 cubes   31.1%  1 in 3
case  9:   3027 cubes   17.8%  1 in 6
case 10:     91 cubes    0.5%  1 in 187
case 11:      8 cubes    0.0%  1 in 2125
```

Ranks: the page says "very rare" = fewer than 1 in 200. Case 10 came up on 1 in 283 (w) but 1 in 187 (x), just over that line; case 11 on about 1 in 2000. Case 5 is now "backup" (27-28%).

This tests the recipe and the outlines as data. It does not show that a person can read the pictures.
