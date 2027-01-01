Saved 2027-01-01 00:59 UTC, commit c8fbeb4cd

**BOAZ'S GOAL, typed 1 January 2027 right after my message with the texts and "roughly 2 hours of your card": `/goal finish the video`** (a Stop hook holds it: go on without asking). So: the texts count as good unless he sends changes; the card for the whole video (about 2 hours) and the Google voices are covered; YouTube is NOT. Next: `film.py` (script -> timeline -> stills -> hw draws -> join with voice), stills of every scene checked by me, order to hw, voices English and Hebrew, subtitles, descriptions, thumbnails (HOW-TO 6 to 8), all in Drive Temp, links to Boaz.

**WHERE THE WHOLE VIDEO STANDS (1 January, 03:00 Israel time):** every scene checked by stills, final. All sounds (English, Hebrew), titles, descriptions, subtitles are in Drive Temp, folder "Polaris films, sounds and texts". hw has the whole order (video-polaris:41, :42; its answer hw:142): draws until about 04:15, then joins, puts the sound on, uploads "0 The full video.mp4" to "4 Step 3, the leaves.mp4" to Temp and "check 1.mp4" to "check 4.mp4" (540 high) to that folder, and rings me. Then: check each (frames, stills, listen.py), links to Boaz, names to the QA (also for its yes to main, tools only; 624c37046 was approved, later ones not yet). Thumbnails: `film_youtube.py thumbs FOLDER OUT` draws here in the background; look at them, upload. Logo #216 and descriptions #264: my lines are written.
**Star clip with voice:** checked, right, 7.8 MB; Drive refused it (limit about 7.5 MB for one call). I asked Boaz how: a slightly smaller file, or through his computer. He got the file in the chat.

**START HERE. Boaz typed here on 1 January 2027: "Yes do all"** to: finish the two clips (about 14 minutes of his card, 1 cent of voice) and start on the texts of the whole video: the story, Steps 1 to 3, all joined, Google voices English and Hebrew, the app 2.0 that reads the cube from six photos (HOW-TO section 6; plan: video:70 in the talk with the QA). Before the drawing of the whole video: the texts to Boaz, tell him the time on his card, ask. Every finished clip: its Drive link here, its place in Drive to the QA.
1. Star clip: ordered from hw on 1 January (video-polaris:39), "Star moves, corners in colour, silent.mp4". When it comes: check (`check_intro.py --clip stars`), voice (`speak_clips.py stars SILENT OUT 22`), listen.py, upload, link to Boaz, name to the QA, tick #237.
2. Elevator: done with voice, Boaz has the link, the QA knows (video:71), ticked in #237.
3. **The texts of the whole video are written** (1 January): part1-story, part2-step1, part3-step2, part4-step3 (.txt), solve.py, solve.txt; `python3 solve.py --texts` checks them. Sent to Boaz as files and to the QA for its yes to main. After Boaz's yes to the texts: `make.py` and `realistic.py` for the Polaris (none yet; copy the idea of tools/2x2/video, draw with clips.py/intro.py), stills of every scene to Boaz, Hebrew text, then ask him for the card: roughly 5,500 pictures, about 2 hours (my estimate at 1.28 s a picture).

**The texts are on claude/role-polaris-video, waiting for the QA; all else is on main.**

**The clips by the new guide (letters R L B F, r f; Step 3 = `B' r B`; #155, #237, #228), all in Drive "Polaris Cube/Temp, not for YouTube":**
- "Moves, sharp.mp4": 15 moves, 77.1 s, silent as Boaz ordered. **Done, checked, ticked in #237.** hw keeps the pictures and a CRF 18 file (14 MB) for YouTube.
- "Corner turn R, with voice.mp4": done, right by the new letters.
- "Elevator, Right to Front, silent.mp4": done, checked. **Voice missing.** After the yes: download it, `python3 speak_clips.py elevator SILENT.mp4 "OUT.mp4"`, `python3 listen.py OUT.mp4` (pip install pocketsphinx), look at a still of each sentence, upload to Temp as "Elevator, Right to Front, with voice.mp4", tick #237.
- "Star moves, with voice.mp4": **its corners are grey, against Boaz's "Every step that finished should keep its color" (#228).** `clips.py` is right already, six stills looked at. After the yes, order from hw (talk white-white-324, me = video-polaris): merge main; `python clips.py` says stars: ok, 54.8 s, 671 pictures; a new empty folder; three at once `CUBE_GPU=1 python clips.py stars draw FOLDER 1080 64 --part k/3`; `python clips.py stars join FOLDER 1080 "Star moves, corners in colour, silent.mp4" 18`, under 9 MB; into Temp, nothing overwritten; sha256 and size back. Then the voice: `speak_clips.py stars SILENT OUT 22` (CRF 22 gives 7.3 MB, my Drive limit is about 7). The sentences are the same and kept in ~/.cache/bandaged-video of this container: no cost as long as it lives.
- Out of date, not to be used: "Elevator, with voice.mp4", "Elevator, silent.mp4", "Moves, layout C.mp4" and older. Nothing in Drive is deleted.

**Later:** clips of Step 1, then Step 2, from the live guide page, script first as a text file.

**What Boaz said here:** a floating piece may leave the picture during a turn and come back; don't zoom out too much for it. His computer does the big drawings. Nothing to YouTube.

**Worth knowing**
- `intro.py` and `clips.py` take places, far-out faces, names and Step 3's view from `guides/polaris-cube/figures.py` and `model.py`: after each merge of main run both, both must say ok.
- The floating faces are drawn always as in view D, only the puzzle turns to Step 3's view (`look_from`, `SEEN`), as the guide does.
- `check_intro.py [--clip NAME] CLIP.mp4 STILLS SHEET.jpg [--moves B,F]`; stills: `... draw STILLS 540 10 --stills [--moves B,F]`.
- Blender draws only puzzle and arrow (and NAME.id.png); faces, letters, words, logo come with `join`.
- `moves.py` stays as it is: the app builds its clips from it. A change there: tell the App and the QA.
- Upload to Drive by reference: only from the session's own scratch folder (the path in the system text), short file names.
- `pip install bpy pillow shapely numpy` in a new container. Drive links never in a talk or in git.
