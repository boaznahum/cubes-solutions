# Bandaged 5x5

Page: https://boaznahum.github.io/cubes-solutions/guides/bandaged-5x5/ (in progress: steps 1, 3 and 4, step 2 with one tile down, step 5a; the rest of step 2, and steps 5b and 5c, to come).

**State (2026-12-20, night):** Boaz's cube has steps 1 to 4 and 5a done ("I finished !!!": the yellow face all yellow; which 5a cases he used is not recorded). Next: 5b, the edge halves (side and white centres don't matter yet), then 5c, the other centres.

On the page now: steps 1, 3, 4; step 2 with one tile down (six cases); step 5's plan and 5a (four cases, plus a front turn for the other front spots, with the case's last `f` and the turn back joined into one `Fw`, Boaz's ideas). Every sequence is checked on the model.

Still to do:
- 5b (edge halves, parity) and 5c (other centres): design on the model, then the page.
- Mark on the page which sequences Boaz has tried. Step 2: two of the six worked, which two isn't recorded; he will review them all. 5a: not yet confirmed.
- Step 2 with two or more tiles down; a tile flat on yellow.
- Step 4's pictures redrawn as front-right cube views with arrows, no back-face moves.
- The cheat sheet: Boaz asked to leave it until the guide is finished. It has steps 1 to 4 and 5a (four cases and the front-turn rule written `F'`…`F`, unmerged, also correct); it will need 5b, 5c and the other changes above.

A 5x5 cube in which some pieces are joined in pairs by one long tile; the tiles move with their pieces. Boaz bought it in December 2026: **Calvin's Puzzle 5x5x5 Bandage Cube B455** (name from the shop listing Boaz found, 2026-12-20; the same listing also shows a different Calvin's 5x5 with tiles only on the middle cross of each face, which is not this cube). The Rubik's wiki [Bandaged Cube](https://rubiks.fandom.com/wiki/Bandaged_Cube) page covers bandaged cubes in general, not this one.

## The long tiles (from Boaz's photos)

- Six photos of the scrambled puzzle (2026-12-20) show 16 long tiles: 4 corner + edge half (each a tile on both of its faces), 4 edge middle + T-centre, 8 edge half + X-centre.
- Every tile is red, blue, green or orange, and each of those colours has 2 corner tiles, 1 edge-middle tile and 2 edge-half tiles; a corner tile's third sticker is yellow. **Read from that:** solved, the top two rows of each side face are five upright tiles (every top corner, top edge half and top edge middle joined to the piece under it). `BARS` in `model.py`. **Confirmed 2026-12-20** by the maker's net in the shop listing: the side faces' two rows next to yellow are five upright tiles each. (The page still calls it an assumption until it is rewritten.)
- The first guess (one photo, 2026-12-19) had only the 8 corner and edge-middle tiles (`BARS_GUESS`). A full draft of steps 2 to 4 was built for it (`TOOLS`, `Solver` in `model.py`; the page as it was is in commit `bee8f1b` on branch `claude/band-cube`). With the 16 tiles, 10 of its 18 sequences are blocked, so it is not on the page. Kept for the rework.

## Facts the model checks (`python3 model.py`)

