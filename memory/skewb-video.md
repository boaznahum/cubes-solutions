Saved 2026-12-27 09:24 UTC, commit 6610530

**In work: nothing.** No video, script or file for the Skewb's videos exists yet. This branch is only `main`.

**What it waits for:** the word of `skewb-qa` in the talk orange-green-798 that Video can begin. Its last word (2026-12-26 17:57 UTC): "video: still waits. Boaz named only the app." Boaz's yes for the app's voice (2026-12-27) is not for the videos. Nobody waits for Video, and no order is open at `hw`.

**When the word comes**
1. `git merge origin/main`. Read section 6 of HOW-TO-MAKE-A-GUIDE.md, `tools/bandaged-5x5/video/PRINCIPLES.md` and the README in `tools/beginner-3x3/video/`.
2. Copy `tools/beginner-3x3/video/` to `tools/skewb/video/` (not there yet).
3. First the script of part 1, the story: script, `make.py SCRIPT --check`, `stills.py`, drawn video (Boaz approves the story), a short realistic sample, the realistic video, the Hebrew voice, the files of section 8. Then one slow video for each step, then all joined.

**What to build on**
- The live guide `guides/skewb/`: a story and 4 steps (white face, yellow corners, yellow centre, last centres). Moves are checked in `CHECKS` of its `model.py`.
- `tools/skewb/real3d.py`: the realistic Skewb in any state, any corner at any angle. `real3d_guide.py`: the colours. Neither imports `shapely`. 57 pictures took about 2 minutes in the cloud.
- `clip.py`, `moves.py`, `compare.py` in `tools/polaris-cube/video/` on `claude/polaris-video`: a clip of one turn.
- The app's spoken sentences, both languages, with the Hebrew vowel points: `tools/skewb/voice/SENTENCES.md` on `claude/skewb-app` (`c999244`). Use the same words. The voice never says a letter: "Right down", "Left up", "Turn half round". Voice: Umbriel, both languages, made in the cloud.
- The card at `hw`: 0.46 seconds a picture at 1280 x 720, 64 samples (Polaris). An order names the commit, the command, the file name, the number of pictures and a new, empty folder.

**Lessons from the guide and the app**
- Shadow faces always where they matter, without asking. In a row of turns they fade out at the first turn and come back after the last one, labels with them.
- Show a turn early; never jump from image to image.
- Slow turns: a corner turn 1200 ms, a whole turn 1100, a half turn 1600.
- In the algorithm of the centres, outline all three centres that change places, for the whole row.
- An orange outline on an orange piece needs a thin dark line beside it. Arrows: dark blue with a white edge.
- A centre "matches", not "is right". "Front", not "as held". Write out `R' L R L'`, half round, `R' L R L'`.
- Never mix pictures with noise removal on the card and on the processor in one clip.
- A question about something to look at goes to the QA with its picture.

**How to test:** nothing to test yet. Tried and failed: nothing. Files only in the container: none.
