Saved 2027-01-01 14:30 UTC, commit 64c9e8894

**WHERE IT STANDS (1 January 2027, 16:30 Israel time). In work: lines 7, 8, 9 of tools/polaris-cube/PLAN.md, for the QA. I wait for hw (two orders). All my commits are on main (last: 64c9e8894).**
Boaz's goal, typed 1 January: `/goal finish the video`: texts good unless he sends changes; his card for this video and the Google voices covered; **YouTube is NOT**. Google's cloud card: not without a new yes. Delete and replace nothing in Drive.

**1. The films (#155).** Films 2 and 3 are good and stay. Films 1, 4 and the full one had outlines and goals one sentence late; repaired by the order of lines (081a42ba), sounds moved with `move_voice.py`.
- **hw joins, order video-polaris:47** (begun 14:15 UTC, about 40 minutes). In Drive "Polaris Cube/Temp, not for YouTube": "1 The story, 2.mp4" (4593 frames), "4 Step 3, the leaves, 2.mp4" (11906), "0 The full video, 2.mp4" (30583); small: "check 1, 2.mp4", "check 4, 2.mp4", the full one in pieces "check 0a, 2.mp4" to "check 0d, 2.mp4".
- **Then check:** download the small ones (at most 10 MB a file), in tools/polaris-cube/video `python3 check_film.py N FILM.mp4 OUT` (N 1 to 4; pieces 0a to 0d = 1 to 4), `listen.py` with its .srt beside the film, look at the sheets: film 1 at 15-35, 66-75, 81-88, 100-109 s, film 4 at 342-384 s; logo top left, email bottom right. Good is: starts within 0.12 s, 0 changes at rest (1 tiny one in 0d was compression); `listen.py` misses 1 sentence in film 1, 3 in film 4, also in the old ones. Report to the QA.
- New sounds and "Titles, descriptions, tags and subtitles, 2.zip": in Drive, "Polaris films, sounds and texts".

**2. The clips (#237, #228).** Corner turn, star moves, Moves: QA good, no new join. **Elevator drawn again** (leaves that are home in colour, larger names; stills good, qa:291): hw has order **video-polaris:48**, after the films: "Elevator, leaves in colour, silent.mp4", 624 frames, in Temp.
- **Then the same voice on it, nothing spoken again:** "Elevator, Right to Front, with voice.mp4" (964 frames) has it, and the silent timing is unchanged: hold the same frames (speak.py `plan`, sentence lengths cut from the old clip), old sound with `-c copy`. New name, under 7.5 MB; stills to the QA.
- Star clip with voice, 7.8 MB, too big for the connector: **Q-2f50**, the manager asks Boaz. Again: `python3 speak_clips.py stars SILENT OUT 22` (about 1 cent).

**3. Logo, email, links (#216, #264).** Left: one still of each of the three new films.

**4. Five useless Google documents in Temp,** my mistake: "Stills, ..." without .jpg or .png. The QA asks Boaz if they may go; I leave them.

**Boaz said here:** a floating piece may leave the picture during a turn and come back; don't zoom out too much for it. His computer does the big drawings.

**Worth knowing**
- After a merge of main that changes the Polaris guide: `intro.py`, `clips.py`, `film.py all`, `solve.py --texts`.
- An `outline`, `goal` or `map` line stands BEFORE the `text` that names it.
- `moves.py`: the app builds its clips from it. A change: tell the App and the QA.
- Upload by reference from the scratch folder, pictures with `disableConversionToGoogleType: true`. Drive links never in a talk or in git.
- Run `tools/role.sh` from the repository root.
- New container: `pip install bpy pillow shapely numpy pocketsphinx`.
