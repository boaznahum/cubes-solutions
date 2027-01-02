Saved 2027-01-02 09:54 UTC, commit 5b70c71ca

# Memory of 2x2x3-video, 2 January 2027

**In work:** nothing. Line 18 of tools/2x2x3/PLAN.md (#307) is done: approved by the QA, on main as b747b4e17.

**What is there** (tools/2x2x3/video/, start with its README.md): four scripts (story, steps 1 to 3), the full video is the four joined, 13:38 guessed; hebrew.txt and description-he.txt (drafts, nobody has gone over them); youtube/ and thumbnails/ (drawn cubes, drafts). In tools/thumb_he.py the words of the 2x2x3.

**Waits for Boaz:** line 21 (#310): yes to the voice, his photos for the realistic cube (#309), the Hebrew, YouTube.

**How to test,** in tools/2x2x3/video: `python3 check.py`, `python3 check.py --words`, `python3 full.py --check`. To look: `python3 stills.py SCRIPT OUTDIR --turns`.

**Only in the container:** the silent films. Again: `python3 make.py SCRIPT OUTDIR` for each part, about a minute, then `python3 full.py OUTDIR`.

**For line 21:** make.py has no voice, no realistic cube and draws 1280 x 720. Take the voice and the realistic cube from tools/2x2/video; `play` takes `lengths`, the seconds of each sentence, already. Then youtube.py again, because its times are guessed now, thumbnails again, and the cube in tools/drive_videos.py. The app must be live: every description links to it.

**Learned:** a Hebrew thumbnail turns 2×2×3 round to 3×2×2 without the direction marks in tools/thumb_he.py. In step 2a yellow stays in colour, unlike the guide's pictures: the QA agreed.
