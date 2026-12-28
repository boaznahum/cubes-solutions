Saved 2026-12-28 21:25 UTC, commit d2ca4f08

# Memory of 2x2-video (2026-12-28, 21:15 UTC)
**You have Google Drive yourself** (`mcp__Google_Drive__*`, load with ToolSearch): Boaz speaks of a file there: open it first, then answer. He was angry that he has to repeat it (2026-12-28).
**Boaz published a video on YouTube on 2026-12-28;** he hasn't said which (2x2 or 3x3). He said "English subtitles" is Hebrew: all five 2x2 and the 3x3 full one opened, only English. Asked him for the link.
**Hebrew subtitles, right aligned, made** because he asked: `subtitles_he.py`, on main (`8d48f291`), and in Drive "2x2/For YouTube" (25 files). He hasn't gone over the Hebrew.
**Google voice key** changed by Boaz on 2026-12-28 about 21:05 UTC: voice works, English and Hebrew.
**All is on main** (`ea5270ef`), nothing half done. Boaz said yes to all four films (#167). The films are English only.
**In Drive,** "2x2/For YouTube" (moved there by hw, checked): five folders, full film 13:35 and four parts, each film, text, subtitles, thumbnail, 20 files, and since 21:24 the Hebrew subtitles. "2x2/Temp, not for YouTube" keeps "2x2, full video, English, small.mp4", "sample step 3" and "part 1" to "part 4".
**hw has nothing open for me.** The texts in Drive are those of `ea5270ef`, with the public address and the line "All guides and applications" (`contact.DESCRIPTION`).
**Waits for Boaz:** the yes to YouTube; nothing goes up before.
**Hebrew:** waits until Boaz has gone over the 3x3's Hebrew. `hebrew.txt` is a draft; the films leave room (`room hebrew`); `voice_he.py` stops if a sentence is too long. Then also Hebrew texts, thumbnails, and the subtitles again (`tools/thumb_he.py`).
**A new or changed film gets the public address in the corner** (`contact.on_video`, in `make.py`); finished ones are not drawn again for it. An approved film's files are moved to "For YouTube" the same day, by hw.
**Change a part:** script; `make.py SCRIPT --check`, `stills.py`, `turn_stills.py`; `check.py`, `check.py --words`; `make.py SCRIPT --half` (3 minutes with `--old-sound`); `new_pictures.py`; push the branch; order to hw: branch, commit, frames, `make_real_pc.py OUTDIR PART` (the finished film must be renamed first). Then the small copy (Drive gives at most 10 MB): sha256; md5 of its sound against `sound/PART.m4a`; `subtitles.py`, `check_finished.py`, `film_sheets.py`, look at the sheets. After a change also `youtube.py youtube` and `full.py`. Drive links go to the QA by send_message, never in a talk, git or an issue. Without hw: README, drawing in the cloud.
**Rules of the QA:** at least 0.4 s between sentences; the voice not faster; no sentence about the advanced sequence; a lone move stands beside the floating bottom; the small words "front", "left", "back", "bottom" stay; the guide's picture stays close beside our cube.
**What didn't work:** soft changes of the whole picture (two sentences on each other): `fade()` changes words at once. Ticks during a sequence flash. `drawn()` caches by the id of a picture. `role.sh take` can be lost when many sessions start together: look with `role.sh who`.
