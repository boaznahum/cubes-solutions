# Bandaged 5x5

Page: https://boaznahum.github.io/cubes-solutions/guides/bandaged-5x5/ (in progress: steps 1 to 4 (step 2 with one tile down) and 5a to 5d (5c without parity); the rest of step 2 and the 5c parity to come).

**Step 2 has its own session (Boaz, 2026-12-21):** its prompt is [`HANDOFF-step2.md`](HANDOFF-step2.md); his photo of the two-tiles-down case is in `tools/bandaged-5x5/photos/`.

**State (2026-12-21, handoff to a new session):** Boaz's cube has steps 1 to 4, 5a and 5b done (5a: "I finished !!!", which cases he used is not recorded; 5b: "Both works"). He is now at 5c: the 8 white edge halves, all on top in the 5b hold. Boaz approved the 5c approach ("Good start, later we will optimize, now without the parity, let me review guide"), then asked to stop and hand off. **Next:** write 5c on the page without the parity case (design below), draw its goal picture first, send a preview, wait for "publish". Then the parity fix, then 5d.

**Update 2026-12-21, later:** 5c without parity is on `main` (published at Boaz's word). **5d** (the last 28 centres) is on `main` too (published at Boaz's word); not tried on his cube yet. See "Step 5d recipe" below.

**Update 2026-12-21 (new session):** 5c without parity is written (`STEP5C`, `STEP5C_LAST`, `check_step5c`; page section `#step5c`; pictures `goal5c.svg`, `s5c-*.svg`) on branch `claude/admiring-knuth-gels4x`, **not on `main`**: a preview was sent to Boaz, waiting for "publish". The recipe (see "Step 5c recipe" below) replaces the edge-by-edge greedy idea.

On `main` now (commit 840250f, live): steps 1, 3, 4; step 2 with one tile down (six cases); step 5's plan, 5a (four cases plus the front-turn rule with `Fw`) and 5b (two cases, cube turned over). Every sequence is checked on the model (`python3 model.py` passes, `tools/guide-check.py` all OK).

Still to do, in order:
1. **5c** (white edges): on `main` without parity.
2. **5c parity**: two halves of the last edge swapped. Not designed.
3. **5d** (the other centres): on `main`, not tried on the cube yet.
4. Mark on the page which sequences Boaz has tried. **The status of every sequence is kept in [`SEQUENCES.md`](SEQUENCES.md)** (Boaz, 2026-12-21: a permanent table); update its row whenever he tries one. Step 2: two of the six worked, which two isn't recorded; he will review them all. 5a: done on his cube, which cases not recorded. 5b: both tried. Step 2 two tiles down (`Dw2 l Dw l`): tried 2026-12-21, cube messed up (maybe a slip), not confirmed.
5. Step 2 with two or more tiles down; a tile flat on yellow (Boaz: "I have some idea, not now").
6. Step 4's pictures redrawn as front-right cube views with arrows, no back-face moves.
7. The cheat sheet, only after Boaz says the guide is finished. It has steps 1 to 4 and 5a (four cases and the front-turn rule written `F'`…`F`, unmerged, also correct); it will need 5b, 5c, 5d, the merged `Fw` forms and the other changes above.

