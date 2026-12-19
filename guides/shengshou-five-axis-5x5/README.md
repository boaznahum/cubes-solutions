# ShengShou Five Axis 5x5 (5-Layer Pentahedron)

Page: https://boaznahum.github.io/cubes-solutions/guides/shengshou-five-axis-5x5/ (steps 1 to 4).

Steps 5 to 8 are the 3-layer prism the puzzle becomes after step 4: Boaz asked for them as their own guide and model (2026-12-18), `guides/shengshou-3-layer-pentahedron/`. `model.py` here still checks steps 5 to 8 on the 5x5 too.


A triangular prism. Top and bottom turn 120°, three side axes (through the middle of each side face, level) turn 180°. Sold as the ShengShou (Sengso) Five Axis 5x5; listed in the Twisty Puzzles museum as the 5-Layer Pentahedron (2024). Not related to the Axis Cube (a cube shape mod). Boaz has one with the ShengShou tutorial leaflet (8 steps, Chinese and English).

## Status (2026-12-18)

- **On the page:** the puzzle, the notation, the story, all 8 steps, the "now a 3-layer prism" section after step 4, why corners never twist. All sequences checked in `model.py`.
- **The inner moves, as far as we know.** Boaz confirmed (2026-12-18, with photos): the second layer from the top turns 120° on its own, and a side face's middle layer turns 180° on its own. The model has them as `u`, `E`, `d` (2nd, 3rd, 4th horizontal layers) and `r`, `l`, `b` (side middle layers).
- **Reading of the leaflet's notation** (from the model; Boaz confirmed TR = outer + middle as one block, a half turn of two clicks, 2026-12-18): `TU`/`TD` = second layer from the top/bottom; `TR`/`TL`/`TB` = outer + middle layer of that face together; `MR`/`ML` = middle layer alone. This is the only reading tried (u or U+u; d or D+d; T and M each middle or outer+middle) under which the sequences do tidy jobs: step 2 case 1 is a 3-cycle of side-edge pieces; step 3 case 3 swaps two top and two bottom centre pieces; step 4's last sequence swaps two pairs of top edge pieces. These three are in `CHECKS`. On the page in "How to hold it, and the moves", with pictures.
- **The page's own notation** (Boaz, 2026-12-18, for consistency): `T` = outer + inner layer together, `M` = inner layer alone, on all five axes (`TU TD TR TL TB`, `MU MD MR ML MB`). It differs from the leaflet only in `TU`/`TD`: the leaflet's are the inner layer alone, `MU`/`MD` here. `model.py` has `notation()` for the page and `leaflet()` for the leaflet, and checks that the step 1 sequences are the same moves under both.
- **The story** (Boaz asked for it before any step details, 2026-12-18) is on the page: a table of the 8 steps (starts from, goal, parity) and the one parity case. Parity facts are in `CHECKS`: corners and side-edge outer pieces are always swapped evenly (no lone upside-down side edge, no 2-corner swap); side-edge and top/bottom-edge middles swap together; the two kinds of top/bottom edge outer pieces swap together, so the last two edges of step 4 have only one case, the one the leaflet's last step 4 sequence fixes (it also swaps hidden plain centre pieces oddly: that is the parity's cause).
- **Step 1c rewritten Boaz's way (2026-12-19): one face at a time.** The face to fix on the right, a face with a corner it needs on the left (only a store). Case 1 `L MU ML MU' L MU ML MU'` (good corner at the top of the left front-edge column), case 2 `L MD' ML MD L MD' ML MD` (at the bottom). Each changes only one corner of the right face. The leaflet's case 1 (with `R` in front) is no longer used: it moves two corners on the right face. Model: `s1c_round`, checked on 300 mixes.
- **Step 1 (side centres) written, waiting for Boaz's review (2026-12-18).** Tools: `R`/`L` (turn one face's centre block half round, no other centre moves), `MU' R MU` (row swap), `TB R TB` (column swap), and the leaflet's step 1 cases with `R`/`L` added in front, which makes them pure 3-cycles of centre corners (commutator [R, MD MR MD'] (leaflet: TD MR TD')). The leaflet's versions without it also turn the right face's centre block. All in `CHECKS`.
- **Step 2 (pair the side edges) written, waiting for Boaz's review (2026-12-18).** Tools: the leaflet's two cases (back-right / back-left upper wing -> front top -> front bottom -> back slot) and `B case B` for the back lower wings. Fact: a wing never flips in its slot. Recipe (bottom wing to front top, then the top wing's tool) and "the third edge pairs itself" checked from random mixes in `CHECKS`.
- **Step 3 (top and bottom centres) written (2026-12-18).** The leaflet's three cases, with `U`/`D` set-ups; recipe checked from random mixes.
- **Step 4 (pair the top and bottom edges) written (2026-12-18), our own recipe, not the leaflet's.** The leaflet only gives `TR U R U' TR`, `TL U' L U TL` and the parity sequence, and says "use an unpaired edge as an exchange block". The page uses them as commutators: `D' (TR U R U' TR) D (TR U R U' TR)` (right tool: bottom-left front end -> top-right front end, a pure 3-cycle of end pieces plus 3 corners) and its mirror (left tool). 4a: the top edges with those, the bottom as store. 4b: bottom tools `R (C1) D (C1) D' R` and `L (C2) D' (C2) D L` (pure 3-cycles of the three bottom end pieces of one kind), once or twice each; first the parity sequence moved to the bottom (`L`->`B`, `U`->`D`) if two pieces of a kind need to swap. Fact: end pieces of top/bottom edges fall in two orbits of 6 (never turn round). All checked from 200 random mixes.
- **The 3-layer prism section** (Boaz asked, 2026-12-18): after step 4 use only outer moves; the top and bottom each act as one centre colour, their edges as single edges.
- **Step 5 (side edges in place) written (2026-12-18):** `R`/`L` then `B` to place; `(R L R L)(B L B L)` flips the two back edges (the puzzle turned so the good one is in front). Checked from random mixes.
- **Checked on Boaz's puzzle (2026-12-18):** steps 1 to 3 (he solved them with the page); 4b sequence A backwards ✓; 4b parity sequence `(ML B ML TB ML MB) U (ML B ML TB ML MB) U' (ML B ML TB ML MB)` ✓.
- **Waiting for Boaz's review:** steps 2 to 5.
- Boaz was stuck on the corner commutators; step 8 and "why corners never twist" answer that.

## Model and assumptions

- `model.py` samples sticker regions from the geometry. Side cuts at 1/6 and 1/3 of the triangle's height from each side face. The 1/3 cut passes through the centre: Boaz's photo of the top shows the pieces meeting at a point, with no centre piece (an earlier model had the cut at 2/5 and a small centre piece; that broke step 4's last sequence). The 1/6 depth is a guess that only changes drawing widths, not which piece is where. 5 equal rows.
- Moves: `U`/`D` 120° clockwise seen from above / below; `R`, `L`, `B` half turns of the outer side layers. `U` direction matches the leaflet's arrows (front of the top goes left).
- Facts the model checks: corners and top/bottom edges never twist/flip (a side half turn swaps the top and bottom faces); step 8 case 1 cycles the 3 top corners clockwise seen from above (case 2 is its inverse); step 7 takes the top right-back corner to the bottom front, moving only top-layer pieces besides; step 6 takes the top edge on the left face to the bottom of the right face.
- Step 8 also cycles plain yellow pieces in the top (invisible). Mentioned on the page.
- Not checked: that a `U` turn always matches the top edges before step 8 (the leaflet says so).

## Leaflet sequences not yet on the page

Step 1: `y`, `TU' R TU`, `TB R TB`, `TD MR TD' R TD MR TD'`, `TD' ML TD L TD' ML TD`. Step 2: `TU (R TD' R TD R) TU' (R TD' R TD R)`, `TU' (R TD' R TD R) TU (R TD' R TD R)`. Step 3: `TR U TR U' TR U' TR U TR U' TR`, `MR L MR TL MR ML`, `ML MR ML MR`. Step 4: `TR U R U' TR`, `TL U' L U TL`, `(MR L MR TL MR ML) U (MR L MR TL MR ML) U' (MR L MR TL MR ML)`. Step 5 flip: `(R L R L)(B L B L)`: in the model it flips the right-back and left-back side edges in place and swaps the top and bottom corners at those edges.

## Later (Boaz, 2026-12-18)

For each step, or at least the major ones, either add Boaz's own photos of the puzzle in that state (background removed, as in `CLAUDE.md`), or make the drawings more realistic. Ideas for the drawings: the pillowed (bulging) faces, rounded stickers with gaps, light shading per face, column widths measured from his photos.
