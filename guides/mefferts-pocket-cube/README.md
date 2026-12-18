# Meffert's Pocket Cube

Page: https://boaznahum.github.io/cubes-solutions/guides/mefferts-pocket-cube/

Justin Eplett's design, made by Meffert's. It looks like a 2x2 whose top-front-right cube is split into 8 small cubes. Inside it is a 3x3 with pieces glued into big blocks, turning about an off-centre core, so it changes shape. Boaz bought it in December 2026 and couldn't solve it.

## Files

| File | What it is |
| --- | --- |
| `cheat-sheet.html` | One printable A4 page: every step with its pictures and algorithms, linked from the page |
| `index.html` | The page: the moves, Step 1 (shape: a flat layer of four big blocks, then the 5-case table), Steps 2-5 (logo, corner with edges, corner with centres, flip two edges), how it was checked, sources |
| `model.py` | The model and `CHECKS`. Takes about 2 minutes (it searches every position) |
| `figures.py` | Draws, from model states: `img/hold.svg`; `img/step1-cases.svg` (Step 1: the 11 shapes A-K with their moves, flat layer dark, small cubes grey; the top-turned versions, the old sub-cases, are not drawn: the reader turns the top until it matches, Boaz asked for Step 1 to work like Steps 2-5); `img/step2-cases.svg` (where the logo is: A front, B right, C top); `img/step3-cases.svg` (A, B, C = done, the match on each of the 3 edges; D = no match, Algorithm 1 twice and look again; there is no one-piece rule for the count: the model shows the matching edge and the count both vary); `img/step4-cases.svg` (where the corner's yellow is: right, front, top); `img/step5-cases.svg` (the only three Step 5 puzzles A, B, C); `img/step5-goal.svg`; `img/step5-right.svg` (Step 5 case C, picture by picture through x, y, Algorithm 3, y' x'; Boaz's puzzle); `img/xy-turns.svg` (what x, y and x y do); `img/flow.svg` (Steps 2-5 at a glance, one scramble from `model.step_examples()`); `img/small-cubes.svg` (map of the small corner, edges and centres); `img/cheat-step1.svg` (the Step 1 cases A-K in two wide rows, for the cheat sheet); `img/icon.svg` |
| `img/photo.png`, `img/photo-logo.png`, `img/photo-solved.png` (Boaz's puzzle solved with the page, 2026-12-17, in Step 5) | Boaz's photos (2026-12-17), background removed with rembg `isnet-general-use` |

## Source of the method

The Pocket Cube solution guide on Google Drive (file `pocket_guide.pdf`, https://drive.google.com/file/d/1vqq5RdvINSGIYV-MiNM83gZ6UtkP1eA-/view), an untitled Google Doc with no author named. It gives the five steps, the Step 1 table (Cases 1-5, left and right hand) and Algorithms 1-3. Its colours (yellow top, green front, blue right, logo and signature on top) are the ones used here. Ladislav Dubravsky's blog post (https://ladislavdubravsky.wordpress.com/2015/03/21/justin-pocket-cube-colored/) describes the puzzle as a bandaged 3x3. Its author is unknown: Boaz doesn't know either (2026-12-17). The page credits the guide by name and says the author is not named; add the author if one turns up.

## The model

- 3x3x3 slots (x right, y up, z front), the core at (0,0,0). The pocket (small cubes) is the slots with all coordinates 0 or 1; the -1 layers are twice as thick. Cubies with -1 in the same coordinates are glued into one big 2x2x2 block.
- Every turn rotates layers about an axis through the core. A turn is allowed only if no block straddles its cut. The two cuts per axis are at ±0.5 from the core.
- Notation as in the solution guide: `R` turns everything right of the cube's middle cut. The model keeps the cube's centre (`State.centre`); `x`, `y`, `z` move it. In Step 1 the middle cuts are the cuts of the flat bottom layer (`bottom_layer_frames`).
- Visual state: the slot sets of the big blocks (they look alike), the small cubes' stickers, and the logo and signature.

Findings: 41,760 positions with identical purple blocks, 1,160 shapes, 36 colourings per shape. With the logo and signature: 125,280 positions, 108 in cube shape.

## Assumptions

- The mechanism is a plain 3x3 whose turns all go through the core (Dubravsky's description; it matches the photos' offsets).
- Small cubes have stickers only on the faces that are outside when solved.
- Solved: logo on top, diagonal to the small cubes; signature on top, next to them (left of them with the small cubes at the top front right). Matches the solution guide and the shop photos.

## Checks (`python3 model.py`)

- Algorithms 1, 2, 3 do what the page says: Algorithm 1 swaps the big blocks diagonal to the pocket on the front and top; twice, it turns only the small corner clockwise; Algorithm 2 turns the corner and cycles the three small edges; Algorithm 3 flips the two front small edges.
- Step 1: every shape with a flat layer of four big blocks is one of the drawn cases after a top turn (31 for Cases 1, 2, 4, 5; 8 for Case 3, which leads to Case 1) or the cube with only the top turned (3). The table reaches the cube in at most two cases. A flat layer is at most 6 turns from any shape. Step 1a tips: 236 of the 388 shapes have only one cut that can turn.
- Steps 2-5, followed as the page words them (logo face rule, corner-with-edges goal, corner-with-centres goal, flipped-pair rule), solve all 108 cube-shape positions.

## Open items

- Step 1's first part (building the flat layer) is "intuitive" as in the solution guide. The page gives three tips, not a method. Boaz asked for stages with a few pictures each (2026-12-17); none were found. With the model: 345 of the 388 shapes (up to holding) have no flat layer, 1 to 6 turns away. 236 of the 388 shapes have only one cut that can turn (checked). Three blocks in an L can still be 5 or 6 turns from a flat layer. Greedy rules on what you can see (blocks side by side, Ls, number of cuts that turn, blocks on the cube's grid) work from at most 270 of the 345 shapes; "try all four stops, then switch cut, never back" with the best tie-break reaches a flat layer from 91 of 96 groups of shapes, in up to 20 changes of cut.
- The case pictures are drawn from the model; they may look different from the solution guide's top views.
- Boaz solved his puzzle with the page on 2026-12-17 (photo in Step 5). He needed help with Step 1 recognition and with Steps 2-5, which led to the picture-to-match layout.

## Pictures

- Every picture looks down at the front right corner: front = lower left, right = lower right, with "front" and "right" written under each one (Boaz asked for a convention, 2026-12-17). In the Step 1 cases the bottom layer of four big blocks is drawn darker. Boaz found a top-view chart (front at the bottom) confusing next to these, so every picture uses this one view (2026-12-17).
- Steps 2-5 are "find your picture": each shows the few states you can have (A, B, C…) with the moves under each, and the reader matches their puzzle. Only what the step looks at is in colour; the rest is grey. Boaz could not use rules in words ("No! I don't understand") and asked for this for every step (2026-12-17). Before that he asked for grey for pieces that don't matter, and goals that don't look solved.

## Writing

- Name the source by its name ("the Pocket Cube solution guide"), never "the PDF" (Boaz, 2026-12-17).
