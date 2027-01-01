Saved 2027-01-01 02:34 UTC, commit f74fac4ef

**WHERE IT STANDS (1 January 2027, 04:35 Israel time). Everything of mine is on main; the films themselves are missing.**
Boaz's goal, typed 1 January: `/goal finish the video` (after "Yes do all"). I take it as: texts good unless he sends changes; his card for this video (about 2 hours) and the Google voices covered; **YouTube is NOT**. Google's cloud card: not without a new yes of his.

**1. The films (#155).** Five: 0 full, 1 story, 2 Step 1, 3 Step 2, 4 Step 3 (153, 193, 276, 396 s). Scenes final, every one checked by stills.
- Ordered from hw (talk white-white-324, my messages 41, 42, 43; its answer hw:142): at 02:58 about 1450 of 5132 pictures were drawn, end expected 04:15. At 04:33 no film was in Drive and hw had written nothing more. **First read hw's talk, then Drive.**
- They land in Drive "Polaris Cube/Temp, not for YouTube": "0 The full video.mp4" ... "4 Step 3, the leaves.mp4"; small ones "check 1.mp4" to "check 4.mp4" (540 high, under 9 MB) in its folder "Polaris films, sounds and texts".
- Make or join again (commit c8fbeb4cd or later main; `tools/polaris-cube/video/README.md`): `python film.py all` (four times ok); `CUBE_GPU=1 python film.py PART draw FILM 1080 64 --part k/n` (the exact command is in hw:140 and my order before it; draws only what is missing); `python film.py PART join FILM 1080 "N silent.mp4" 18`, `all join` for the full one; sound: `ffmpeg -i "N silent.mp4" -i "N ..., English voice.m4a" -map 0:v -map 1:a -c copy -movflags +faststart OUT`.
- Then: check each (frames, change at rest, stills, `listen.py`), links to Boaz in my chat, names to the QA (it waits for them), line in #155.
**2. Ready in Drive,** folder "Polaris films, sounds and texts": both voices of all five, "Titles, descriptions, tags and subtitles.zip", "Thumbnails.zip". QA: good. My lines in #216 and #264 are written; only Boaz ticks there.
**3. Star clip with voice (#237, #228): checked and right, not in Drive.** 7.8 MB; the connector refused it (about 7.5 MB in one call). **Boaz was asked, no answer yet:** through his computer, or a bit smaller? He has the file in my chat. The silent one is in Temp: "Star moves, corners in colour, silent.mp4". Again: `python3 speak_clips.py stars SILENT OUT 22` (a higher number = smaller; the voice costs about 1 cent in a new container). Then link to Boaz, name to the QA, last line of #237. It replaces "Star moves, with voice.mp4" (grey corners).
**4. Clips done,** in Temp: "Moves, sharp.mp4", "Corner turn R, with voice.mp4", "Elevator, Right to Front, with voice.mp4". hw keeps a CRF 18 file of Moves for YouTube. Out of date: "Elevator, with voice.mp4", "Elevator, silent.mp4", "Moves, layout C.mp4" and older; nothing in Drive is deleted.

**What Boaz said here:** a floating piece may leave the picture during a turn and come back; don't zoom out too much for it. His computer does the big drawings.

**Worth knowing**
- `intro.py` and `clips.py` take places, names and views from `guides/polaris-cube/figures.py` and `model.py`; after each merge of main run both, `film.py all` and `solve.py --texts`: all ok on 1 January.
- Blender draws only puzzle and arrow; faces, letters, words, logo, email come with `join`, so changing them needs no new drawing.
- Stills: `film.py PART draw F 540 10 --stills`, then `film.py PART sheet F 540 OUT.jpg`; clips: `check_intro.py [--clip NAME] CLIP.mp4 STILLS SHEET.jpg`.
- `listen.py` misses very short sentences ("L.", "y2."): not a fault.
- `moves.py` stays as it is: the app builds its clips from it. A change there: tell the App and the QA.
- Upload to Drive by reference, only from the session's own scratch folder, short file names, under about 7.5 MB. Drive links never in a talk or in git.
- New container: `pip install bpy pillow shapely numpy pocketsphinx`.
