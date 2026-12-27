Saved 2026-12-27 17:48 UTC, commit 7ce7cc7f

# Memory of 2x2-video (closed 2026-12-27, everything waits for Boaz)
**State.** Boaz said yes to the sample (15:46 UTC, by way of the QA). The four parts are drawn, checked, approved by the QA, and with Boaz since 16:25 UTC (#167). He hasn't answered yet. In Drive, "2x2/Temp, not for YouTube/part 1" to "part 4", each with a ", small" copy (960 wide):
- `2x2, part 1, English.mp4` 2:09; `part 2` 4:17; `part 3` 4:52; `part 4` 2:34. Chapters of a full film would begin at 0:00, 2:08, 6:25, 11:17 (reckoned from the frames).
- ENGLISH ONLY. Nothing goes on YouTube before Boaz says so.
**Not checked by anybody:** the voices, listened to from beginning to end; the running film (we saw pictures of every sentence and turn, and measured the rest).

**Next, after Boaz's yes:** titles, thumbnails, the one full film, as in the 3x3 (`tools/beginner-3x3/video/`: `full.py`, `thumbnails/`); then the video line of #181.
**Hebrew:** waits until Boaz has gone over the 3x3's Hebrew; nobody asks him to listen before. `hebrew.txt` is only a draft, nobody has gone over it; its words are those of the app's `he.js`, an edge is "צלע". The films leave room for it (`room hebrew`: 0.3 + 0.085 s a letter), so the voice should fit over the same film; `voice_he.py` makes it and stops if a sentence is too long.

**Change a part and join it again** (all in `tools/2x2/video/`, commands in its README):
1. Change `partN-*.txt` or `make.py`; `python3 stills.py SCRIPT OUT`, look; `check.py` and `check.py --words`. A changed sentence: `make.py SCRIPT` speaks it again, into `sound/`.
2. Push the branch; order in the hw's talk (white-white-324, as video-2x2): branch, commit, `make_real_pc.py OUTDIR PART...`. It keeps all pictures, so only new ones are drawn; for a mere join, the finished film of that part must be taken away first.
3. The small copy from Drive: sha256; md5 of its sound against `sound/PART.m4a`; `subtitles.py PART OUT`, then `../../beginner-3x3/video/check_finished.py --file FILM OUT/PART.en.srt`; `film_sheets.py PART FILM OUT` (also measures that no text fades into the next), and look at the sheets.
4. Tell the QA the names and sha256.

**Rules of the QA:** at least 0.4 s between sentences; the voice not faster; no sentence about the advanced sequence; a lone move stands beside the floating bottom; the small words "front" and "bottom" stay, though a layer passes behind them. No Drive links in the talks, they are public: names only.
**What didn't work:** soft changes of the whole picture: two sentences lay on each other for half a second, so `fade()` changes words at once. Ticks in the view from above during a sequence flash, so they show only while the first layer is whole. `drawn()` caches by the id of a picture: in a test take frames by index from the kept list, else pictures get mixed up. The 3x3's flicker (one set of floating faces straight into another, repaired there in 6ef74fc7) can't happen in our four scripts, but `show_shadows` here still has it: take their repair before a script does that.
