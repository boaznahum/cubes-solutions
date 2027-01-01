Saved 2027-01-01 14:53 UTC, commit e46568786

**WHERE IT STANDS (1 January 2027, 16:30 Israel time). In work: lines 7, 8, 9 of tools/polaris-cube/PLAN.md, for the QA. I wait for the QA's answer to video:84 (A or B). On main: all up to eab18f5a1; e46568786 only on the role branch.**
Boaz's goal, typed 1 January: `/goal finish the video`: texts good unless he sends changes; his card for this video and the Google voices covered; **YouTube is NOT**. Google's cloud card: not without a new yes. Delete and replace nothing in Drive.

**1. The films (#155).** Films 2 and 3 are good and stay. Films 1, 4 and the full one had outlines and goals one sentence late; repaired by the order of lines (081a42ba), sounds moved with `move_voice.py`.
- **hw:154: all joined, checked by me: good.** Film 1 ("1 The story, 2.mp4") is finished.
- **One more fault, film 4 at 335-364 s and in the full film (#228):** the last corner's three leaves stay grey though they are home. **A** = e46568786 (film.py, 2 lines): 1 new picture, same times and sounds. **B** = in colour already from "One corner is left" (298 s), about 267 new pictures, not written (in `c_outline`: step 3, a corner, only three leaves not home: keep = ALL). Asked the QA, I recommend B.
- **After the answer:** push to main, order from hw: draw the new pictures, join film 4 and the full one under NEW names (", 3"), small ones "check 4, 3.mp4" and "check 0d, 3.mp4". Then `check_film.py N FILM OUT` (N 4), `tools/polaris-cube/video/listen.py` (not the one of the 2x2 app), stills at 298-364 s, report.
- New sounds and "Titles, descriptions, tags and subtitles, 2.zip": in Drive, "Polaris films, sounds and texts".

**2. The clips (#237, #228).** Corner turn, star moves, Moves: QA good, no new join. **Elevator is done:** "Elevator, leaves in colour, with voice.mp4" (964 frames, old sound copied) and its stills are in Temp, made with `revoice.py`; approved by the QA (qa:292).
- Star clip with voice, 7.8 MB, too big for the connector: **Q-2f50**, the manager asks Boaz. Again: `python3 speak_clips.py stars SILENT OUT 22` (about 1 cent).

**3. Logo, email, links (#216, #264):** seen in the new films 1, 4 and the full one; ready.

**4. Five useless Google documents in Temp,** my mistake: "Stills, ..." without .jpg or .png. The QA asks Boaz if they may go; I leave them.

**Boaz said here:** a floating piece may leave the picture during a turn and come back; don't zoom out too much for it. His computer does the big drawings.

**Worth knowing**
- After a merge of main that changes the Polaris guide: `intro.py`, `clips.py`, `film.py all`, `solve.py --texts`.
- An `outline`, `goal` or `map` line stands BEFORE the `text` that names it.
- `moves.py`: the app builds its clips from it. A change: tell the App and the QA.
- Upload by reference from the scratch folder, pictures with `disableConversionToGoogleType: true`. Drive links never in a talk or in git.
- Run `tools/role.sh` from the repository root.
- New container: `pip install bpy pillow shapely numpy pocketsphinx`.
