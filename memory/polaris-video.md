Saved 2027-01-02 09:55 UTC, commit 776def046

**WHERE IT STANDS (2 January 2027, at the shut-down; Boaz: "Yes, shut down all six"). In work: nothing. All on main (last of mine: 347d8f12e).**
- **The films are ready to upload, nothing is uploaded.** "Polaris Cube/For YouTube": five folders with 8 files each, and the document with all texts. The QA looked and told Boaz (qa:306).
- **Waits for Boaz:** (1) watch each film once with sound, hear the Hebrew voices, click the link to Simply Bailey's video, then upload himself. His five links then go into the descriptions ("The other videos in this series", film_youtube.py) and into tools/published.json, commit 4c160e172 for all five. (2) **Q-0fb2, the old Drive files:** hw waits in its own chat for his yes to trash 21 files in Temp (order video-polaris:50). Trash nothing without that.
- **How to test:** `python3 film.py all`, `python3 check_film.py N FILM OUT`, `python3 film_youtube.py OUT --no-sound`, all in tools/polaris-cube/video; on his computer `python tools/drive_videos.py` says "Polaris Cube: everything is there".

Boaz's goal, typed 1 January: `/goal finish the video`: texts good unless he sends changes; his card for this video and the Google voices covered; **YouTube is NOT**. Google's cloud card: not without a new yes. Delete and replace nothing in Drive.

**1. The films (#155): done.** The set that counts is in "For YouTube" under plain names (they were "0 ..., 3", "1 ..., 2", 2, 3, "4 ..., 3"); files with those plain names in Temp are old ones. Sounds ", 2" for 0, 1, 4 (English and Hebrew), the first ones for 2 and 3; "Titles, descriptions, tags and subtitles, 2.zip"; "Thumbnails.zip".  Checks: `check_film.py 4 FILM OUT`, `tools/polaris-cube/video/listen.py` (39 of 42 is normal in film 4). No person has watched or listened from start to end.

**2. The clips (#237, #228).** Corner turn, star moves, Moves: QA good, no new join. **Elevator is done:** "Elevator, leaves in colour, with voice.mp4" (964 frames, old sound copied) and its stills are in Temp, made with `revoice.py`; approved by the QA (qa:292).
- **Star clip with voice: done** (PLAN line 16, told the QA after hw:157): "Star moves, corners in colour, with voice.mp4" and "Stills, star moves, with voice.jpg" in Temp.

**3. Logo, email, links (#216, #264):** seen in all five films and on all ten thumbnails; done.

**4. Cleaning Temp:** the five empty documents are in the trash. Boaz typed here "Ask to delete" (1 January, late): hw trashes the 5 old films and 16 check files, order video-polaris:50. Then look in Drive that the five films that count are there. Older clips and stills stay.

**Boaz said here:** a floating piece may leave the picture during a turn and come back; don't zoom out too much for it. His computer does the big drawings.

**Worth knowing**
- After a merge of main that changes the Polaris guide: `intro.py`, `clips.py`, `film.py all`, `solve.py --texts`.
- An `outline`, `goal` or `map` line stands BEFORE the `text` that names it.
- `moves.py`: the app builds its clips from it. A change: tell the App and the QA.
- Uploads by reference work again (22:45 UTC; for 15 minutes they didn't). Drive links never in a talk or in git.
- Run `tools/role.sh` from the repository root.
- New container: `pip install bpy pillow shapely numpy pocketsphinx`.
