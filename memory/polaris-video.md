Saved 2026-12-27 09:24 UTC, commit 1f2c62b

**In work: nothing.** All waits for Boaz's word on the draft of the full corner turn (#120).

**State**
- The shape is confirmed by Boaz ("yes, this is the shape of my cube", through the manager, 2026-12-27) and fixed. Shape, colours, light: `real3d.py` of da0951c6, the Guide's file. Never change it here; take the Guide's newer commit.
- The draft: "Full corner turn, draft.mp4" in Drive, "Temp, not for YouTube". 8 s, 1280 x 720, 64 samples, no text, drawn by `hw` from ad95fc4. My checks and the QA's pass; it is with the manager for Boaz.
- `hw` keeps the pictures of this draft and of the three older clips ("Corner turn", "Star algorithm", "Elevator") until Video writes that they can go. The three older clips have the old, wrong shape: draw them again only on the QA's order.

**Who waits for whom**
- Boaz's word on the draft -> the QA -> Guide fixes 4 small things in `real3d.py` -> Video checks -> the final clip.
- The 4: light through a hairline (twist 30°, lower left block); a jagged skirt end at 30° (right of the star's upper tip); thin dark lines deep in the gaps at 45° and 60°; a corner in the star's plate at 21° to 29° of the twist, 0.0064 at most (24°), the QA's limit is 0.005.
- The videos of the guide itself: only when the QA says that the guide is final.

**What I do when the Guide has a new commit**
1. `git checkout COMMIT -- tools/polaris-cube/real3d.py`
2. In `tools/polaris-cube/video`: `python3 moves.py` (the 78 surfaces against `model.py`).
3. `python3 through.py 5 --part k/4`, k = 1 to 4 at once, in the background: about 25 minutes. Also `through.py 1 --only twist 21 29`. The turn was 0 everywhere, the twist 0.0005 or less outside 20° to 29°.
4. `python3 moves.py corner FOLDER 960 32 --stills` (9 stills) and `python3 clip.py x FOLDER 1280 32 --close` (4 close-ups). They go to `video/stills/`, then the commit id to the QA. The QA says OK before a clip is drawn.
5. Order to `hw` in white-white-324: commit, a new empty folder, `CUBE_GPU=1 python3 moves.py corner NEW WIDTH SAMPLES`, then `--join "NAME.mp4"`, Drive folder. It needs 0.46 s a picture at 1280 x 720, and has `shapely` 2.2.0 since 2026-12-27 with Boaz's yes.
6. Check the mp4: sha256, 240 frames, border, jumps, look at 20 frames. The link goes to the QA by direct message only, never in a talk.

**Good to know**
- In both twists the 3 leaves are one body with their corner. In the turn 6 of the 8 corners have a leaf on the other side of the cut, as in `model.py`: that is right.
- `clip.py` gives scene, light and close-ups; `moves.py` makes the clips. FRONT is 1.0: the light is in `real3d.py` now.
- The Drive tool can't download more than 10 MB: `hw` then cuts parts under 9 MB without encoding again.
- My container draws 1280 x 720 at 64 samples in 9 s a picture. Pictures that are there already are not drawn again.
- Didn't work: checking the shape only against `model.py`. It checks places and colours, never the shape or overlaps: for those, photos and `through.py`.
- For later: an outline on the leaf that moves, for clips on the page.