How Boaz works (keep to it): short answers, lead with the moves; fewest cases to remember (a set-up turn plus a known case, `f F` written `Fw`); source piece brought to the front, no back-face moves; draw the goal first; never guess a case without a photo; preview before `main`; mark what he has tried.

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
2. **The 8 edge-half + X-centre long tiles up** next to yellow, on any face. Boaz did it on his cube with moves found for each position (`r Dw r' Dw' r'` and its mirror `l' Dw' l Dw l`, `R d2 R'`, `Dw Lw' f Lw`, `Rw' Fw' r2 Fw Rw`, `Dw R' b2 R`). He liked `R' b2 R` (face, inner half turn, face back). On the page: **one tile down** (`STEP2`), six cases. Hold the empty place in front; turn `Dw` until the tile is on the front where its case shows. Boaz's rules: the tile always on the front (or, flat on white, its yellow end in the front's bottom row), no back-face moves, and the pictures show only the cube from the front and right (front = left half, marked "front"), no bottom square. Place right of centre: standing in the front's bottom left `r Dw2 r' Dw2 r'`, across row 4 of the front `Dw F d' F'`, flat under it `Fw d Fw'`. Place left of centre: standing in the front's bottom right `l' Dw2 l Dw2 l`, across row 4 of the front `Dw' F' d F`, flat under it `Fw' d' Fw`. The model checks all 96 positions (4 empty places × 6 cases × 4 `Dw`). No short move only stands a down tile upright, so each place gets its own move instead. **Two tiles down (Boaz's cube, 2026-12-21, from his photo; on the page):** the empty place front-left, one tile standing in the front's bottom two rows right of centre, the other flat on white across the left edge, second row from the front edge. The flat tile blocks `l`, so `l' Dw2 l Dw2 l` can't be done. Each tile blocks the other's one-tile case: the flat tile blocks `l`, the standing tile blocks `D` and `d`. No short move only unblocks (no single turn moves the flat tile without moving the standing one or the top; a search found no unblock-only set-up within 3 turns that keeps the standing tile in place, nor an unblock + case + undo within 2). `Dw2 l Dw l` (`STEP2_TWO`) is the fewest turns that leave at most one tile down (4; the only other is `Dw2 l D l`): `Dw2` unblocks (both tiles to the back, the flat tile out of `l`'s way), `l Dw l` brings both tiles up. If the other empty place was not the back's right one, the tile from there ends standing on the front, left of centre; then the one-tile rule. Boaz asked (2026-12-21) whether it could be reduced to two tiles that don't block; the page now explains it as unblock + bring up. Checked for all 4 faces the other empty place can be on (`STEP2_TWO_MAKE`, `check_step2_two`). Boaz's idea: reduce to one tile, or a move that stops one tile blocking the other. **Not confirmed:** Boaz tried it on 2026-12-21 and his cube came out messed up, maybe a slip; the page says "Not confirmed on the real puzzle" (no warning, at his request). He then asked to plan step 2 from scratch, starting from an idea of his. Not covered yet: other two-down cases, three or more down, and a tile flat on yellow (no solution within 6 moves). Record every new case Boaz meets here and on the page. **Tried on Boaz's cube:** two of the six worked (he doesn't remember which); he will review them all, so treat each as not yet confirmed.
3. **Finish the 3x3**: the beginner guide's steps 3 to 6, cube turned over, every letter two-layer (`STEP3`). The long tiles sit inside the yellow layer's corner chunks, so they stay up. On the page; done by Boaz on his cube.
4. **Long tiles home** by swaps (`STEP4`). A tile left of centre (seen straight on, yellow on top) stays left of centre on any face, so the 8 tiles are two sets of 4. Four swaps, found by a search for the shortest moves that keep the 3x3: `F2 r2 F2` / `F2 l2 F2` (front and back), `F' Uw F' r2 F Uw' F` / `F Uw' F l2 F' Uw F'` (front and the left / right face). Each is "set up, inner half turn, undo": the inner layers hold no 3x3 piece, so the 3x3 stays solved. Nothing shorter than 7 moves swaps tiles on neighbouring faces, even with only the yellow layer kept (so doing step 4 before step 3 is no easier). The model checks all 576 orders. **Done on Boaz's cube** (2026-12-20). Its pictures (seen from above, side rows folded out) are to be redrawn as front-right cube views with arrows, with no back-face moves (the front-and-back swaps use a back tile: look for set-ups that bring it to a face he sees).
5. **Small pieces**: 12 free edge halves (the low halves of the 4 upright edges, both halves of the 4 bottom edges), 16 X-centres and 20 T-centres (4 + 4 inside yellow, 4 + 4 on white, the rest in rows 3 and 4 of the side faces). Once all tiles are home only `U` and `u` alone are blocked. Plan, being checked on the model:
   - 5a **yellow centres** (Boaz's choice to start): the 8 inside the yellow face. A yellow centre already on top is done (same-colour centres look alike), so every source is on white or a side face. **On the page** (`STEP5A`): seven 8-move sequences, each a 3-cycle of X- or T-centres found by a search for commutators that avoid `U` and `u`. The source is always brought to the front (Boaz: "bringing source to front is ok, to save long algs from back"), or on white next to the front; the target is a fixed top spot, made non-yellow by turning `Uw` first. Four cases to remember (Boaz, 2026-12-20: "rotating F brings you to the previous case… less to memorize"): X-centre front row 4 right `D' r D f' D' r' D f`, on white front-left `f2 Dw' r Dw f2 Dw' r' Dw`; T-centre front row 4 middle `D M' D' f D M D' f'`, on white front `D2 Lw2 f2 Lw2 D2 Lw2 f2 Lw2`. Elsewhere on the front, turn the front to a case's spot, do the case, turn it back: the case's `f` turned the same way as the front, so its last `f` and the turn back join into one `Fw` (Boaz: "f F is Fw"): X row 4 left `F' D' r D f' D' r' D Fw`, T row 3 right `F D M' D' f D M D' Fw'`, left `F' D M' D' f' D M D' Fw` (the T case works with `f` either way). They replaced three separate sequences. The cheat sheet still writes them as `F'`…`F` (unmerged, also correct): Boaz asked to leave the sheet until the guide is finished. No single turn sets up the white cases as front ones. The model checks each moves only its 3 pieces, never blocked, after any `Uw` turn, and that the recipe solves the yellow face on 60 mixes; at the end one `Uw` turn lines the sides up. **Not yet tried on Boaz's cube.**
   - 5b **the side edges** (`STEP5B`), on the page. Boaz: "we are human, put yellow on the bottom" and "start with the side edges, only four of them and only two cases". The cube is held turned over (`z2`: yellow at the bottom, blue still in front), so the free half of each side edge is its upper half and the white layer is the store, as in the 3x3 beginner's middle layer. A top half with no white is lined up with its centre (`U`, then a whole-cube turn to bring it in front); its top colour says right or left. Right `U' f U F' U' f' U F`, left `U f' U' F U f U' F'` (mirror images, 3-cycles of edge halves found in a commutator search). The model checks the recipe on 60 mixes. **Both tried on Boaz's cube: "Both works".** (An earlier try broke a corner; the model shows no corner moves, so a move slipped.)
   - 5c **the white edges** (8 halves, on top in the 5b hold), with the parity case: two halves left swapped. Designed on the model, not on the page yet: see "Step 5c design" below.
   - 5d **the other centres** (side faces, white), last.
   Search so far: no centre 3-cycle of 6 moves or fewer avoids `U`/`u` (so 5a uses 8-move commutators); the old draft's `XU` is blocked by the 16 tiles.

## Step 5c design (2026-12-21, model only, not on the page)

Hold as in 5b (`HOLD5B = "z2"`): yellow at the bottom, blue in front, white on top. In this hold `D` and `d` are blocked; `U`, `u`, `r`, `l`, `f` turn. Only the 8 white edge halves are left (centres don't matter until 5d). Slot names, top layer seen from the front-right: F-right, F-left (front edge), R-front, R-back (right edge), B-right, B-left (back edge), L-front, L-back (left edge).

**Boaz's approach** ("filling edges: find the one of two targets on the edge and bring them, not too many cases"): fill the front edge's two halves, then turn `U` to bring the next unfilled edge to the front, and so on.

**What the model found:**
- 12 top-only 8-move 3-cycles (commutators). Each moves exactly 3 white edge halves and nothing else (no centre, no side half, no tile), and is never blocked after any `U` turn: `F R' F' l F R F' l'`, `F R' F' r' F R F' r`, `F' L F l F' L' F l'`, `F' L F r' F' L' F r`, `L F' L' f' L F L' f`, `R' F R f R' F' R f'`, `f R' F R f' R' F' R`, `f' L F' L' f L F L'`, `l F R' F' l' F R F'`, `l F' L F l' F' L' F`, `r' F R' F' r F R F'`, `r' F' L F r F' L' F`.
- Each always touches 3 **different** edges, so bringing a half into the front edge also moves a third half: it must land in an edge not yet filled.
- **Into F-right** (checked 2026-12-21; F-left by the mirror images):
  - from R-front: `F R' F' r' F R F' r` (also F-right → B-right, B-right → R-front)
  - from B-right: `r' F R' F' r F R F'` (also F-right → R-front, R-front → B-right)
  - from L-front: `R' F R f R' F' R f'` (also F-right → R-front, R-front → L-front)
  - from L-back: `F' L F r' F' L' F r` (also F-right → B-right, B-right → L-back)
  - from R-back: `U f R' F R f' R' F' R U'` (also F-right → B-right, B-right → R-back)
  - not from F-left or B-left in one sequence.
