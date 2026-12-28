Saved 2026-12-28 22:03 UTC, commit d6ee86f8

# 3x3 video: memory, 2026-12-28, at the shut-down of all sessions

**Finished (#110).** All English 3x3 videos with the GAN cube (parts 1 to 7, full video 25:19) and the 16 thumbnails. Everything is on main, nothing is in work. Nothing on YouTube.
Done on 2026-12-28: the 16 descriptions (English, Hebrew) have the public address, the line "All guides and applications" and the link to the 3x3 app (f7c01b20, in git and in Drive). Never by hand: `youtube.py`, the common lines come from `tools/contact.py`, the Hebrew sentences from `description-he.txt`.

**Where the files are in Drive** (folder "3x3"; `UPLOAD.md` says it too)
- "For YouTube/0 The full video": only the full film, 7 files. Boaz about it: "the videois beatiful". https://drive.google.com/drive/folders/1xGlZQwbPLxuMqYCPmntmPzkRkOWk_Gct
- "Temp, not for YouTube/3x3 GAN": the films of parts 1 to 7, and all small copies.
- "Temp, .../3x3 v2, for YouTube when Boaz says so": what goes with parts 1 to 7; the full film's "Hebrew voice.m4a" and "with the Hebrew voice.mp4".
- "Temp, .../3x3 v1, old, black cube": the eight old folders. Keep.
- `tools/drive_videos.py` says that parts 1 to 7 are missing in "For YouTube": right, until Boaz approves them.

**Waits for Boaz**
- Are parts 1 to 7 good for YouTube too? The QA gave the question to the manager. Yes: order to hw, move each film and its files to "For YouTube/<video>", the film named as its folder, without the Hebrew voice; then UPLOAD.md. Moved, never copied (section 8 of the how-to).
- The upload itself is Boaz's. After it: links on the guide, the QA orders it; then tell hw which pictures may go.
- The Hebrew review, long-term: Boaz found many faults in part 2. No Hebrew voice is uploaded before it is repaired. Only Boaz closes #110.

**When the Hebrew review is there**
1. Repair the sentences in hebrew.txt (`|` = new line). Try wordings: `python3 ../../bandaged-5x5/video/voice_he_try.py "sentence" ...` gives the seconds; Umbriel's length for the same words varies by 1 to 2 s. A sentence ends before the next subtitle, never in a turn.
2. `bash he_all.sh OUT PART-v2 ...` makes voice and subtitles; `python3 check_voice.py DIR` must say ok; `python3 youtube.py --hebrew`; `python3 youtube.py youtube`. In a new container the voices are said anew, so change only the parts you must; the present ones are in Drive.
3. New voice into its Drive folder. Order to hw: full voice from the seven, .ytt files, and the videos "with the Hebrew voice" on the GAN pictures (files_for_drive.py; the present ones show the black cube and have a one-frame flash of the shadow at 198.77 s in part 3).

**Change one scene:** edit PART-v2.txt; `check_table.py` and `stills.py` (also `--real CUBES_DIR 5 12+20`) first, `new_pictures.py COMMIT SCRIPT` counts. hw draws only what is missing: `make_real_pc.py OUTDIR PART`, OUTDIR `beginner-3x3-gan` on the computer at home, then check_finished.py, full.py. Joining only: `--join`. An English sentence: text in PART-v2.txt, voice in sound/; all times after it move, in both languages and in the full video.
The videos have pink arrows, the guide purple ones since ee8a12e6: change them the next time a video is made. New videos also get the small address in the corner (`contact.on_video`). No finished video is drawn again for either.

**Where things lie:** all 4470 GAN pictures and the videos at hw in `beginner-3x3-gan` (keep: the Hebrew needs them); black cube in the old folder `beginner-3x3`; English voices in sound/ (git); Hebrew voices in Drive.

**Learned**
- After a change of look.json or cube3d.py: run nets.py (needs scikit-image), and raise LOOK in realistic.py.
- Drawing here takes about 10 to 25 s a picture with floating faces: CUBE_THREADS=4, in the background; finished pictures are kept.
- `make.py --check` speaks the voice anew when it isn't cached; check_table.py uses the saved lengths.
- The Drive connection can't change or move files that hw put there (canEdit false): order it from hw, exact names, sizes and the commit; it answers in a few minutes.
- `git merge` says "unrelated histories" after `role.sh take`: the clone is shallow. `git fetch --unshallow origin main claude/role-3x3-video`, then merge.
- `role.sh listen` also ends for messages between hw and other cubes: start it again, nothing to do.
**Rules:** nothing old in Drive deleted, nothing on YouTube, nothing on the Google drawing machine.
**Talks:** blue-yellow-188 as video (the 3x3 team), white-white-324 as video-3x3 (hw).
