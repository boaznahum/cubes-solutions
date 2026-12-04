# Polaris Cube

Page: https://boaznahum.github.io/cubes-solutions/guides/polaris-cube/

A Skewb mod with 4-pointed star centres and corners that also turn on their own. Sold as the MoYu Polaris Cube or MeiLong Polaris (Boaz's came from AliExpress as "MY Polaris"). Some listings call it a 3x3; it isn't one.

**New session? Read "Where we are" first.** It is the working state as of 2026-12-04.

## Where we are (2026-12-04)

Boaz's solving order: corners (he can do them), then **stars** (the current work), then leaves.

1. The model (`model.py`) matches everything Boaz described about one turn and one twist. Two separate programs agree on what the star algorithms below do.
2. **But the model's star algorithm did not work on the real puzzle.** Boaz did `TR BL TR TL BL' TL' TR' BL'` twice. After 8 turns the corners were not back. We don't know yet if the cause is the model, my turn instructions, or the hands. Do not publish any star algorithm until one is confirmed on the puzzle.
3. **Boaz has his own algorithm that works.** It turns around two corners only. He has not sent it yet. He sent photos of the start and of the result (below).
4. **Next step:** get his algorithm (which two corners, the order, the directions), with before and after photos. Agree on the notation with him. Run it on the model and compare with his result, leaves included. If the model agrees, the notation is settled and the algorithm goes into `CHECKS` and onto the page. If it doesn't, the model or the notation is wrong, and his algorithm is the test to fix it with.

### Boaz's algorithm: start and result

His photos are in [`tools/polaris-cube/photos/`](../../tools/polaris-cube/photos/).

Start (`start-*.jpg`): the solved puzzle, in cube shape and in the turning position (all 8 corners twisted half a click). In the turning position each star's 4 corners all show the star's colour. There is no photo of the green star.

Result, twisted back to cube shape (`result-*.jpg`):

| Star | Now sits on the face with these corners |
| --- | --- |
| White | orange |
| Orange | yellow |
| Yellow | white |

- Blue, green and red stars stay home. All corners are in place.
- Held with orange in front, white at the bottom, yellow on top: the front star goes up, the top star goes down, the bottom star comes to the front.
- Some leaves moved. Read from the photos, not fully mapped: two green triangles on the orange face, one green on the white face, a blue and an orange triangle on the green face, a green and a red triangle on the blue face.

### Colours on Boaz's puzzle

White opposite yellow, red opposite orange, blue opposite green. With white facing you and red on top, green is on the right.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page. So far: the puzzle, its pieces, what's known. No sequences yet |
| `model.py` | The puzzle model in the turning position: turns (`URF`), twists (`urf`), corners, stars and leaves. `CHECKS` is empty because the page has no sequences yet |
| `figures.py` | Draws `img/icon.svg` and `img/face.svg` (one solved face, labelled) |
| `img/photo.jpg` | Boaz's puzzle, one solved face (yellow) |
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

### Hand notation (agreed with Boaz, may change when we see his algorithm)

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

## Star algorithms from the model (not confirmed on the puzzle)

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

- The model's turns for stars and corners are plain Skewb turns in the turning position. The failed algorithm above puts this, or the hand notation, in doubt.
- The half twist goes the same way on every corner. If one goes the other way, that's the same as one twist more on that corner, so the model still covers it.
- `img/face.svg` was drawn before we understood the leaves; check it against the photo.

## Working with Boaz on this puzzle

- One step and one question at a time.
- He wants pictures. Draw on his own photo when you can (ring the corner, arrow for the direction).
- In drawings the corners go between the star's arms.
- Don't swap one algorithm for another mid-way. If you must, say so first.
- After each turn, say what he should see, so a wrong turn shows at once.

## Credits

- Boaz learned the method from this video: https://youtu.be/-k71Fdnp2j4. It explains the steps but gives no written algorithm. **When the solution is on the page, credit this video there** (Boaz asked for this).

## Open items

- Credit the video on the page once the steps are written (see Credits).

- Get Boaz's two-corner algorithm and test the model with it (see "Where we are").
- Find out why `TR BL TR TL BL' TL' TR' BL'` failed on the puzzle.
- Leaves: not started.
- Videos: the AliExpress video (46 s) showed only a scramble and part of a solve. Two YouTube videos Boaz found could not be read from the session (YouTube blocks it).
- Fix or replace `img/face.svg`.
- Write the steps on the page.
