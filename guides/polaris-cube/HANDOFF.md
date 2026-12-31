# Polaris Cube: handoff to a new session (history)

**History, from 6 December 2026.** Don't start here: the guide was made new since then. Start with [`README.md`](README.md), "Since 30 December 2026".

Written 2026-12-06 at Boaz's request. He opened the old session in the wrong project and wants to continue in a new one.

- **Old session name:** "Polaris cube" (id `session_01YRgLpavLKM5nPu9M6jEVwk`, https://claude.ai/code/session_01YRgLpavLKM5nPu9M6jEVwk)
- **Repository:** `boaznahum/cubes-solutions`
- **Branch of the old session:** `claude/elegant-goodall-h792jn`. Every commit was also pushed to **`main`** (the site is published from `main`), so `main` has everything. Nothing is left unpushed.
- The old session also had `boaznahum/star-battle` attached. Nothing was changed there.

## Start here

1. Read `CLAUDE.md` and `README.md` in the repository root, then `guides/polaris-cube/README.md` (long; it is the full record of what Boaz found and what the model says), then this file.
2. Run `python3 guides/polaris-cube/model.py` (all checks must pass) and `python3 guides/polaris-cube/render.py` (shape check).
3. Run `python3 tools/polaris-cube/review_views.py` and look at the four pictures in `tools/polaris-cube/out/`. They are the labelled drawings Boaz is looking at. The pictures he was actually sent are in `tools/polaris-cube/review/`.
4. Continue at "Where we stopped" below.

## How Boaz wants the work done

- One step and one question at a time. He said: "let's fix one by one", "continue slowly, don't try to jump".
- Short replies, lead with the answer, plain words, no over-claiming. Say what is checked by the model and what is only read from a photo.
- He works from a phone. Send pictures in the chat. He corrects by the numbers and letters on a labelled picture.
- Commit often and push (branch and `main`); he is afraid of losing work. Keep the README files current.
- His photos go in the repo (`tools/polaris-cube/photos/`), resized, EXIF removed. His hand is cut out of the photos on the page (his request).
- Never publish a move sequence the model has not checked (`model.py`, `CHECKS`).
- Credit every source in the opening of each page. The video for this puzzle: "How To Solve A Polaris Cube" by Simply Bailey, https://youtu.be/-k71Fdnp2j4.
- Every new page goes into `sitemap.xml`. Never delete `googlec6abcc18119706a3.html`.

## State of the page

Live: https://boaznahum.github.io/cubes-solutions/guides/polaris-cube/

- Done and on the page: the pieces and their names, the turning position, a turn and what it cuts, a twist, Step 2 (stars: the algorithm, the rule for all six stars, the cases table), Step 3 (leaves: the elevator, the far corner, both corners at once, the last corner in both twist directions).
- Step 1 (corners): links to Step 1 of the Skewb page (2026-12-17), checked by `check_corners_from_skewb`. Not tried on the real Polaris yet.
- Boaz was reviewing the page and sending corrections one at a time. That review is paused for the drawing work below.
- Waiting on Boaz (not urgent): try the anticlockwise last-corner sequence on the puzzle; try "Solving all six stars" by hand; confirm my reading of the two photos `case13-*.jpg`.

## What this last part of the session was about

Boaz said the drawings on the page are "very not realistic" and asked for a **Python generator**: give it a model state and a point of view and it draws the puzzle. He wants to test it in the chat first, not on the web page, and also use it to check that what the model believes is what he sees.

### The generator: `guides/polaris-cube/render.py`

`draw(state, out, ...)` draws any `model.py` state in 3D (numpy z-buffer, Pillow). Main settings:

| Setting | What it does |
|---|---|
| `front`, `top`, `yaw`, `pitch`, `roll`, `at` | Point of view. `front="F", top="U", yaw=0, pitch=0` = yellow star facing you, orange on top. `at="URF"` looks straight at a corner |
| `cube=True` | Cube shape (corners twisted back). Default is the turning position |
| `axes=[(corner, "cw"/"ccw"/None, label, colour)]` | Rotation axis arrow out of the corner, rotation circle, and the cut line. No cut or circle in the cube shape (nothing turns there) |
| `along="URF"` | Moves the eye into that corner's cut, so the cut is seen as one straight line |
| `fade="URF"` | Pieces that do not turn with that corner are drawn pale |
| `turning=("URF", degrees)` | Draws that half part-way through a turn |
| `labels=True` or a list of names, `key=` | Numbers on surfaces, letters on points. `key=` keeps the names of an earlier picture. `draw.key` holds the result |
| `lift="F"` | Leaves a star out (thin outline) to show the points it hides |
| `marks=`, `zoom=`, `size=`, `dist=` | Rings on places, size in the picture, picture size, camera distance |

Colours on Boaz's puzzle: U orange, D red, F yellow, B white, R green, L blue.

Shapes used (half cube edge = 1): a star's tips are at the middles of the face's edges; its inner corners are at `V_IN = 0.25` from the centre on the diagonals; a corner sticker runs `CUT = 0.60` along each edge; a leaf is the wedge on the rest of that half edge, with one triangle on each of its two faces; a corner with its 3 leaves twists as one rigid cap, 60 degrees for the turning position. `check_shapes()` checks that with these sizes the cube shape blocks every turn, and in the turning position every corner and every leaf (with its star) just clears every cut. Measured on the photo of one solved face: about 0.29 to 0.33 and 0.60; the real star is fatter and rounded.

### What Boaz corrected, in order

1. **Wanted the rotation axis:** an arrow out of the corner at right angles to the turning surface. Done (`axes=`). Then the rotation circle and the cut path. Done.
2. **"You cannot draw the cut if the corners are not in the position where cutting is possible."** Fixed: no cut in the cube shape.
3. **"The path is not on the stars."** My mistake: I had put each leaf on its corner's side of the cut. A leaf turns with its star. Fixed: the cut touches a star only at two tips and runs between a corner and its leaf.
4. **"Not even close; we need a way that I can correct you."** His method: labels on parts and points, then he guides me step by step for one rotation corner. He also sent two mid-turn photos (`tools/polaris-cube/photos/midturn-*.jpg`).
5. **"A fact: H b AC d AL is one line."** (His "HL" was AL.) In the model these five points are exactly in one cut plane. From the front the cut looks bent; looking along the cut it is one straight line. I sent three views (`review/06-cut-front-and-along.jpg`). **Boaz: "The last image is the most accurate"** (looking along the cut, star on). So: draw a turn looking along its cut (`along=`).
6. He chose to fix **the leaves' position** next. He had said: "the leaf Z and all other leaves should be more toward the star corner and into the corner cube". I sent the labelled along-the-cut picture (`review/07-labelled-along-the-cut.jpg`) and asked about one leaf, 15 + 20 (ridge AC to Z).
7. He then asked **"which corners are part of the rotation?"** I sent `review/08-what-turns.jpg` (full colour = turns, pale = stays) and this answer for the Right corner (G):
   - turn: the corner at G (surface 4), the corner at A (7), the corner at AM (23), one more neighbour at the back; the yellow star and the two other stars next to G;
   - stay: the corner at AF (18, 22) and three at the back;
   - leaves go with their star: 15 + 20 turn although their corner stays; 9 and 25 stay although their corners turn.

### Where we stopped

Boaz has **not yet answered** whether that list (point 7) matches what turns on his puzzle. Then he asked for this handoff.

Next steps, one at a time:

1. ~~Ask again: does `review/08-what-turns.jpg` match what turns on his puzzle?~~ **Yes, it matches** (Boaz, 2026-12-16).
   (2026-12-16: I tried a straight-on drawing of one face in the cube shape next to the photo. Boaz: "not even close"; stick to the along-the-cut view of `review/07` and `08`. Do not go back to the straight-on face.)
   (2026-12-17: Boaz confirmed the leaf 15 + 20 in `review/10-one-leaf.jpg` looks like that on his puzzle: two triangles joined along AC–Z, between corner 18 + 22 and the yellow star. Boaz also confirmed the corner piece 18 + 22 in `review/11-one-corner.jpg` (2026-12-17). Boaz confirmed the star in `review/12-the-star.jpg` (2026-12-17): so leaf, corner and star are right in the along-the-cut view. Next: the Right corner's turn in stages, `review/13-right-corner-turn-stages.jpg` (0, 30, 60, 90 degrees).)
2. Then the leaves' position: on the labelled picture (`review/07-...`), where is leaf 15 + 20 different on the real puzzle? (Nearer the star's inner corner n? Shorter? Lower, under the star's edge?)
   (2026-12-17: Boaz on `review/13`: "I'm not sure about the exact numbers of degrees, but the pictures are right." Next: proposed page picture `review/14-proposed-turn-picture.jpg` to replace `img/turn-cut.svg`. Boaz asked why the bottom left is pale; told him pale = stays; he chose to keep pale. Done: `img/turn.webp` is on the page (`figures.py` `turn_render`), `turn-cut.svg` removed.)
   (2026-12-26: Boaz on `review/15-right-down.jpg`: "Yes, but we need to add a comment. It depends how I rotate the corners before." The stars go the same way whichever way the corners were twisted into the turning position; the corners' and leaves' colours do not. The model and render.py twist every corner half a click anticlockwise (`HALF`). So the four-moves picture needs that note: which way the corners were twisted.)
3. Then draw the Right corner's turn in stages in the along-the-cut view (`turning=`) for him to check.
4. Only when he is satisfied with the drawings: use the generator for the page's pictures (`figures.py`), replacing the flat SVG drawings he finds unrealistic. He named "the first cube in the turn description" as not good.

### Labels: keep the same names

Boaz refers to points by the names on the pictures he has. The names are saved in `tools/polaris-cube/label_key.json`; `tools/polaris-cube/review_views.py` redraws the pictures with them. Pass `key=KEY` for any new labelled picture so old names stay; new points get small letters. Names he has used: H, b, AC, d, AL, AG, T, Z, G. Note: in `03-labelled-front.jpg` the star is number 13; in the along-the-cut picture it shows as 27. Call it "the yellow star".

### Things I am not sure of

- The leaves' real position (Boaz says the drawing is off). A fatter star (`V_IN = 1/3`) makes each corner look more like a small cube and tucks the leaves in, and is nearer the photo, but then the leaves no longer just clear the cuts, so I kept 0.25. The real pieces are probably rounded at the star's inner corner.
- The inside of the puzzle is drawn as plain dark walls. The real one shows coloured plastic.
- I could not match the two mid-turn photos with a drawing from the same point of view. I tried a few views and stopped; it is a good test to finish.
- From point 4 to point 5 I did not understand Boaz's first statement ("AG-H must be on the same line"). It was replaced by his fact in point 5. Do not go back to it unless he does.
