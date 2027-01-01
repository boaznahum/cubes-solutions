Saved 2027-01-01 22:46 UTC, commit 999681f01

**WHERE IT STANDS (1 January 2027, 16:30 Israel time). In work: lines 7, 8, 9 of tools/polaris-cube/PLAN.md, for the QA. The films are done. **In work: "Make ready to upload" (Boaz, in the QA's chat, qa:301); nothing is uploaded.** "Polaris Cube/For YouTube" exists with the document "Polaris Cube, all texts for YouTube, to copy". hw has order video-polaris:52: five folders with 8 files each (film, 2 texts, 2 subtitles, 2 thumbnails, Hebrew voice), plain names, and the check of the 1080 films. Then look in Drive, tell the QA (video:90 said what is checked and what Boaz must watch), links only by direct message. hw also says what `tools/drive_videos.py` needs for the Polaris: I write it. Also open: the clean-up (video-polaris:50), hw waits for Boaz's yes in its own chat (Q-0fb2). All my commits are on main (last: 02ade7943).**
Boaz's goal, typed 1 January: `/goal finish the video`: texts good unless he sends changes; his card for this video and the Google voices covered; **YouTube is NOT**. Google's cloud card: not without a new yes. Delete and replace nothing in Drive.

**1. The films (#155): done.** The set that counts, in Drive: "0 The full video, 3.mp4", "1 The story, 2.mp4", films 2 and 3 as first made, "4 Step 3, the leaves, 3.mp4". Sounds ", 2" for 0, 1, 4 (English and Hebrew), the first ones for 2 and 3; "Titles, descriptions, tags and subtitles, 2.zip"; "Thumbnails.zip".  Checks: `check_film.py 4 FILM OUT`, `tools/polaris-cube/video/listen.py` (39 of 42 is normal in film 4). No person has watched or listened from start to end.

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
