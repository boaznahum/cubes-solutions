# ShengShou Five Axis 5x5 (5-Layer Pentahedron)

Page: https://boaznahum.github.io/cubes-solutions/guides/shengshou-five-axis-5x5/

A triangular prism. Top and bottom turn 120°, three side axes (through the middle of each side face, level) turn 180°. Sold as the ShengShou (Sengso) Five Axis 5x5; listed in the Twisty Puzzles museum as the 5-Layer Pentahedron (2024). Not related to the Axis Cube (a cube shape mod). Boaz has one with the ShengShou tutorial leaflet (8 steps, Chinese and English).

## Status (2026-12-18)

- **On the page:** puzzle, outer-move notation, leaflet steps 6, 7, 8 (bottom edges, bottom corners, top corners), why corners never twist. All sequences checked in `model.py`.
- **Not yet:** leaflet steps 1 to 5. They use inner moves `TU TD TR TL TB MR ML` that the leaflet never defines. Guess: `T*` moves are inner slices (the `TU`/`TD` ones appear with primes, so they turn 120°; `TR`/`TL`/`TB` never have primes, so they are side-axis half turns), `M*` the side axes' middle layer. Ask Boaz before modelling them.
- Boaz was stuck on the corner commutators; step 8 and "why corners never twist" answer that.

## Model and assumptions

- `model.py` samples sticker regions from the geometry: side cuts at 1/5 and 2/5 of the triangle's height from each side face (gives 5 equal columns per side face), 5 equal rows. **Assumption, not checked on the puzzle.** Only outer moves matter for steps 6 to 8, and those depend only on the 1/5 cut.
- Moves: `U`/`D` 120° clockwise seen from above / below; `R`, `L`, `B` half turns of the outer side layers. `U` direction matches the leaflet's arrows (front of the top goes left).
- Facts the model checks: corners and top/bottom edges never twist/flip (a side half turn swaps the top and bottom faces); step 8 case 1 cycles the 3 top corners clockwise seen from above (case 2 is its inverse); step 7 takes the top right-back corner to the bottom front, moving only top-layer pieces besides; step 6 takes the top edge on the left face to the bottom of the right face.
- Step 8 also cycles the three plain yellow pieces in the middle of the top (invisible). Mentioned on the page.
- Not checked: that a `U` turn always matches the top edges before step 8 (the leaflet says so). With inner moves, edge-group parity could in principle differ; revisit once steps 1 to 5 are modelled.

## Leaflet sequences not yet on the page

Step 1: `y`, `TU' R TU`, `TB R TB`. Step 2: `TD MR TD' R TD MR TD'`, `TD' ML TD L TD' ML TD`, `TU (R TD' R TD R) TU' (R TD' R TD R)`, `TU' (R TD' R TD R) TU (R TD' R TD R)`. Step 3: `TR U TR U' TR U' TR U TR U' TR`, `MR L MR TL MR ML`, `ML MR ML MR`. Step 4: `TR U R U' TR`, `TL U' L U TL`, `(MR L MR TL MR ML) U (MR L MR TL MR ML) U' (MR L MR TL MR ML)`. Step 5 flip: `(R L R L)(B L B L)`: in the model it flips the right-back and left-back side edges in place (each turns upside down, colours swapped) and swaps the top and bottom corners at the right-back and left-back edges.
