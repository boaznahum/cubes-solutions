Saved 2026-12-27 09:24 UTC, commit a7730aad

# polaris-guide: memory (2026-12-27)

## Where things stand
- **Shape confirmed by Boaz** (NEW 4, through the manager): "yes, this is the shape of my cube". `tools/polaris-cube/real3d.py` is fixed; nobody changes the shape outlines on the faces.
- **Last commit of real3d.py: da0951c6.**
  - NEW 5 (93f9c0df): blue L = (4, 86, 160), and a weak 4th light BELOW = 700 on the face opposite the top.
  - NEW 6 (da0951c6): below the surface each full corner is round about its diagonal (`PROFILE` from the QA's `twist_room.py`, `lathe()`, not in the top `RIM` 0.02); `split_skirts` moved in from the video (skirts split in 2D at the turn's plane, the part under a leaf is that leaf's child, 0.005 room); `fins()`: a thin plate in each hairline, on the corner's side, each half in the corner's colour of its face.
  - The QA approved NEW 5 and NEW 6. Review pictures: `tools/polaris-cube/review/28..30`.
- **Draft clip** (video, full corner turn, from da0951c6) is with the manager for Boaz. **Everything waits for Boaz's word on it.**

## Waits for Boaz's word on the draft, then the QA says go (my plan, approved by the QA)
1. Light through one hairline (twist 30°, left lower block, yaw 20, pitch 22): find the ray with a red background; the plate (fin) follows the rim at 0.003 along its outer edge, 0.01 elsewhere.
2. One jagged skirt end at 30°, right of the star's upper tip: the skirts' "no skirt beside a star" clip uses 0.01 squares; do it on a 0.0025 grid with a smooth outline (marching squares).
3. Thin dark lines in the deep gaps at 45° and 60°: the plate also covers the slot between the skirt parts (outline = corner's wall + the skirts' cut on that plane).
4. Twist 22°..27°: corner DLB goes up to 0.0064 into the red star's plate (limit 0.005). The point at 24°: (-0.475, -0.948, -0.148), r 0.569 at height 0.907, profile allows 0.556: the uncut RIM strip. Lower RIM (0.015 or less) and measure 21°..29° every 1°.
- Also waiting for a preview: the "Look first" sentence in index.html (e1d69b16) and the Sources changes. All guide pictures in the real3d look, the four-moves pictures, the cheat sheets: after Boaz's yes.

## How to test
- `python3 tools/polaris-cube/real3d.py` must print "standin.py: ok, ..." (about 20 s).
- `python3 tools/polaris-cube/still_match.py OUT.jpg` (about 90 s): photo beside drawing, rest and half twisted. `colour_measure.py OUT.jpg` measures the colours of the lit faces.
- Pass through: the video's `tools/polaris-cube/video/through.py STEP` on `claude/polaris-video` (copy it next to real3d.py's folder in `video/`, don't commit it; step 20 takes about 10 minutes in a container). Limit: nothing deeper than 0.005.
- Before a guide push: model.py, guide-check.py, guide-rules-check.py polaris-cube, contents-links.js, cheat-sheet-fit.js.

## What didn't work
- Dark fins: they showed as black dots at the star's bends at rest. They are now in the corner's colour, each half by its face.
- `shapely` was missing on the home computer; Boaz allowed installing it. If it is ever missing again: ready outlines in a JSON file would do (the QA dropped that wish).
- Never start the talk wait with `&`/disown: use a background task.

## What Boaz said about the shape (not written elsewhere)
- The corner and its leaves form one smooth body; the tip of the cube and the tip of the leaf are the same point; the star must not be too concave; tip and leaf meeting at (0.25, 0.25) is "the exact place".
- Colours as in his photos: red, yellow, orange right since NEW 4; blue less violet and the white side from below stays white (NEW 5).
- No pictures for Boaz in this chat: they go to the QA and then the manager.
