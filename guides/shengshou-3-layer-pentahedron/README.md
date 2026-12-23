# ShengShou Five Axis 3x3 (3-Layer Pentahedron)

Page: https://boaznahum.github.io/cubes-solutions/guides/shengshou-3-layer-pentahedron/

A 3-layer triangular prism. Top and bottom turn 120°, the three side faces turn 180°. Sold as the ShengShou 3-Layer Pentahedron (e.g. TheCubicle). Called Five Axis 3x3 here to match the Five Axis 5x5 (Boaz, 2026-12-19); the folder name and web address stay as they are. It is also what the ShengShou Five Axis 5x5 becomes after its step 4 (centres built, edges paired): Boaz asked for this part as its own guide and model (2026-12-18), so the 5x5 guide sends readers here for its steps 5 to 8.

## Status (2026-12-18)

- **Written, waiting for Boaz's review.** 3 steps: 1 side edges (1a place with R/L then B; 1b flip two with `R L R L B L B L`), 2 the first layer **built on top**, white on top (2a edges `R D R`, 2b corners `R D' R D R D R D' R D R`, bottom layer as the store), 3 turn over like a steering wheel and do the last layer (U, then the 3-corner cases).
- **Why the first layer is on top** (Boaz, 2026-12-18): "what is important is that it is the first layer, so a human can solve it viewing the layer at the top; that's how humans prefer to think, like on a 3x3 you teach the first layer while it is on top". The leaflet builds it at the bottom with `R U' R` and `R U R U' R U' R U R U' R`; ours are those turned over and mirrored, checked on the model.
- **Checked on the real puzzle by Boaz (2026-12-18):** 2a, `R D R`, works.
- Side edges must come first: R, L, B swap a face's top and bottom rows, so they would break a finished layer.
- The 5x5 page calls a wrong-way side edge "upside down"; here it is "flipped" (its two colours swapped).
- Boaz said not to stop on questions (2026-12-18): guesses are listed below for him to confirm.
- **Arrows (Boaz, 2026-12-19):** in black and white he couldn't follow the moves in 2a, 2b and step 3. The guide's pictures now have arrows from each piece to where it goes (2a, 2b on the 3D view; step 3 as the top seen from above with the side faces' top row folded out, before → after). The cheat sheets use one picture with the arrows and the moves instead of before → after (`*-flow.svg`, drawn by `flow()` and `top_flow()` in `figures.py`).
- **Cheat sheets on two pages (Boaz, 2026-12-20):** two columns in print, bigger pictures; 1a is one picture with a two-headed arrow (the swap `R` makes), 1b one picture with the two flipped edges outlined (`s1-r-flow.svg`, `s1-flip-flow.svg`); step 3 spans both columns, its two cases side by side.
- **Move blocks (2026-12-20):** 2b and step 3 are each X, one turn, X (2b: `R D' R D R` `D` `R D' R D R`; case 1: `R U R U R U R` `U'` `R U R U R U R`), so the pictures write them as three lines, as the 5x5's parity (`move_lines` in `figures.py`).
- **2a lift (Boaz, 2026-12-19):** `R D R (D')`, one picture with an arrow straight down. The extra `D'` brings the dropped edge to the bottom of the same face, where you can see it (plain `R D R` drops it to the back, out of sight); the page says it can be left out once understood. Model: `LIFT_EDGE`.

## Guesses to confirm with Boaz

- The name and the product: is his "3-on-3" this puzzle (ShengShou 3-Layer Pentahedron), or only the reduced 5x5?
- The cut depth (1/4 of the triangle's height, giving a small top centre): only changes the drawings. Not yet checked on a real 3-Layer Pentahedron.
- The hold for steps 1 and 2: white on top, red left, green right (the 5x5 turned over like a steering wheel, as in its step 4b).

## Model

- `model.py`: its own 3-layer model (41 sticker places), moves `U U' D D' R L B`. Its frame is always the hold: U is whatever is on top. White-on-top pictures recolour by `HOLD_OVER`; `turn_over()` is the steering-wheel turn. Pieces are named by the places they touch (`R-L` front side edge, `U-R` top edge on the right face, `D-R-B` bottom corner at the right/back edge).
- Checks: centres never move; corners and top/bottom edges never twist; the steering-wheel turn is a real turn (a move held one way = the R/L, U/D-swapped move held the other way); what each sequence does; the page's whole recipe (`solve`) solves 300 random mixes, with at most two of R/L/B in 1a, 0 or 2 flipped side edges after it, and no parity in step 3.
- `figures.py`: the drawing code of the 5x5's `figures.py`, for 3 layers.

## Black-and-white cheat sheet (Boaz, 2026-12-19)

`cheat-sheet-bw.html` is the colour sheet for a black-and-white printer: every piece that matters carries its colour's letter (Y W G R B), no colour at all: a piece that matters is white with its letter, one that doesn't matter is light grey with no letter (as on the 5x5, 2026-12-20; with no colour fills, grey can't be mistaken for yellow), and the orange outline is dashed black. Letters are sized to fit inside their piece. Its pictures are in `img/bw/`, drawn by `figures.py` (the `BW` pass, only the pictures in `BW_PICS`). The page is made from the colour sheet by `python3 bw_sheet.py`: after changing `cheat-sheet.html`, run `figures.py` then `bw_sheet.py`. Both sheets link to each other and must pass `tools/cheat-sheet-fit.js`.