- **Last two edges:** no 8-move 3-cycle stays inside two edges. Two sequences back to back (16 moves) do: e.g. `L F' L' f' L F L' f` then `R' F R f R' F' R f'` gives F-left → F-right → R-front → F-left. There are 32 such 16-move 3-cycles.
- So about 4 cases (each with a mirror), plus one combination for the last two edges, plus the parity fix. Boaz: "Good start, later we will optimize".
- **Parity** (left for later, Boaz: "now without the parity"): at the end, the last edge's two halves swapped. A `u` turn (in this hold) is an odd swap but moves the solved side halves; one idea is `u`, then redo 5b, then redo 5c. Not designed.
- Greedy simulations of a recipe with small case sets converged badly (the "kick a wrong half out" rule was poor); the recipe still needs to be written and checked on mixes in `model.py` (`STEP5C`, `check_step5c`), like `check_step5b`.
- **Model tip:** identify a piece by `frozenset(st[i] for i in M.PIECE_ST[p])`; comparing a single sticker slot gave wrong answers. Don't name a helper `colour_at` (it exists at line 165).

## Step 5c recipe (2026-12-21, on the branch, preview sent)

Every 3-cycle of white edge halves of 8 moves is `[insert, slice]`, with the two halves on one slice (opposite edges) and a third in a neighbouring edge. So:
- **Part 1, front and back edges.** Halves come from the left and right edges. Four sequences (two and their mirrors), none touching the back edge: `A = R' F R f R' F' R f'` (left-front half to front-right), `B = L F' L' b L F L' b'` (right-back half to front-right), mirrors `L F' L' f' L F L' f`, `R' F R b' R' F' R b` (to front-left). **Each sequence is a 3-cycle (arrows on every picture): white on top → forwards; white on the side → backwards** (= twice, half the moves; Boaz, 2026-12-21: show the pattern, like `f F` → `Fw`). Back edge: turn `y2`. A wrong half stuck in the front or back edge: push it out with `A` or its mirror.
- **Part 2, left and right edges.** `y` so they are front and back. Good half at the back right: `r' U' r`, `A` (forwards or backwards, same white rule), `r' U r`; at the back left: `l U l'`, mirror of `A`, `l U' l`. All 4 wrong: any of them once.
- The model checks every sequence moves only its 3 halves after any `U` turn, the white rule, and the recipe on all 40320 arrangements (even ones solved, at most 8 cases; odd ones end with two halves swapped = parity), and replays it on the real model on 60 mixes.
- Not done: parity fix; cheat sheet (later).

