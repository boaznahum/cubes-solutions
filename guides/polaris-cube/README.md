# Polaris Cube

Page: https://boaznahum.github.io/cubes-solutions/guides/polaris-cube/

A Skewb mod with 4-pointed star centres and corners that also turn on their own. Sold as the MoYu Polaris Cube or MeiLong Polaris (Boaz's came from AliExpress as "MY Polaris"). Some listings call it a 3x3; it isn't one.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page. So far: the puzzle, its pieces, what's known. No sequences yet |
| `model.py` | The puzzle model. So far only the Skewb turns; `CHECKS` is empty because the page has no sequences |
| `figures.py` | Draws `img/icon.svg` and `img/face.svg` (one solved face, labelled) |
| `img/photo.jpg` | Boaz's puzzle, one solved face (yellow) |

## Pieces (from Boaz's photo of one solved face)

Per face: 1 star centre, 4 corner pieces, 8 triangles (two next to each corner, not mirror images: a pinwheel).

## Model notation

A turn is named by the corner it turns around, e.g. `URF`. It turns that half of the puzzle (the corner, its 3 neighbours, 3 centres) 120° clockwise, seen from outside that corner. `'` turns it back. This is the model's own naming; the page doesn't use it yet.

## Checked by Boaz on his puzzle

- A turn goes around a corner and moves 3 stars (not 1, as on a 3x3).
- Pieces: 8 corners, 6 stars, 24 leaves. Each corner has 3 leaves around it. A leaf shows 2 colours (on the cube, the 8 triangles on a face are leaf faces: 24 × 2 = 48 = 6 × 8).
- From the solved cube nothing turns. First you twist all 8 corners; a corner twists with its 3 leaves. Only then are the axes lined up for turns. At the end you twist them back.
- In a turn (corner pointing at you): that corner spins in place with its 3 leaves; the 3 corners around it move round the axis, each with 2 of its 3 leaves (the third leaf stays); 3 stars turn.
- One click = one turn (120°). After one click the puzzle is lined up again and the other axes can turn. 3 clicks bring it back to where it started (a 3x3 face takes 4).

## Assumptions (not yet checked on the puzzle)

- The core is a Skewb: 4 axes through opposite corners, each turn moves 4 corners and 3 stars. From shop pages and reviews.
- Each corner also turns 60° on its own, and you turn every corner 60° before Skewb turns are possible. From shop pages and reviews.
- Guess: a 60° corner turn moves the corner piece and the 6 triangles around it (3 faces × 2). Six triangles in a ring would explain the 60° steps.

## Open items

- Boaz's photo of one corner turned one click, from straight on: which pieces move with it.
- Then add the corner turn and the triangles to `model.py`.
- An AliExpress video (46 s) showed only a scramble and part of a solve, no moves we could read.
- Write the steps.
