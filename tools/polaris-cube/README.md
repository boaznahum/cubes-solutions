# Polaris Cube tools

Working scripts from the Polaris Cube sessions. They are not part of the website. They all use the model in `guides/polaris-cube/model.py`. Run them from this folder.

State of the work: `guides/polaris-cube/README.md`, "Since 30 December 2026".

| Script | What it does |
| --- | --- |
| `star_cases.py` | The star cases by how many stars are wrong, and Boaz's rule for them (keep the home stars on left, right or bottom, bring another one home), tried on all 360 arrangements |
| `solve_stars.py` | Library: shortest turn sequences for a wanted star arrangement with the corners staying solved (`table_to`, `pure`, `with_twists`) |
| `tofront.py` | Shortest sequences using the 4 front corners only, for a given star effect |
| `swap.py` | Finds the front ↔ top + left ↔ right sequence (`URF DLF URF ULF DLF' ULF' URF' DLF'`) |
| `front.py` | Example: solve one given star arrangement with front corners only |
| `indep.py` | A second, separate Skewb program that re-checks `TR BL TR TL BL' TL' TR' BL'` without using `model.py` |
| `leaves_check.py` | Checks the model against Boaz's photos of his own star algorithm, triangle by triangle (two runs) |
| `corners_check.py` | Step 1, on random scrambles: with the 4 corners of one face in place, turned any way, the other 4 are in place too; and a star's home is the one colour that all 4 corners around it have, not the colour they show |
| `turn_blockers.py` | Which corners block a Right turn in the cube shape (six of them: all but the Right corner and the one opposite it), and that a half twist either way clears them |
| `clip_state_check.py` | Does a clip show what `model.py` says? (Not a comparison with the real puzzle: that is `photo_match.py`.) Works out every piece's place from its matrix at the rests of a clip and compares all 78 coloured surfaces with `model.py`; tests itself with slips |
| `app_examples.py` | The guide's examples as cubes of the app, for the links under the pictures (#220): the cube, its id, the pages that the app shows for it; `--json`: the lines for `cubes.json` |
| `app_swap.py` | How the cube of the example with two swapped leaves was found |
| `app_links.cjs` | Opens every link from the guide into the app on a phone, and says which page opens; also with ready cubes that the app doesn't have yet |
| `app_state_check.py` | The app's live cube against `model.py` with `clip_state_check.py`: mixed cubes tapped very fast, then all undone, every rest compared |
| `clip_look.sh` | A finished clip at a glance: size, jumps, 24 frames on one sheet, one in full size |
| `corners_question.py` | The picture for the question to Boaz about the corners: mixed, and all 8 in place (`review/21-corners-question.png`) |
| `photo_match.py` | Two photos of the real puzzle (at rest, and in the middle of a turn) beside the drawing of `real3d.py` from the same side; the camera is fitted to points on the photo (`review/22-real-and-ours.jpg`). It needs `real3d.py` of the branch of the guide. |
| `twist_room.py` | How much room does a full corner need while it twists? Shows that the outlines on the faces never touch the star, only the parts below the surface do, and prints the round profile that the inside must stay within. Needs numpy, shapely and `real3d.py` of the branch of the guide. |
| `broken_points.py` | Are there points in the pieces of `real3d.py` that are no numbers? With a distance (`1e-5`): the same after joining points that lie on each other. Needs bpy, shapely, numpy. |
| `red_side_flat.py` | The red side of that picture flattened to a square, photo and drawing side by side, to compare the star |
| `leaf_on_photo.py` | The leaf laid over the straight photo of the white face: the old one, too small, and the measured one (`review/23-leaf-on-photo.jpg`) |
| `star_leaf_measure.py` | The whole face measured on that photo: star, corner and leaf with their round tips and the pocket between them (`review/24-face-measured.jpg`). These are the numbers to draw from |
| `sledge.py`, `mitm.py`, `stars.py` | Earlier searches (the Skewb centre-swap text, meet-in-the-middle, star arrangements) |
| `real3d.py` | The realistic cube in Blender: shapes, colours, poses, one picture. `python3 real3d.py` checks its shapes and all 16 turns against `model.py` |
| `real3d_guide.py` | Draws the guide's pictures with it, and the black-and-white line drawings (`--bw`) |
| `photo_drawn.py` | Draws the puzzle of one of Boaz's photos from the model: the same position, the same view, the same rings. It reads the photo's colours by program and compares them with the model |
| `photo_unsettled.py` | For it: a sheet of the narrow leaf sides that it could not read, to choose a pixel for `SPOTS` |
| `gap_look.py`, `close_look.py` | Look for light through the gaps, and at single spots close by |
| `check_all.sh`, `look.cjs` | All checks before a push at the same time; pictures of the page and PDFs of both sheets to look at |
| `check_shots.cjs` | Pictures of the live app, guide and cheat sheet on a phone, to look at during a check of the cube |
| `figures_look.cjs` | Every figure by its number, one picture each: phone 320 (light, dark) and desktop; sizes, and what is missing or sticks out |
| `figures_sheet.py`, `part_look.cjs` | Many of those pictures on one sheet; one part of the page at one width, and what sticks out there |
| `photos_look.py` | The cut-out photos on one sheet, or (`--lines`) each photo with its traced outline |
| `video/moves.py`, `video/clip.py` | The clips: every sequence as a list of steps, checked against `model.py`, and the camera. The app's sequences come from `moves.py` |
| `video/intro.py` | The clip "How we write the moves": all the letters of the guide, one after the other, in the look of the guide's pictures (view D, arrow, pale, floating faces). Blender draws only the puzzle; the rest is laid on when it is joined |
| `video/clips-script.md` | What is seen and said in the three clips (corner, stars, elevator) made again as in the new guide |
| `video/clips.py` | Those three clips, silent: grey, outlines and floating faces as in the guide |
| `video/check_intro.py` | That clip against its script and the stills: lengths, jumps, every still at its place |
| `video/check_clip.py` | A finished clip against its script and the stills: every still at its place, the texts, jumps, the border |
| `video/speak.py`, `video/listen.py` | The English voice of a finished clip: the sentences beside their moves, the clip held still where the voice needs time, the `.srt`; and the sound turned back into text |
| `video/check_shape.sh`, `video/through.py` | After a new shape: does a piece go through another one in a move, and the stills to look at |
| `video/compare.py`, `video/look.py`, `video/look_pair.sh` | Two sets of pictures compared; pictures to look at |
| `draw_card.py`, `draw_bl.py` | Draw the algorithm card and the BL-corner picture as SVG into `out/` |

