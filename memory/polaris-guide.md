Saved 2026-12-27 12:36 UTC, commit 6593f15

# polaris-guide: memory (2026-12-27, 12:36 UTC): PAUSED by Boaz ("stop all sessions till we have new realistic"), go on only when the QA writes "go on"

## Approved by Boaz (through the QA)
- The shape, and the motion of the draft clip ("yes, it moves like my cube"). Step 1 stays as the draft: "use the way in your draft of the guide".
- His correction: "you don't need to twist in order to bring them to place, but you can't turn in the solved cube, cube can be turned only after half click twist of the corner". So "In Step 1 you only turn" is wrong alone.

## Done
- real3d.py, commit 6593f15: the four points (light in the hairline, skirt end, deep gaps, twist at most 0.0041 at 26 degrees, turn 0), and the QA's fault in b3cd76b: the dark bands ("dark" children) are hidden in pose() when a leaf and its corner have parted (more than 1.5 degrees). Waits for the QA's look, then video's through.py. The overlap was measured before the bands were hidden; no shape has changed since.
- real3d_guide.py: replaces render.draw by Blender, figures.py composes. 11 pictures, 29 drawings, about 27 s each here. Only s3-elevator is drawn (review/31-sample-s3-elevator.png); the QA hasn't answered on it. The other pictures were only run with --count, so look at each: cut line and arrows (turn.webp), swatches (s1-order), floating faces with "front" (s2-*), half twist (s1-turn, s1-twist).

## Open, in this order, after "go on"
1. Step 1 in index.html, the QA's order of 12:31: (a) first line with a small picture, cube shape -> turning position: "In the cube shape nothing turns. First twist every corner half a click. Now the puzzle can turn." (b) "From here on, turns alone bring the corners to their places. No more twists are needed." (c) the Turn and Twist pictures, WITHOUT "In Step 1 you only turn", which is still in index.html now. (d) one sentence: the half click goes back at the very end, after Step 3. The picture for (a) is new: a function in figures.py and a line in PICTURES.
2. My questions to the QA: turn.webp round the top back right corner (the only cut seen straight from front, right and above); s1-order straight on its corner without "front"; may I draw all.
3. Draw all, then the flat drawings (face, moves, cycle, icon) with the confirmed outlines, both cheat sheets (black and white is missing), then the whole page against HOW-TO-MAKE-A-GUIDE.md.
- index.html points to s1-turn.webp and s1-twist.webp, which aren't drawn: not on main or in preview before that.
- View rule: from the front and right, a little above, "front" under the front face; the front is the left half of the drawing. Elevator hold: the model's L in front.

## How to test
- python3 tools/polaris-cube/real3d.py prints "real3d.py: ok, ..." (a few seconds).
- gap_look.py OUT --part 1/2 and 2/2 together, about 80 s: holes and pictures of rest, twist, turn, and a leaf and a corner alone. The holes left are the openings at the star tips and between pieces.
- Overlap: video's through.py with the change in points() that I wrote in the talk (one point in each cell of 0.01), else 7 million points.
- pip install bpy shapely pillow numpy scipy.

## What didn't work
- One plate in the corner's half of a hairline: light passes in the leaf's half. Plates up to the surface: the lines get pale. So: the corner's plate 0.01 deep, the leaf's 0.03, and dark bands only near the cube's edge.
- RIM 0.012 still gave 0.0065; 0.006 is right. Blender dithers pictures: off for the number picture.
