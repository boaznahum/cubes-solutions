Saved 2026-12-28 20:23 UTC, commit 57efd9bf

# Memory of 2x2-video (2026-12-28, 20:26 UTC)
**All is on main** (`57efd9bf`), nothing half done. Boaz said yes to all four films (#167). ENGLISH ONLY.
**In Drive,** "2x2/Temp, not for YouTube": "2x2, for YouTube when Boaz says so" (five folders: full film 13:35 and four parts, each film, text, subtitles, thumbnail), "2x2, full video, English, small.mp4", and "part 1" to "part 4".
**Waits for hw** (talk white-white-324, as video-2x2): it puts the five "English title, description, tags.txt" of `762e21a0` in those folders (they have the public address boaznahumcubes@gmail.com). Look that all five are changed (size and time), tell the QA.
**Waits for Boaz:** the yes to YouTube; nothing goes up before.
**Hebrew:** waits until Boaz has gone over the 3x3's Hebrew. `hebrew.txt` is a draft; the films leave room (`room hebrew`); `voice_he.py` stops if a sentence is too long. Then also Hebrew texts, subtitles (.ytt), thumbnails (`tools/thumb_he.py`).
**A new or changed film gets the public address in the corner** (`contact.on_video`, in `make.py` since today); finished ones are not drawn again for it.
**Change a part:** script; `make.py SCRIPT --check`, `stills.py`, `turn_stills.py`; `check.py`, `check.py --words`; `make.py SCRIPT --half` (3 minutes with `--old-sound`); `new_pictures.py`; push the branch; order to hw: branch, commit, frames, `make_real_pc.py OUTDIR PART` (the finished film must be renamed first). Then the small copy (Drive gives at most 10 MB): sha256; md5 of its sound against `sound/PART.m4a`; `subtitles.py`, `check_finished.py`, `film_sheets.py`, look at the sheets. After a change also `youtube.py youtube` and `full.py`. Drive links go to the QA by send_message, never in a talk, git or an issue. Without hw: README, drawing in the cloud.
**Rules of the QA:** at least 0.4 s between sentences; the voice not faster; no sentence about the advanced sequence; a lone move stands beside the floating bottom; the small words "front", "left", "back", "bottom" stay; the guide's picture stays close beside our cube.
**What didn't work:** soft changes of the whole picture (two sentences on each other): `fade()` changes words at once. Ticks during a sequence flash. `drawn()` caches by the id of a picture. `role.sh take` can be lost when many sessions start together: look with `role.sh who`.
