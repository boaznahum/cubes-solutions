Saved 2026-12-28 06:08 UTC, commit dc6543b8

# Memory of 2x2-video (2026-12-28)
**State.** Part 3 was made again with the new Step 2 (one corner first, then the other three; #197): 5:18, English, realistic. The QA said yes on 2026-12-28 to the film and the commit; on `main` as `dc6543b8`. It now waits for Boaz, with parts 1, 2 and 4 (unchanged: the new solver gives the same solve, no sentence is untrue).
In Drive, "2x2/Temp, not for YouTube/part 1" to "part 4", each with a ", small" copy (960 wide). Lengths 2:09, 4:17, 5:18, 2:34. Chapters of a full film would begin at about 0:00, 2:08, 6:25, 11:43 (reckon again from the frames).
- ENGLISH ONLY. Nothing goes on YouTube before Boaz says so. hw keeps the old part 3 as `part3-step2-real-old-step2.mp4` and all pictures.
**Not checked by anybody:** the voices, listened to from beginning to end; the running films (pictures of every sentence and turn were looked at, the rest measured).

**Next, after Boaz's yes:** titles, thumbnails, the one full film, as in the 3x3 (`tools/beginner-3x3/video/`: `full.py`, `thumbnails/`); then the video line of #181.
**Hebrew:** waits until Boaz has gone over the 3x3's Hebrew. `hebrew.txt` is only a draft, the new lines of part 3 too. The films leave room for it (`room hebrew`); `voice_he.py` stops if a sentence is too long.

**Change a part and join it again** (all in `tools/2x2/video/`, commands in its README):
1. Change `partN-*.txt` or `make.py`; `make.py SCRIPT --check`, `stills.py`, `turn_stills.py`, look; `check.py` and `check.py --words`; `make.py SCRIPT --half` makes voice and drawn film (about 10 minutes, in the background). `new_pictures.py` counts what hw must draw.
2. Push the branch; order in hw's talk (white-white-324, as video-2x2): branch, commit, frames, `make_real_pc.py OUTDIR PART`. The finished film of that part must be renamed first, or it is skipped. hw drew 1191 pictures in 6 minutes.
3. The small copy from Drive: sha256; md5 of its sound against `sound/PART.m4a`; `subtitles.py PART OUT`, then `../../beginner-3x3/video/check_finished.py --file FILM OUT/PART.en.srt`; `film_sheets.py PART FILM OUT`, and look at the sheets.
4. Send the QA the Drive links by send_message, never in a talk, git or an issue.

**Rules of the QA:** at least 0.4 s between sentences; the voice not faster; no sentence about the advanced sequence; a lone move stands beside the floating bottom; the small words "front", "left", "back", "bottom" stay, though a layer passes over them; the guide's picture stays close beside our cube.
**What didn't work:** soft changes of the whole picture (two sentences on each other): `fade()` changes words at once. Ticks during a sequence flash: `do` hides them unless only U and y turn. `drawn()` caches by the id of a picture: in a test keep the pictures in a list. `cat > $VAR/file` with an empty VAR waits for input for ever.
