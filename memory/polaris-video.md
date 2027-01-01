Saved 2027-01-01 12:36 UTC, commit 77bb2fd83

**Closed 1 January 2027, about 14:50 Israel time (Boaz: "Shut down the Polaris"; the "finish the work" in between was for another feature). No /clear came before it, so the context measurement of manager:42 was not done.**

**WHERE IT STANDS. Nothing in work. My scripts and texts are on main; the five films are in the Drive folder Temp, NOT checked.**
Boaz's goal, typed 1 January: `/goal finish the video` (after "Yes do all"). I take it as: texts good unless he sends changes; his card for this video (about 2 hours) and the Google voices covered; **YouTube is NOT**. Google's cloud card: not without a new yes of his.
**But the QA (qa:283, 1 January): after the start test no new work until Boaz gives some.** The test is done and sent.

**1. The films (#155).** Five: 0 full, 1 story, 2 Step 1, 3 Step 2, 4 Step 3 (1019, 153, 193, 276, 396 s). By hw (hw:143, hw:144) in Drive "Polaris Cube/Temp, not for YouTube": "0 The full video.mp4" to "4 Step 3, the leaves.mp4", 1080, and small ones "check 1.mp4" to "check 4.mp4" (540). Sizes and sha256: hw:144. hw looked at 24 stills and decoded all; nobody has watched or listened.
- **How far the check got:** only "check 1" to "check 4": sha256, size and frames as in hw:144, sound is there (mean about -20 dB, peaks under 0). NOT done: voice against picture, `listen.py`, stills; the full film not opened.
- **Next, when there is a go:** check each (frames, change at rest, stills, `listen.py`, voice against picture), links to Boaz in my chat, names to the QA (it waits), line in #155.
- **Bug to repair in film.py:** `join` ends with "'Joiner' object has no attribute 'h'": the main part sets `I.Joiner` to a function, but the class still calls `I.Joiner.__init__`, `.look`, `.word` (hw:143; hw went round it in its own film_win.py).
- hw keeps the 5132 pictures, silent films and sounds. Hebrew or a new voice: no drawing, only sounds. Again: `tools/polaris-cube/video/README.md`.
**2. Ready in Drive,** folder "Polaris films, sounds and texts": both voices of all five, "Titles, descriptions, tags and subtitles.zip", "Thumbnails.zip". QA: good. #216 and #264: my lines are written.
**3. Star clip with voice (#237, #228): checked and right, not in Drive.** 7.8 MB, the connector takes about 7.5 MB. **The question is now with the manager, who asks Boaz (Q-2f50):** through his computer, or a bit smaller? Again: `python3 speak_clips.py stars SILENT OUT 22` (higher number = smaller; about 1 cent); silent one in Temp: "Star moves, corners in colour, silent.mp4". Then link to Boaz, name to the QA, last line of #237. It replaces "Star moves, with voice.mp4" (grey corners).
**4. Clips done,** in Temp: "Moves, sharp.mp4", "Corner turn R, with voice.mp4", "Elevator, Right to Front, with voice.mp4". hw keeps a CRF 18 file of Moves. Older ones there are out of date; delete nothing in Drive.

**Boaz said here:** a floating piece may leave the picture during a turn and come back; don't zoom out too much for it. His computer does the big drawings.

**Worth knowing**
- After a merge of main that changes the Polaris guide: run `intro.py`, `clips.py`, `film.py all`, `solve.py --texts`.
- Blender draws only puzzle and arrow; faces, letters, words, logo, email come with `join`.
- Stills: `film.py PART draw F 540 10 --stills`, then `film.py PART sheet F 540 OUT.jpg`; clips: `check_intro.py [--clip NAME] CLIP.mp4 STILLS SHEET.jpg`.
- `listen.py` misses very short sentences ("L.", "y2."): not a fault.
- `moves.py`: the app builds its clips from it. A change there: tell the App and the QA.
- Upload to Drive by reference, from the session's scratch folder, short names, under 7.5 MB. Drive links never in a talk or in git.
- New container: `pip install bpy pillow shapely numpy pocketsphinx`.