- A long tile of any of the three kinds always lies across exactly one outer cut (between an outer layer and the layer next to it). So two-layer turns and middle-layer turns are never blocked (all 96 places checked).
- Step 1 (the 3x3 beginner guide's own solver, `../beginner-3x3/model.py`, with every face turn made two-layer) solves the frame of 200 random scrambles of the 16-tile puzzle, with no turn blocked; the corner and edge-middle tiles are then home. That solver fails on some held-turned starts, so the model first turns the cube so its centres are home.
- The earlier draft's checks, against `BARS_GUESS`.

## Checked on Boaz's cube (2026-12-20)

Six photos of the scrambled cube were read into the model (each colour 25 times; 16 joined pairs of the three kinds; only one way of fitting the photos together makes every piece real). Boaz then tried every face: outer layer alone, second layer alone, both together, middle. The model said: alone blocked, together and middle turn, on all six faces; it matched on all 24. A new prediction also held: after a half turn of the top two layers (yellow on top, blue in front), the blue outer layer and the second layer each turn alone.

## Plan (Boaz's, 2026-12-20; the page follows it)

1. **Yellow layer** of the big 3x3 (the beginner guide's steps 1 and 2, two-layer turns). On the page.
2. **The 8 edge-half + X-centre long tiles up** next to yellow, on any face. Boaz did it on his cube with moves found for each position (`r Dw r' Dw' r'` and its mirror `l' Dw' l Dw l`, `R d2 R'`, `Dw Lw' f Lw`, `Rw' Fw' r2 Fw Rw`, `Dw R' b2 R`). He liked `R' b2 R` (face, inner half turn, face back). On the page: **one tile down** (`STEP2`), six cases. Hold the empty place in front; turn `Dw` until the tile is on the front where its case shows. Boaz's rules: the tile always on the front (or, flat on white, its yellow end in the front's bottom row), no back-face moves, and the pictures show only the cube from the front and right (front = left half, marked "front"), no bottom square. Place right of centre: standing in the front's bottom left `r Dw2 r' Dw2 r'`, across row 4 of the front `Dw F d' F'`, flat under it `Fw d Fw'`. Place left of centre: standing in the front's bottom right `l' Dw2 l Dw2 l`, across row 4 of the front `Dw' F' d F`, flat under it `Fw' d' Fw`. The model checks all 96 positions (4 empty places × 6 cases × 4 `Dw`). No short move only stands a down tile upright, so each place gets its own move instead. Not covered yet: two or more tiles down, and a tile flat on yellow (no solution within 6 moves). Record every new case Boaz meets here and on the page. **Tried on Boaz's cube:** two of the six worked (he doesn't remember which); he will review them all, so treat each as not yet confirmed.
3. **Finish the 3x3**: the beginner guide's steps 3 to 6, cube turned over, every letter two-layer (`STEP3`). The long tiles sit inside the yellow layer's corner chunks, so they stay up. On the page; done by Boaz on his cube.
4. **Long tiles home** by swaps (`STEP4`). A tile left of centre (seen straight on, yellow on top) stays left of centre on any face, so the 8 tiles are two sets of 4. Four swaps, found by a search for the shortest moves that keep the 3x3: `F2 r2 F2` / `F2 l2 F2` (front and back), `F' Uw F' r2 F Uw' F` / `F Uw' F l2 F' Uw F'` (front and the left / right face). Each is "set up, inner half turn, undo": the inner layers hold no 3x3 piece, so the 3x3 stays solved. Nothing shorter than 7 moves swaps tiles on neighbouring faces, even with only the yellow layer kept (so doing step 4 before step 3 is no easier). The model checks all 576 orders. **Done on Boaz's cube** (2026-12-20). Its pictures (seen from above, side rows folded out) are to be redrawn as front-right cube views with arrows, with no back-face moves (the front-and-back swaps use a back tile: look for set-ups that bring it to a face he sees).
5. **Small pieces**: 12 free edge halves (the low halves of the 4 upright edges, both halves of the 4 bottom edges), 16 X-centres and 20 T-centres (4 + 4 inside yellow, 4 + 4 on white, the rest in rows 3 and 4 of the side faces). Once all tiles are home only `U` and `u` alone are blocked. Plan, being checked on the model:
   - 5a **yellow centres** (Boaz's choice to start): the 8 inside the yellow face. A yellow centre already on top is done (same-colour centres look alike), so every source is on white or a side face. **On the page** (`STEP5A`): seven 8-move sequences, each a 3-cycle of X- or T-centres found by a search for commutators that avoid `U` and `u`. The source is always brought to the front (Boaz: "bringing source to front is ok, to save long algs from back"), or on white next to the front; the target is a fixed top spot, made non-yellow by turning `Uw` first. Four cases to remember (Boaz, 2026-12-20: "rotating F brings you to the previous case… less to memorize"): X-centre front row 4 right `D' r D f' D' r' D f`, on white front-left `f2 Dw' r Dw f2 Dw' r' Dw`; T-centre front row 4 middle `D M' D' f D M D' f'`, on white front `D2 Lw2 f2 Lw2 D2 Lw2 f2 Lw2`. Elsewhere on the front, turn the front to a case's spot, do the case, turn it back: the case's `f` turned the same way as the front, so its last `f` and the turn back join into one `Fw` (Boaz: "f F is Fw"): X row 4 left `F' D' r D f' D' r' D Fw`, T row 3 right `F D M' D' f D M D' Fw'`, left `F' D M' D' f' D M D' Fw` (the T case works with `f` either way). They replaced three separate sequences. The cheat sheet still writes them as `F'`…`F` (unmerged, also correct): Boaz asked to leave the sheet until the guide is finished. No single turn sets up the white cases as front ones. The model checks each moves only its 3 pieces, never blocked, after any `Uw` turn, and that the recipe solves the yellow face on 60 mixes; at the end one `Uw` turn lines the sides up. **Not yet tried on Boaz's cube.**
   - 5b **edge halves**, with the parity case: if two are left swapped, one `d'` turn changes the parity; it only disturbs pieces not yet done (low edge halves, centres in the lower rows).
   - 5c **the other centres** (side faces, white), last, so the parity turn can't spoil them.
   Search so far: no centre 3-cycle of 6 moves or fewer avoids `U`/`u` (so 5a uses 8-move commutators); the old draft's `XU` is blocked by the 16 tiles.

## Files

- `model.py`: sticker model, moves, long tiles, the solvers and the checks.
- `figures.py`: draws the pictures in `img/` (it empties `img/` first). Run `python3 figures.py`, then bump `?v=` on the pages. Step 4's pictures show the top from above with the side faces' top two rows folded out (`topfold`).
- `cheat-sheet.html`: the steps so far; passes `tools/cheat-sheet-fit.js`.