`photos/` holds Boaz's photos from the sessions, resized to 800 px, white outside a box round the cube and where a hand held it (`photos_cut.py`; the size stays, so points measured on them stay right):

| Photos | What they show |
| --- | --- |
| `start-cube-*.jpg` | The solved puzzle in cube shape |
| `start-turning-*.jpg` | The solved puzzle in the turning position, one photo per star (no green) |
| `result-*.jpg` | The result of Boaz's own two-corner algorithm, back in cube shape |
| `run2-*.jpg` | The second run of his algorithm: the hold before, the turning position with the Right and Left corners, the result (all stars home) |
| `leaves-*.jpg` | Boaz's elevator for one leaf, in order: the case (1a, 1b), the three corners (2), source corner twisted (3), target corner twisted (4), after Right up (5), source corner twisted again (6), after Right down with the leaf home (7) |
| `leaves-8-*.jpg`, `leaves-9a` to `9e` | Second leaf example: source yellow-orange-blue, target orange-green-white, rotation corner white-blue-red. 9a start, 9b before the turn, 9c after the turn, 9d source twisted, 9e turned back |
| `leaves-10-*.jpg` | A corner (orange-green-yellow) with its own three leaves, each one place round |
| `leaves-11-*.jpg` | Up, twist, Down, twist, Up, twist, Down on a correct corner (yellow-green-red). The number is the count of moves done: 0 before, 7 the result |
| `leaves-12-*.jpg` | Sent by Boaz as "like this case" after his note on when the 7-move sequence is needed. Boaz confirmed this reading: at the orange-green-white corner the white-orange leaf sits at its own corner in the wrong place, and a yellow-green leaf from another corner sits beside it |
| `case13-*.jpg` | Two photos sent with no words during the page review (4 Dec 2026). My reading, not yet confirmed by Boaz: corners in place; orange, blue, green stars home; yellow star on the white face (seen edge-on in a), red star on the yellow face (b, between the yellow-blue-orange and yellow-blue-red corners), white star on the red face (edge-on in b). Page rule: red on top, yellow at the back, one run |
| `mixed1-COLOUR-star-straight.jpg` | All six sides of one mixed, closed cube, straight from above (31 December 2026), for the photo reading of the app (#236). Read by eye, from the top left row by row (top row: corner, leaf, leaf, corner; upper leaves left, right; star; lower leaves left, right; bottom row): green `YWBG OR G OG YWRW`; red `GOWR RY R WY WBGR`; white `BBWB OO W BY RWGY`; yellow `OYGW YG Y BB GRRB`; blue `OOGG YY B WO YRRB`; orange `OGGO BY O WO RRBW` |
| `failed-alg-*.jpg` | Before and after 8 turns of `TR BL TR TL BL' TL' TR' BL'`, which did not work |

`out/` is not kept in git. To turn an SVG into a PNG, screenshot it with Playwright from Node.

## Review of the 3D drawings with Boaz (December 2026)

- `review/`: the pictures Boaz was sent in the chat, in order. He refers to their numbers and letters.
- `label_key.json`: the label names of those pictures, so new pictures can keep them.
- `review_views.py`: redraws the labelled pictures with those names into `out/`.
- `photos/midturn-*.jpg`: his two photos of the puzzle in the middle of a turn.

See `guides/polaris-cube/HANDOFF.md`.
