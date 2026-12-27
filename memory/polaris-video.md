Saved 2026-12-27 15:10 UTC, commit e78b3eee

**In work: nothing. Not on `main`: nothing** (e78b3eee, the QA's yes 15:09 UTC).

**The clips,** in Drive, "Polaris Cube/Temp, not for YouTube". Drawn by `hw` from 5f76063, 1920 x 1080, checked by Video and QA:
- "Full corner turn.mp4", 8.0 s. Boaz: "perfect" (through the QA, 14:46).
- "Elevator.mp4", 21.7 s, and "Star algorithm.mp4", 36.0 s: they wait for Boaz's word.
- Also there: "Full corner turn, draft", "Elevator, draft", "Star algorithm, draft", and three clips named ", old shape".

**Nothing is deleted before Boaz has said that the last two clips are good.** Then the QA writes it, and Video tells `hw` in white-white-324 what may go:
- on `hw`'s computer: the drawn pictures of the three clips with the old shape, of the draft of 27 December, and of the three final clips (145 + 490 + 811);
- in Drive: the drafts and the ", old shape" clips. Never the three final clips.
The three `check-stars` files are gone already.

**What comes next:** the videos of the guide itself, #155, after Boaz's review of the guide and the QA's word. Rules: `HOW-TO-MAKE-A-GUIDE.md`, section 6; first the script as a text file.

**State**
- Shape, colours, light: `real3d.py` of 6593f15, on `main`. The Guide's file; Video never changes it. Boaz approved shape and motion.
- `through.py` on it: the turn 0 everywhere; the twist at most 0.0041 (26°), the QA's limit is 0.005.
- `moves.py` places the pieces itself, so every rule in `real3d.py`'s `pose()` must be in its `show()` too (the hidden dark bands were missing there once).
- The app's `src/guide.js` is made from `moves.py`: after a change of a clip tell App and QA, and run `python3 apps/polaris-cube/build/from_guide.py --check`.
- The elevator clip: the guide's hold (L in front, 35° from the right, pitch 28; yaw -55, because yaw counts from F). It starts solved, so the leaf goes away from home; the QA said it stays so.
- The mp4 files have no colour tag, so a player may show the colours a touch differently. The QA: leave it for these three. For new clips it is worth adding.

**How to**
- `pip install bpy pillow shapely` (bpy 5.3.1).
- A new `real3d.py`: `bash check_shape.sh FOLDER` in the background: overlaps, stills, sheets. Its parts ran one by one, the whole script not yet in one go.
- Stills: `python3 moves.py CLIP FOLDER 960 32 --stills` (about 8 s each; stars 43, elevator 19, corner 9), then `--sheet OUT.jpg`. They were only in the container; sheets of today are in commit 008c212, `video/stills/`.
- A finished clip: `python3 check_clip.py CLIP FILE.mp4 STILLS_FOLDER SHEET.jpg`.
- The Drive tool can't fetch more than 10 MB: `hw` cuts parts under 9 MB without encoding again.
- An order to `hw`: commit, new empty folder, `CUBE_GPU=1 python3 moves.py CLIP NEW 1920 128`, then `--join`. 1.4 s a picture.

**Good to know**
- Listen with `role.sh listen`, not `listen me`: that misses "[QA → video]".
- Links to files in Drive never go in a talk or in git.
- In the twists the 3 leaves are one body with their corner. In the turn 6 of the 8 corners have a leaf on the other side of the cut, as in `model.py`: right.
- For later: an outline on the leaf that moves, for clips on the page.
