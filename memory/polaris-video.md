Saved 2027-01-01 15:47 UTC, commit 4c160e172

**WHERE IT STANDS (1 January 2027, 16:30 Israel time). In work: lines 7, 8, 9 of tools/polaris-cube/PLAN.md, for the QA. **All checked and reported (video:86); no open work of mine.** All my commits are on main (last: 4c160e172).**
Boaz's goal, typed 1 January: `/goal finish the video`: texts good unless he sends changes; his card for this video and the Google voices covered; **YouTube is NOT**. Google's cloud card: not without a new yes. Delete and replace nothing in Drive.

**1. The films (#155): done.** The set that counts, in Drive: "0 The full video, 3.mp4", "1 The story, 2.mp4", films 2 and 3 as first made, "4 Step 3, the leaves, 3.mp4". Sounds ", 2" for 0, 1, 4 (English and Hebrew), the first ones for 2 and 3; "Titles, descriptions, tags and subtitles, 2.zip"; "Thumbnails.zip".  Checks: `check_film.py 4 FILM OUT`, `tools/polaris-cube/video/listen.py` (39 of 42 is normal in film 4). No person has watched or listened from start to end.

**2. The clips (#237, #228).** Corner turn, star moves, Moves: QA good, no new join. **Elevator is done:** "Elevator, leaves in colour, with voice.mp4" (964 frames, old sound copied) and its stills are in Temp, made with `revoice.py`; approved by the QA (qa:292).
- Star clip with voice, 7.8 MB, too big for the connector: **Q-2f50**, the manager asks Boaz. Again: `python3 speak_clips.py stars SILENT OUT 22` (about 1 cent).

**3. Logo, email, links (#216, #264):** seen in all five films and on all ten thumbnails; done.

**4. Cleaning Temp:** Boaz said yes (in the QA's chat, 1 January) to trash old film versions, check files and the five empty documents. The five are in the trash. 5 old films and 16 check files came from his computer: the connector can't trash them (canTrash false); list in video:87, the QA decides: Boaz himself or hw. Older clips and stills were not in the question: they stay.

**Boaz said here:** a floating piece may leave the picture during a turn and come back; don't zoom out too much for it. His computer does the big drawings.

**Worth knowing**
- After a merge of main that changes the Polaris guide: `intro.py`, `clips.py`, `film.py all`, `solve.py --texts`.
- An `outline`, `goal` or `map` line stands BEFORE the `text` that names it.
- `moves.py`: the app builds its clips from it. A change: tell the App and the QA.
- Upload by reference from the scratch folder, pictures with `disableConversionToGoogleType: true`. Drive links never in a talk or in git.
- Run `tools/role.sh` from the repository root.
- New container: `pip install bpy pillow shapely numpy pocketsphinx`.
