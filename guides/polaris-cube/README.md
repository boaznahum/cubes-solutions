# Polaris Cube

Page: https://boaznahum.github.io/cubes-solutions/guides/polaris-cube/

A Skewb mod with 4-pointed star centres and corners that also turn on their own. Sold as the MoYu Polaris Cube or MeiLong Polaris (Boaz's came from AliExpress as "MY Polaris"). Some listings call it a 3x3; it isn't one.

**New session? Read "Where we are" first.** It is the working state as of 2026-12-04.

## Where we are (2026-12-04)

Boaz's solving order: corners (he can do them), then **stars** (the current work), then leaves.

1. **The model is confirmed on the puzzle.** Boaz's own star algorithm gives the same result in `model.py` as on his puzzle: stars, corners and every triangle read from his photos (24 of 24 after the first run, 15 of 15 after the second). The check is `tools/polaris-cube/leaves_check.py`.
2. **Boaz's star algorithm** (a 3-cycle of stars, corners stay):
   - Hold the face that needs its star on top, and the star you want at the back.
   - **Right down, Left down, Right up, Left up.**
   - Turn the whole cube half way round, keeping the top on top.
   - The same 4 again: **Right down, Left down, Right up, Left up.**
   - Result: back star → top, top star → front, front star → back.
   - In the model: `URF' ULF URF ULF' ULB' URB ULB URB'`. It is in `CHECKS`.
3. **The direction of the half twist matters for the leaves.** Each corner can go into the turning position by a half twist either way. For stars and corners it makes no difference. For leaves it does: in Boaz's second run three corners (the ones on the green side) were twisted the other way, and the leaves ended in different places than with all corners twisted the same way. The model covers this as one extra twist of that corner before the turns and one back after. This has to be pinned down for the leaves step.
4. The earlier sequences from the model (`TR BL TR TL BL' TL' TR' BL'` and the other one below) failed on the puzzle when Boaz did them from my instructions. The model itself is now confirmed, so the fault was in how I described the turns. Use Boaz's move names from now on.
5. **The stars step is on the page**: the four moves, the algorithm, a demo on a solved cube with Boaz's photos, and a way to solve all six stars. Boaz's point for the page: a real solve starts from a scramble, but the algorithm is shown from a solved cube because that is far easier to follow.
6. The way to solve all six stars (page, "Solving all six stars") is mine, built on his algorithm. `model.py` tries it on all 360 star arrangements: it always works, in at most 6 runs. Boaz has not tried it by hand yet.
7. **Next steps:** Boaz reads the stars step and says what to change. Then the leaves (Step 3), and the corners (Step 1) if he wants it written.

### Leaves (Step 3): started 2026-12-04, nothing confirmed yet

Boaz said to go on to the leaves; he will review the stars step at the end. From the model only, not tried on the puzzle:

- **A 4-move leaf 3-cycle:** a turn, a twist of one corner on the half that did not turn, the turn back, the twist back. Example: `URF' dlf URF dlf'` = Right down, twist the bottom-left corner of the front star one click clockwise (alone, with its 3 leaves), Right up, twist it back. In the model exactly 3 leaves change places; corners and stars stay.
- The twisted corner must be on the far half and touch one of the 3 stars that turn (for the Right corner: bottom-left of the front star, `DLF`; also `ULB`, `DRB`).
- The 24 leaves are in two separate sets of 12. A leaf never leaves its set.
- Leaf arrangements are always even, so 3-cycles are enough.
- Asked Boaz: does he have a leaves method from the video? If yes, do it like the stars (photos of start and result, then his moves). If not, try the 4 moves above on a solved cube and send photos.
- For any leaves test the half-twist direction matters. Ask him to twist all 8 corners the same way, or work it out from the photos as `tools/polaris-cube/leaves_check.py` does.

### Boaz's move names

Hold a star facing you, in the turning position. Only two corners are used:

| Name | Corner | Move | Stars | Model |
| --- | --- | --- | --- | --- |
| **Right down** | top-right corner of the front star | anticlockwise | top → front, front → right side, right side → top | `URF'` |
| **Right up** | the same corner | clockwise | the reverse | `URF` |
| **Left down** | top-left corner of the front star | clockwise | top → front, front → left side, left side → top | `ULF` |
| **Left up** | the same corner | anticlockwise | the reverse | `ULF'` |

Clockwise is as you look at that corner from outside.

### The two runs of Boaz's algorithm

Photos are in [`tools/polaris-cube/photos/`](../../tools/polaris-cube/photos/).

- **Start** (`start-*.jpg`): the solved puzzle, in cube shape and in the turning position. In the turning position each star's 4 corners all show the star's colour. There is no photo of the green star.
- **Run 1**, from solved, held orange on top and yellow in front (`result-*.jpg`): the white star goes to the orange face, orange to yellow, yellow to white. Blue, green and red stay. All corners in place. 12 leaves move (each of the 3 stars takes its 4 leaves).
- **Run 2**, from that result, held orange on top and white in front (`run2-*.jpg`): all 6 stars are home again. The leaves are more mixed than after run 1, because of the twist direction (point 3 above).

### Colours on Boaz's puzzle

White opposite yellow, red opposite orange, blue opposite green. With white facing you and red on top, green is on the right.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page. So far: the puzzle, how it turns, the plan, and Step 2 (the stars) |
| `model.py` | The puzzle model in the turning position: turns (`URF`), twists (`urf`), corners, stars and leaves. Checks the page's four moves, Boaz's star algorithm (`CHECKS`), and the stars method on all 360 arrangements |
| `figures.py` | Draws `img/icon.svg`, `img/face.svg` (one solved face), `img/moves.svg` (the four moves), `img/cycle.svg` (one run of the algorithm, seen from the front) and `img/corners.jpg` (Boaz's photo with the Left and Right corners ringed; needs Pillow) |
| `img/photo.jpg` | Boaz's puzzle, one solved face (yellow) |
| `img/demo-*.jpg` | Boaz's photos for the demo on a solved cube: before, and two views after. Copies of photos in `tools/polaris-cube/photos/` |
| `../../tools/polaris-cube/` | Search and drawing scripts from the working sessions (see its README) |

## Pieces (from Boaz's photo of one solved face)

Per face: 1 star centre, 4 corner pieces, 8 triangles (two next to each corner, not mirror images: a pinwheel).

## Checked by Boaz on his puzzle

- A turn goes around a corner and moves 3 stars (not 1, as on a 3x3).
- Pieces: 8 corners, 6 stars, 24 leaves. Each corner has 3 leaves around it. A leaf shows 2 colours (on the cube, the 8 triangles on a face are leaf faces: 24 × 2 = 48 = 6 × 8).
- From the solved cube nothing turns. First you twist all 8 corners half a click; a corner twists with its 3 leaves. Only then are the axes lined up for turns. At the end you twist them back half a click.
- In the turning position a corner also twists on its own with its 3 leaves: 3 clicks bring it back.
- In a turn (corner pointing at you): that corner spins in place with its 3 leaves; the 3 corners around it move round the axis, each with 2 of its 3 leaves (the third leaf stays); 3 stars turn, each with the 4 leaves in its gaps.
- One click = one turn (120°). After one click the puzzle is lined up again and the other axes can turn. 3 clicks bring it back to where it started (a 3x3 face takes 4).
- The corners sit between the star's arms, never at the tips.
- Solving the corners is easy for him: place 4 and the other 4 fall into place too.

## Notation

### Model notation (`model.py`)

- Turn: the corner's name in capitals, e.g. `URF`. That half of the puzzle (the corner, its 3 neighbours, 3 stars) turns one click clockwise, seen from outside that corner.
- Twist: the corner's name in small letters, e.g. `urf`. That corner alone turns one click with its 3 leaves.
- `'` goes the other way.

### Older hand notation (TL, TR, BL, BR)

Used before Boaz gave his own move names (above). Kept because the sequences below are written in it.

Hold one star facing you. Its 4 corners are **TL, TR, BL, BR** (top-left and so on). They are places, not pieces: after a turn, TR is the top-right corner of whichever star is in front now. Don't turn the whole puzzle between turns.

- `TR` = point that corner at you and turn the half nearest you one click clockwise, as you look at the corner. `TR'` = anticlockwise.
- In the model: TL = `ULF`, TR = `URF`, BL = `DLF`, BR = `DRF`.

| Corner | Clockwise sends the front star | Anticlockwise sends it |
| --- | --- | --- |
| TR | up | right |
| TL | left | up |
| BL | down | left |
| BR | right | down |

Boaz found arrow notation (TR↑) confusing. Use clockwise and `'`.

## Other star sequences from the model (not confirmed on the puzzle)

With the corners solved, the stars can only be in even arrangements (360 of them). Swapping just two stars is impossible; the smallest changes are a 3-cycle or two swaps.

| Sequence | What the model says | On the puzzle |
| --- | --- | --- |
| `TR BL TR TL BL' TL' TR' BL'` | front ↔ top and left ↔ right; corners unchanged | Tried twice, **did not work** (photos `failed-alg-*.jpg`) |
| `BL TL BR' TR' BL TL BR' TR'` | top → front, front → down, down → top; corners unchanged | Not tried |

Where the model puts each star after each turn of the first one (start: white on top, orange in front; "left star" means the star that started on the left):

| Turn | Front | Top | Down | Left | Right |
| --- | --- | --- | --- | --- | --- |
| 1 `TR` | right star | orange | down star | left star | white |
| 2 `BL` | left star | orange | right star | down star | white |
| 3 `TR` | white | left star | right star | down star | orange |
| 4 `TL` | left star | down star | right star | white | orange |
| 5 `BL'` | right star | down star | white | left star | orange |
| 6 `TL'` | left star | right star | white | down star | orange |
| 7 `TR'` | right star | orange | white | down star | left star |
| 8 `BL'` | white | orange | down star | right star | left star |

The back star never moves. Each turn moves 4 corners, so the puzzle looks scrambled until the last turn.

A Skewb "centre swap combo" from a beginner guide: in the model its U↔F + D↔B version leaves all 8 corners twisted. Not usable as written.

## Assumptions (not yet checked on the puzzle)

- The model's start is the solved cube with every corner twisted half a click **anticlockwise**. With that, the leaf in a star's gap at a corner shows the star's colour and the colour of the next face clockwise round that corner. Run 1 fits this on all 24 triangles read. It is a reading of photos, not yet checked with Boaz by hand.
- A corner twisted the other way is the same as one twist more on that corner, so the model still covers it (seen in run 2).
- `img/face.svg` was drawn before we understood the leaves; check it against the photo.

## Working with Boaz on this puzzle

- One step and one question at a time.
- He wants pictures. Draw on his own photo when you can (ring the corner, arrow for the direction).
- In drawings the corners go between the star's arms.
- Draw the puzzle as he sees it while holding it: front star facing him, top above. A side view confused him.
- Show every move in the pictures, not just half of them (he asked for the up moves too).
- Don't swap one algorithm for another mid-way. If you must, say so first.
- After each turn, say what he should see, so a wrong turn shows at once.

## Credits

- Boaz learned the method from this video: https://youtu.be/-k71Fdnp2j4. It explains the steps but gives no written algorithm. Boaz asked for it to be credited. It is in the page's Credits section; keep it there as the page grows.

## Open items


- Boaz to read the stars step on the page and try "Solving all six stars" by hand.
- Leaves: not started. The twist direction matters there. Boaz twists each corner whichever way is easier, which is fine for the stars but will need a rule for the leaves.
- Corners (Step 1): the page only says "as on a Skewb". Boaz finds it easy; write it if he wants.
- Videos: the AliExpress video (46 s) showed only a scramble and part of a solve. Two YouTube videos Boaz found could not be read from the session (YouTube blocks it).
- Fix or replace `img/face.svg`.
- Write the steps on the page.
