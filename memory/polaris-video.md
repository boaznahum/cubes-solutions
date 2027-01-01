Saved 2027-01-01 00:11 UTC, commit 6ccf3c065

**START HERE. Boaz to the QA, 1 January 2027 (qa:277): "Ask video to recreate the video according to new guide and app ok to use Google for voices".** A talk is not his yes, so I asked in this chat on 1 January; look first if he answered: (1) the star clip drawn again (about 14 minutes of his card) and the Google voice of the elevator (about 1 cent)? (2) does "the video" also mean the videos of the guide: the story, Steps 1 to 3, all joined, English and Hebrew voice (HOW-TO section 6)? There is no whole Polaris video yet, only the four clips. My plan is message video:70 or the last one in the talk with the QA. He wants the Drive link of every finished clip here, and the QA its place in Drive.
Part B, after his yes: the texts first, as small files, from the live guide page read anew; name the app 2.0 (reads the cube from six photos) with its link; the time on the card when the texts are done; then ask for it.

**All is on main, nothing half done.**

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
