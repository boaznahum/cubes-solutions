# Step 2 on the page now on main, solved by the app's engine with a referee after every case (c443c72): watcher session, 2026-12-24

Branch `claude/kind-mayer-ro3i5s`, commit c443c72 (main merged in): `apps/bandaged-5x5-step2/test/stress.py SEED N OUT.txt`.
The solution is the app's `src/engine.js` (reads only the page's step 2 data, gets only where the 8 long tiles lie in the 16 holds);
the model turns the cube, and after every case a referee checks: no blocked turn; the orange tile in its slot; no tile down that
should stay (case 10: just the purple one); slotless cases: the tile only turned; yellow whole. Same seeds as the 021f103 run.

Review: engine.js does what the recipe on the page says (colour, side, Dw, each source in front, its cases from the top, the first
that fits); nothing found that a reader of the page couldn't see. Referee: strict on what each case promises; lenient in two small
ways, see below.

Strictness (`stress.py broken`, 65 cubes on each spoiled page): every spoiled page was caught (`broken.txt`): a move left out in
case 4 (23 caught), a wrong turn in case 4 (23), red outlines gone (54 blocked), case 2 gone (6 circles), case 11 gone (4 with no case),
cyan and purple mixed up (51).

| Cubes (+ Boaz's cube and the 4 stuck cubes each time) | w: finished | x: finished |
|---|---|---|
| 1000 | **1000/1000** | **1000/1000** |
| 2000 | **2000/2000** | **2000/2000** |
| 4000 | **4000/4000** | **4000/4000** |
| 10000 | **10000/10000** | **10000/10000** |

5.3 cases a cube, most 10. No failure in 34,000 cubes, and the referee found no wrong case.

Boaz's cube (case numbers as on main): after 3 y, 1 Dw: green 2m `l' Dw2 l Dw2 l`; after 3 y, 3 Dw: green 2 `r Dw2 r' Dw2 r'`.

    cube w500:227 | 5 down | finished | after 1 y, 1 Dw: green 3m: l'; after 0 y, 1 Dw: blue 9: Lw2 Dw2 Lw Dw2 Lw2; after 0 y, 2 Dw: green 7m: Rw' Fw l Fw' Rw; after 1 y, 1 Dw: green 4: Fw d Fw'; after 1 y, 1 Dw: green 4m: Fw' d' Fw
    cube w5000:1758 | 8 down | finished | after 0 y, 0 Dw: green 5m: Fw2 r' Fw2; after 1 y, 0 Dw: green 3m: l'; after 0 y, 1 Dw: green 1: Dw2 r2; after 1 y, 1 Dw: green 2: r Dw2 r' Dw2 r'; after 2 y, 0 Dw: green 4: Fw d Fw'

Cubes that used each case (`tools/bandaged-5x5/step2_case_counts.py`); ranks on the page: 1-4, 6-8 common, 5 backup, 9 sometimes, 10-11 very rare:

```
w (17000 cubes)
case  1:   7516 cubes   44.2%  1 in 2
case  2:  10300 cubes   60.6%  1 in 2
case  3:   6639 cubes   39.1%  1 in 3
case  4:  12039 cubes   70.8%  1 in 1
case  5:   2185 cubes   12.9%  1 in 8
case  6:  12905 cubes   75.9%  1 in 1
case  7:   4351 cubes   25.6%  1 in 4
case  8:   4071 cubes   23.9%  1 in 4
case  9:   3248 cubes   19.1%  1 in 5
case 10:     55 cubes    0.3%  1 in 309
case 11:      7 cubes    0.0%  1 in 2429
x (17000 cubes)
case  1:   7602 cubes   44.7%  1 in 2
case  2:  10338 cubes   60.8%  1 in 2
case  3:   6583 cubes   38.7%  1 in 3
case  4:  11979 cubes   70.5%  1 in 1
case  5:   2337 cubes   13.7%  1 in 7
case  6:  12928 cubes   76.0%  1 in 1
case  7:   4207 cubes   24.7%  1 in 4
case  8:   4237 cubes   24.9%  1 in 4
case  9:   3159 cubes   18.6%  1 in 5
case 10:     80 cubes    0.5%  1 in 212
case 11:      5 cubes    0.0%  1 in 3400
```

Ranks fit, except that cases 7 and 8 ("common", "about 1 cube in 3 or more") came up on about 1 in 4. Case 10 is under the 1 in 200
of "very rare" (1 in 309 and 1 in 212).

Where the referee is lenient: (1) it checks that no tile that was up came down, but not that an up tile stayed in its own slot (a
case that swapped two up tiles would pass); (2) for the slotless cases (9, 11) it checks only that the tile moved and is not up, not
where it went. Neither is met on the present page as far as these runs show, but both are cheap to tighten.

This tests the recipe and the outlines as data. It does not show that a person can read the pictures.
