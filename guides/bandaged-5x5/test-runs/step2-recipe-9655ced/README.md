# Step 2 recipe, 11 cases with ranks (9655ced): robot test, watcher session, 2026-12-22

Preview page from branch `claude/practical-einstein-0pc592`, commit 9655ced, not on main. Diff 2c83dc2..9655ced checked: no cheating
(new case 5 "flat on white, another back slot is free", renumbering, ranks; robot unchanged). Robot: `step2_robot.py OUT/page.html new SEED N OUT.txt`.
w = the cubes of the earlier runs; x = cubes nobody had seen.

| Cubes (+ Boaz's cube each time) | w: finished | x: finished |
|---|---|---|
| 500 | **500/500** | **500/500** |
| 1000 | **1000/1000** | **1000/1000** |
| 2000 | **2000/2000** | **2000/2000** |
| 5000 | **5000/5000** (most cases 11) | **5000/5000** (most cases 10) |

About 5.3 cases a cube. No failure in 17,000 cubes.

Boaz's cube: after 3 y, 1 Dw: green 1m `l' Dw2 l Dw2 l`; after 3 y, 3 Dw: green 1 `r Dw2 r' Dw2 r'`.

    cube w500:227 | 5 down | finished | after 1 y, 1 Dw: green 5m: Fw2 r' Fw2; after 1 y, 0 Dw: green 1m: l' Dw2 l Dw2 l; after 0 y, 2 Dw: green 1: r Dw2 r' Dw2 r'; after 1 y, 1 Dw: green 1: r Dw2 r' Dw2 r'
    cube w5000:1758 | 8 down | finished | after 0 y, 0 Dw: green 5m: Fw2 r' Fw2; after 1 y, 0 Dw: green 4m: l'; after 0 y, 1 Dw: green 2: Dw2 r2; after 1 y, 1 Dw: green 5: Fw2 l Fw2; after 2 y, 2 Dw: green 1: r Dw2 r' Dw2 r'

Cases: on how many cubes each was used (`tools/bandaged-5x5/step2_case_counts.py`), against the rank on the page:

```
w (8500 cubes)
case  1:   5126 cubes   60.3%  1 in 2
case  2:   3615 cubes   42.5%  1 in 2
case  3:   5534 cubes   65.1%  1 in 2
case  4:   2760 cubes   32.5%  1 in 3
case  5:   2312 cubes   27.2%  1 in 4
case  6:   6142 cubes   72.3%  1 in 1
case  7:   3074 cubes   36.2%  1 in 3
case  8:   2530 cubes   29.8%  1 in 3
case  9:   1570 cubes   18.5%  1 in 5
case 10:     34 cubes    0.4%  1 in 250
case 11:      2 cubes    0.0%  1 in 4250
x (8500 cubes)
case  1:   5246 cubes   61.7%  1 in 2
case  2:   3578 cubes   42.1%  1 in 2
case  3:   5416 cubes   63.7%  1 in 2
case  4:   2807 cubes   33.0%  1 in 3
case  5:   2339 cubes   27.5%  1 in 4
case  6:   6088 cubes   71.6%  1 in 1
case  7:   3014 cubes   35.5%  1 in 3
case  8:   2665 cubes   31.4%  1 in 3
case  9:   1465 cubes   17.2%  1 in 6
case 10:     40 cubes    0.5%  1 in 212
case 11:      3 cubes    0.0%  1 in 2833
```

Ranks that don't match: **case 5 is marked "very rare" but was used on 27% of the cubes**, and case 10 ("very rare", fewer than
1 in 300) on about 1 in 230. Case 9 ("sometimes", about 1 in 5) matches. The robot takes a random case among those that fit, so a
case that often fits alongside another (5 next to 4) gets used often.

This tests the recipe and the outlines as data. It does not show that a person can read the pictures.