## Step 5d recipe (2026-12-21, on `main`)

Same hold. The white top is the store: each case drops a top centre into one front spot and sends the front's wrong piece up. White comes out solved by itself (same-colour centres look alike). No parity.
- One shape: `U`, `f`, the row's layer, `f'`, `U'`, `f`, layer back, `f'`. Row 2 uses `u`, row 3 uses `E`; the middle T of row 2 uses `S` in place of `f`. Right-side cases are mirrors.
- X row 2 left `U f u' f' U' f u f'` (source U top-left of the front row of the top, `U42`), right `U' f' u f U f' u' f`; T row 2 middle `U S u' S' U' S u S'` (from `U32`); T row 3 left `U f E f' U' f E' f'` (from `U43`), right `U' f' E' f U f' E f`.
- Recipe: per face, for each wrong front spot, `U` until a top centre of the right colour and kind sits at the case's source spot, do the case; none on top → lift one from an unfinished face (`y`, a case, `y'`); then `y` to the next face. Last, `U` until the top layer lines up (the `U` turns used to place sources are not undone).
- The model checks each case moves only its 3 pieces after any `U`, never blocked, and the recipe on 60 mixes (8 to 21 cases).

## Files

- `model.py`: sticker model, moves, long tiles, the solvers and the checks.
- `figures.py`: draws the pictures in `img/` (it empties `img/` first). Run `python3 figures.py`, then bump `?v=` on the pages. Step 4's pictures show the top from above with the side faces' top two rows folded out (`topfold`).
- `cheat-sheet.html`: the steps so far; passes `tools/cheat-sheet-fit.js`.
