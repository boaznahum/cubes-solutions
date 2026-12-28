Saved 2026-12-28 19:43 UTC, commit 8231228a

**In work: nothing.** No video, script or file for the Skewb's videos exists yet. This branch is only `main`. (Session of 2026-12-28: took the role, reported, was shut down; nothing made.)

**What it waits for:** the word of `skewb-qa` that Video can begin. Its last word (2026-12-26 17:57 UTC): "video: still waits. Boaz named only the app." Boaz's yes for the app's voice (2026-12-27) is not for the videos. No order is open at `hw`. There is no GitHub issue for the Skewb's videos; the QA was asked on 2026-12-28 to open one if Boaz wants them, no answer yet.

**When the word comes**
1. Read section 6 of HOW-TO-MAKE-A-GUIDE.md, `tools/bandaged-5x5/video/PRINCIPLES.md` and the README in `tools/beginner-3x3/video/`.
2. Copy `tools/beginner-3x3/video/` to `tools/skewb/video/` (not there yet).
3. First the script of part 1, the story: script, `make.py SCRIPT --check`, `stills.py`, drawn video (Boaz approves the story), a short realistic sample, the realistic video, the Hebrew voice, the files of section 8. Then one slow video for each step, then all joined.

**What to build on**
- The live guide `guides/skewb/`: a story and 4 steps (white face, yellow corners, yellow centre, last centres). Moves are checked in `CHECKS` of its `model.py`.
- `tools/skewb/real3d.py`: the realistic Skewb in any state, any corner at any angle. `real3d_guide.py`: the colours. Neither imports `shapely`. 57 pictures took about 2 minutes in the cloud.
- `clip.py`, `moves.py`, `compare.py` in `tools/polaris-cube/video/` (were on `claude/polaris-video`; look on `main` first): a clip of one turn. Joining a voice: `speak.py` on `claude/role-polaris-video`.
- The app's spoken sentences, both languages, with the Hebrew vowel points: `tools/skewb/voice/` (`SENTENCES.md`, was on `claude/skewb-app`, `c999244`). Use the same words. The voice never says a letter: "Right down", "Left up", "Turn half round". Voice: Umbriel, both languages, made in the cloud.
- The card at `hw`: 0.46 seconds a picture at 1280 x 720, 64 samples (Polaris). An order names the commit, the command, the file name, the number of pictures and a new, empty folder.

**Lessons from the guide and the app**
- Shadow faces always where they matter, without asking. In a row of turns they fade out at the first turn and come back after the last one, labels with them.
- Show a turn early; never jump from image to image.
- Slow turns: a corner turn 1200 ms, a whole turn 1100, a half turn 1600.
- In the algorithm of the centres, outline all three centres that change places, for the whole row.
- Outline of the pieces to look at: pink with white edges (#156, section 6). Arrows of a turn: purple with a white edge (#205, 2026-12-28); the older dark blue is gone.
- A centre "matches", not "is right". "Front", not "as held". Write out `R' L R L'`, half round, `R' L R L'`.
- Never mix pictures with noise removal on the card and on the processor in one clip.
- A question about something to look at goes to the QA with its picture.

**Git:** the session's clone is shallow. If a push to the role branch is refused as "non-fast-forward" though the branch has nothing of its own (`gh api .../compare/main...BRANCH`: ahead 0): push the commit from a second clone, `git clone --filter=blob:none --no-checkout --single-branch --branch main`. No force. The GitHub API refuses to move a branch.

**How to test:** nothing to test yet. Files only in the container: none.
