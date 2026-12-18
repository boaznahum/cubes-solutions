# ShengShou 3-Layer Pentahedron

Page: https://boaznahum.github.io/cubes-solutions/guides/shengshou-3-layer-pentahedron/

A 3-layer triangular prism. Top and bottom turn 120°, the three side faces turn 180°. Sold as the ShengShou 3-Layer Pentahedron (e.g. TheCubicle). It is also what the ShengShou Five Axis 5x5 becomes after its step 4 (centres built, edges paired): Boaz asked for this part as its own guide and model (2026-12-18), so the 5x5 guide sends readers here for its steps 5 to 8.

## Status (2026-12-18)

- **Written, waiting for Boaz's review:** the puzzle, the moves, the story (4 steps), step 1 (1a place the side edges with R/L then B; 1b flip two with `R L R L B L B L`), step 2 (`R U' R`), step 3 (`R U R U' R U' R U R U' R`), step 4 (U, then the 3-corner cases), why there is no parity.
- The method is the 5x5 leaflet's steps 5 to 8. Step numbers here: 1 = 5x5 step 5, ..., 4 = 5x5 step 8. The 5x5 page calls a wrong-way side edge "upside down"; here it is "flipped" (its two colours swapped).
- Boaz said not to stop on questions (2026-12-18): guesses are listed below for him to confirm.

## Guesses to confirm with Boaz

- The name and the product: is his "3-on-3" this puzzle (ShengShou 3-Layer Pentahedron), or only the reduced 5x5?
- The cut depth (1/4 of the triangle's height, giving a small top centre): only changes the drawings.
- Step numbering 1 to 4 on this page (not 5 to 8).

## Model

- `model.py`: its own 3-layer model (41 sticker places), moves `U U' D D' R L B`. Pieces are named by the faces they touch (`R-L` front side edge, `U-L` top edge on the green face, `D-R-B` bottom corner at the red/blue edge).
- Checks: centres never move; corners and top/bottom edges never twist; what each sequence does; the page's whole recipe (`solve`) solves 300 random mixes, with at most two of R/L/B in 1a and 0 or 2 flipped side edges after it; no parity (U always lines up the top edges, the top corners are solved or a 3-cycle).
- `figures.py`: the drawing code of the 5x5's `figures.py`, for 3 layers.
