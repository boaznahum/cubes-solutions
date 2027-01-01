Saved 2027-01-01 22:28 UTC, commit 02ade7943

**WHERE IT STANDS (1 January 2027, 16:30 Israel time). In work: lines 7, 8, 9 of tools/polaris-cube/PLAN.md, for the QA. The films are done. I wait for hw (video-polaris:50 and 51) and for the QA's approval of 02ade7943 (revoice.py, role branch), then push it to main.**
Boaz's goal, typed 1 January: `/goal finish the video`: texts good unless he sends changes; his card for this video and the Google voices covered; **YouTube is NOT**. Google's cloud card: not without a new yes. Delete and replace nothing in Drive.

**1. The films (#155): done.** The set that counts, in Drive: "0 The full video, 3.mp4", "1 The story, 2.mp4", films 2 and 3 as first made, "4 Step 3, the leaves, 3.mp4". Sounds ", 2" for 0, 1, 4 (English and Hebrew), the first ones for 2 and 3; "Titles, descriptions, tags and subtitles, 2.zip"; "Thumbnails.zip".  Checks: `check_film.py 4 FILM OUT`, `tools/polaris-cube/video/listen.py` (39 of 42 is normal in film 4). No person has watched or listened from start to end.

**2. The clips (#237, #228).** Corner turn, star moves, Moves: QA good, no new join. **Elevator is done:** "Elevator, leaves in colour, with voice.mp4" (964 frames, old sound copied) and its stills are in Temp, made with `revoice.py`; approved by the QA (qa:292).
- **Star clip with voice:** Boaz said yes (qa:299) and has my copy in my chat. For Drive hw makes it with revoice.py, order video-polaris:51: "Star moves, corners in colour, with voice.mp4" (2062 frames) and "Stills, star moves, with voice.jpg". Then look at both, tell the QA: line 8 done.

**3. Logo, email, links (#216, #264):** seen in all five films and on all ten thumbnails; done.

**4. Cleaning Temp:** the five empty documents are in the trash. Boaz typed here "Ask to delete" (1 January, late): hw trashes the 5 old films and 16 check files, order video-polaris:50. Then look in Drive that the five films that count are there. Older clips and stills stay.

**Boaz said here:** a floating piece may leave the picture during a turn and come back; don't zoom out too much for it. His computer does the big drawings.

**Worth knowing**
- After a merge of main that changes the Polaris guide: `intro.py`, `clips.py`, `film.py all`, `solve.py --texts`.
- An `outline`, `goal` or `map` line stands BEFORE the `text` that names it.
- `moves.py`: the app builds its clips from it. A change: tell the App and the QA.
- **Uploads to Drive from here don't work any more** (1 January, 22:27 UTC: "File references can't be used here"): hw uploads, or SendUserFile to Boaz. Downloads work. Drive links never in a talk or in git.
- Run `tools/role.sh` from the repository root.
- New container: `pip install bpy pillow shapely numpy pocketsphinx`.
