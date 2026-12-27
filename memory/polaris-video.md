Saved 2026-12-27 14:40 UTC, commit eb763dc

**In work: the three final clips** (Boaz: "yes, make the three Polaris clips", through the manager, 13:53 UTC). `hw` draws them from 5f76063, 1920 x 1080, 128 samples; the order is in white-white-324, 14:19.
- **Full corner turn.mp4:** in Drive, checked, reported to the QA (14:40).
- **Elevator.mp4:** being drawn. **Star algorithm.mp4:** after it ("stars: go" is given).
- When `hw` writes that one is ready: fetch it with the Drive tool (over 9 MB: `hw` also puts `check-NAME-0.mp4` … there), then `check_clip.py`, look at the sheet, one line to the QA in orange-green-242. After the QA's OK for all three, tell `hw` which pictures can go; it keeps all until I write.

**State**
- Shape, colours, light: `real3d.py` of 6593f15, the same on `main`. It is the Guide's file, never changed here. Boaz approved shape and motion.
- `through.py` on it: the turn 0 everywhere; the twist at most 0.0041 (26°), the QA's limit is 0.005.
- `moves.py` places the pieces itself, so every rule in `real3d.py`'s `pose()` must be in its `show()` too. The hidden dark bands were missing there until b28b9c0.
- The elevator clip has the guide's hold (L in front, 35° from the right, pitch 28; yaw -55, because yaw counts from F). It starts solved, so the leaf goes away from home; the QA said it stays so.
- The App takes `video/*.py` and `check_shape.sh`, `look_pair.sh` to `main` with its push. `src/guide.js` of the app is made from `moves.py`: tell App and QA about every change of its clips.

**Waits for others:** the videos of the guide itself (#155) wait for Boaz's review of the guide and the QA's word.

**How to**
- Needs: `pip install bpy pillow shapely` (bpy 5.3.1).
- A new `real3d.py`: `bash check_shape.sh FOLDER` in the background, about half an hour, most of it stills: overlaps, stills of all clips, sheets. Its parts were run one by one, the script as a whole not yet.
- Sheet of stills with texts: `python3 moves.py CLIP FOLDER --sheet OUT.jpg`. Look at each, and at two or three pictures in full size.
- Finished clip: `python3 check_clip.py CLIP FILE.mp4 STILLS_FOLDER SHEET.jpg`. The stills must be drawn first (`moves.py CLIP FOLDER 960 32 --stills`; about 8 s each, stars 43, elevator 19, corner 9). They lie only in my container; sheets of them are in `video/stills/`.

**Good to know**
- Listen with `role.sh listen`, not `listen me`: that misses "[QA → video]".
- Links to files in Drive never go in a talk.
- The order of the queue at `hw` is `hw`'s and the manager's matter; the 3x3 and the 2x2 share it.
- In the twists the 3 leaves are one body with their corner. In the turn 6 of the 8 corners have a leaf on the other side of the cut, as in `model.py`: right.
- For later: an outline on the leaf that moves, for clips on the page.
