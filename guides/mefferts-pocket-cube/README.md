# Meffert's Pocket Cube

Page: https://boaznahum.github.io/cubes-solutions/guides/mefferts-pocket-cube/

Justin Eplett's design, made by Meffert's. It looks like a 2x2 whose top-front-right cube is split into 8 small cubes. Inside it is a 3x3 with pieces glued into big blocks, turning about an off-centre core, so it changes shape. Boaz bought it in December 2026 and couldn't solve it.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page: the moves, Step 1 (shape: a flat layer of four big blocks, then the 5-case table), Steps 2-5 (logo, corner with edges, corner with centres, flip two edges), how it was checked, sources |
| `model.py` | The model and `CHECKS`. Takes about 2 minutes (it searches every position) |
| `figures.py` | Draws `img/hold.svg`, `img/case-1.svg` … `case-5.svg`, `img/cases-1.svg` … `cases-5.svg` and `cases-0.svg` (every Step 1 shape with its moves, one chart per case so a tapped chart is not too tall), `img/case-1-sub.svg` … `case-5-sub.svg` (sub-cases b-d: the case with its top half turned, with the moves; Boaz: "There are sub cases"), `img/case-0-sub.svg` (only the top turned), `img/step5-goal.svg` (the Step 5 goal), `img/step2-cases.svg` (Step 2: where the logo is, A front, B right, C top, with the moves; small cubes grey), `img/step4-cases.svg` (Step 4: the corner's yellow on the right / front / top, A, B, C, with the moves; edges grey), `img/step3-cases.svg` (Step 3: A, B, C = done, the match on each of the 3 edges, D = no match, Algorithm 1 twice and look again; no one-piece rule exists for the count: the model shows the matching edge and the count both vary), `img/step5-cases.svg` (Step 5: the only three puzzles A, B, C with their moves; Boaz could not use a rule in words, "No! I don't understand", and chose pictures to match), `img/step5-right.svg` (Step 5 case C, picture by picture through x, y, Algorithm 3, y' x'; Boaz's puzzle), `img/xy-turns.svg` (what x, y and x y do, with curved arrows; Boaz: "no one remembers what it is, draw it"), `img/flow.svg` (Steps 2-5 at a glance; pieces that don't matter in the step are grey, Steps 3-5 drawn close up on the small cubes; examples from `model.step_examples()`, one scramble followed to the end), `img/small-cubes.svg` (map of the small corner, edges and centres, in the opening section) and `img/icon.svg` from model states |
| `img/photo.png`, `img/photo-logo.png`, `img/photo-solved.png` (Boaz's puzzle solved with the page, 2026-12-17, in Step 5) | Boaz's photos (2026-12-17), background removed with rembg `isnet-general-use` |

## Source of the method

The Pocket Cube solution guide on Google Drive (file `pocket_guide.pdf`, https://drive.google.com/file/d/1vqq5RdvINSGIYV-MiNM83gZ6UtkP1eA-/view), an untitled Google Doc with no author named. It gives the five steps, the Step 1 table (Cases 1-5, left and right hand) and Algorithms 1-3. Its colours (yellow top, green front, blue right, logo and signature on top) are the ones used here. Ladislav Dubravsky's blog post (https://ladislavdubravsky.wordpress.com/2015/03/21/justin-pocket-cube-colored/) describes the puzzle as a bandaged 3x3. **Open:** who wrote the solution guide? Ask Boaz if he finds out, and credit them.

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
- Step 1: every shape with a flat layer of four big blocks is one of the drawn cases after a top turn (31 for Cases 1, 2, 4, 5; 8 for Case 3, which leads to Case 1) or the cube with only the top turned (3). The table reaches the cube in at most two cases. A flat layer is at most 6 turns from any shape.
- Steps 2-5, followed as the page words them (logo face rule, corner-with-edges goal, corner-with-centres goal, flipped-pair rule), solve all 108 cube-shape positions.

## Open items

- Step 1's first part (building the flat layer) is "intuitive" as in the solution guide. A simple rule (always make the outline more compact, or always add a block to the layer) does not work from every shape. If Boaz gets stuck there, a better guide is needed.
- The case pictures are drawn from the model; they may look different from the solution guide's top views.
- Boaz solved his puzzle with the page on 2026-12-17 (photo in Step 5). He needed help with Step 1 recognition and with Steps 2-5, which led to the picture-to-match layout.

## Pictures

- Every picture looks down at the front right corner: front = lower left, right = lower right, with "front" and "right" written under each one (Boaz asked for a convention, 2026-12-17). In the Step 1 cases the bottom layer of four big blocks is drawn darker. Boaz found a top-view chart (front at the bottom) confusing next to these, so every picture uses this one view (2026-12-17).
- Steps 2-5 are "find your picture": each shows the few states you can have (A, B, C…) with the moves under each, and the reader matches their puzzle. Only what the step looks at is in colour; the rest is grey. Boaz could not use rules in words ("No! I don't understand") and asked for this for every step (2026-12-17). Before that he asked for grey for pieces that don't matter, and goals that don't look solved.

## Writing

- Name the source by its name ("the Pocket Cube solution guide"), never "the PDF" (Boaz, 2026-12-17).
