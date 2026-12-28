Saved 2026-12-28 19:04 UTC, commit 2e9bd310

# Memory of 2x2-video (2026-12-28, 19:05 UTC; ended by the SessionsWatcher, Boaz ended all sessions)
**In work: part 3 once more, with the new parity words (#167, #197).** Commit `6ccf16f8`, only on `claude/role-2x2-video`, not on `main`. Moves and cube pictures are the old ones, 0 new pictures.
- What Boaz decided (typed in the app's chat): only one of the other three fits = parity = ONE case; guide, app and film say why it is easy: the 3-corner cycle, U2, the cycle again, so no new sequence to memorize; "Not only from 3x3 but also be used in next ..". Before that, on the four films: "Films good but I think the wrong alg is used"; it was this, the sequences stay.
- Done: second parity cube out; the QA's spoken words of 18:06:55 are in; new English voice; drawn film 275.8 s = 8275 frames = 4:36, all checks ok, sentences and parity turns looked at. Hebrew draft lines added, nobody has gone over them.
- **Open 1, waits for Boaz, asked by the app:** does "next" mean the next step of the 2x2 (the QA's reading; then the film stands) or bigger cubes later (then one sentence is recorded again)? The app writes "step, go" in the talk. No answer seen yet. The QA said yes to the same words in guide and app.
- **Open 2, waits for `hw`** (talk white-white-324, my three messages of about 18:07 to 18:08): make the realistic film of `6ccf16f8`, keep the old one as `part3-step2-real-two-parities.mp4`, and put NOTHING in Drive before I write "Drive, go". hw has not answered any of my messages since 17:59; look whether that session works.
**Next steps:** 1. the answer to Open 1. 2. "Drive, go" to hw (or a new commit). 3. Check the small copy (list below), send the QA the Drive link and the commit. 4. The QA's yes, then push to `main` (merge `main` first; the checks at the end of HOW-TO-MAKE-A-GUIDE.md). Guide and app with the same words are commit `477b9ccb` on `claude/role-2x2-app`; they wait for #140. They don't wait for the film.
**In Drive now:** "2x2/Temp, not for YouTube/part 1" to "part 4", each with a ", small" copy (960 wide). Part 3 there is still the film with two parity cubes (5:18, `be40f24a`). Lengths 2:09, 4:17, 4:36 (new part 3), 2:34. ENGLISH ONLY. Nothing goes on YouTube before Boaz says so.
**Not checked by anybody:** the voices, listened to from beginning to end; the running films.
**After Boaz's yes to all four:** titles, thumbnails, the one full film, as in the 3x3 (`tools/beginner-3x3/video/`: `full.py`, `thumbnails/`); then the video line of #181. Reckon the chapters from the frames.
**Hebrew:** waits until Boaz has gone over the 3x3's Hebrew. The films leave room for it (`room hebrew`); `voice_he.py` stops if a sentence is too long.
**QA:** its session changes; `bash tools/role.sh list 2x2`. No scheduled tasks, nothing running in the background, nothing needed that is only in the container (the drawn mp4 is made again by `make.py part3-step2.txt --old-sound --half`).

**Change a part and join it again** (all in `tools/2x2/video/`, commands in its README):
1. Change `partN-*.txt` or `make.py`; `make.py SCRIPT --check`, `stills.py`, `turn_stills.py`, look; `check.py` and `check.py --words`; `make.py SCRIPT --half` makes voice and drawn film (about 10 minutes, in the background). `new_pictures.py` counts what hw must draw.
2. Push the branch; order in hw's talk (white-white-324, as video-2x2): branch, commit, frames, `make_real_pc.py OUTDIR PART`. The finished film of that part must be renamed first, or it is skipped. hw drew 1191 pictures in 6 minutes.
3. The small copy from Drive: sha256; md5 of its sound against `sound/PART.m4a`; `subtitles.py PART OUT`, then `../../beginner-3x3/video/check_finished.py --file FILM OUT/PART.en.srt`; `film_sheets.py PART FILM OUT`, and look at the sheets.
4. Send the QA the Drive links by send_message, never in a talk, git or an issue.

**Rules of the QA:** at least 0.4 s between sentences; the voice not faster; no sentence about the advanced sequence; a lone move stands beside the floating bottom; the small words "front", "left", "back", "bottom" stay, though a layer passes over them; the guide's picture stays close beside our cube.
**What didn't work:** soft changes of the whole picture (two sentences on each other): `fade()` changes words at once. Ticks during a sequence flash: `do` hides them unless only U and y turn. `drawn()` caches by the id of a picture: in a test keep the pictures in a list. `cat > $VAR/file` with an empty VAR waits for input for ever.
