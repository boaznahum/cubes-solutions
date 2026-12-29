Saved 2026-12-29 16:42 UTC, commit d9f3aaf4

# 3x3 video: memory, 2026-12-29, at the shut-down of the 3x3 team

**Finished (#110).** All 3x3 videos with the GAN cube: parts 1 to 7 and the full video (25:19), each with its Hebrew voice. Everything is on main, nothing is in work. Nothing is on YouTube.

**Where the files are:** Drive, "3x3/For YouTube": https://drive.google.com/drive/folders/1E2VaN1Vz2FlohYsjgTS0K90nxiqbwkeY . 8 folders, "0 The full video" to "7 Step 6, turn the yellow corners", 8 files in each (film, voice, subtitles, descriptions, thumbnails). `python3 tools/drive_videos.py` lists what must be there; `tools/beginner-3x3/video/UPLOAD.md` has the steps of the upload. Old things stay in "Temp, not for YouTube"; nothing old in Drive is deleted.

**Waits for Boaz**
- The upload to YouTube. After it: the links on the guide (the QA orders it), then tell hw which pictures may go.
- Nobody has listened to the Hebrew voices. The letter F (sent as אֶף) may sound like "אף"; trying other spellings costs voice calls: a new yes first.
- Only Boaz closes #110.

**What Boaz said**
- 29 December: "so please prepare a hebrew voice, put it on the you tube folder"; "let me know when i can upload the video to youtube" (reported to the QA with all links, video:32).
- One take, at most about $0.60; done, 10,265 characters, at most about $0.31. Any more spending needs a new yes.
- The logo (#214, #216): "Yes only new": no finished video or thumbnail is made again for it. It is the round one with the photos, never the plain-colour B, never the letter alone. New videos and thumbnails get it by themselves (`tools/logo_on.py`, by infra). Not tried yet on a whole new video: look at the first one. The top left corner is free for 140 of 1280 px in all seven films.

**How the Hebrew voice is made**
- `bash he_all.sh OUT PART-v2 ...`: one take for each sentence, pauses cut and a little faster on our side, free of charge. `spoken_he.py`: what the voice gets (numbers as words, pointed words from the app's he.js); it stops at any digit or Latin letter that is left.
- `check_voice.py DIR` must say ok. `voice_he_full.py` joins the seven for the full video. Then `youtube.py --hebrew` and `youtube.py youtube`.
- Spoken sentences are cached in ~/.cache/bandaged-video, only in the old container: a new one says them anew, for money, and Umbriel's length varies by 1 to 2 s. So change only the parts you must; the present voices are in git (`sound/PART-v2.he.m4a`) and in Drive.
- `voice_he.py` is shared with the 5x5; without `--words` and `--one-take` nothing changes there.

**Change one scene:** edit PART-v2.txt; `check_table.py` and `stills.py` (also `--real CUBES_DIR 5 12+20`) first, `new_pictures.py COMMIT SCRIPT` counts. hw draws only what is missing: `make_real_pc.py OUTDIR PART`, OUTDIR `beginner-3x3-gan` on the computer at home, then check_finished.py, full.py. Joining only: `--join`. An English sentence: text in PART-v2.txt, voice in sound/; all times after it move, in both languages and in the full video. A scene drawn again would alone show the logo and the address: then the whole film has to be made again, and that needs Boaz's yes.
The videos have pink arrows, the guide purple ones: change them the next time a video is made.

**Where things lie:** all 4470 GAN pictures and the videos at hw in `beginner-3x3-gan` (keep); three old .ytt in `old-ytt` there; black cube in the old folder `beginner-3x3`.

**Learned**
- After a change of look.json or cube3d.py: run nets.py (needs scikit-image), and raise LOOK in realistic.py.
- Drawing here takes about 10 to 25 s a picture with floating faces: CUBE_THREADS=4, in the background.
- `make.py --check` speaks the voice anew when it isn't cached; check_table.py uses the saved lengths.
- The Drive connection can't change or move files that hw put there: order it from hw, with exact names, sizes and the commit; it answers in a few minutes. A Drive search gives about 5 files a page.
- `git merge` says "unrelated histories" after `role.sh take`: `git fetch --unshallow origin main claude/role-3x3-video`, then merge.
- `role.sh listen` with exit code 1 and "nothing new" is only its time limit: start it again.
- Read the talk before you build something and again before you commit: on 29 December an order was taken back while I worked.
**Rules:** nothing on YouTube, nothing on the Google drawing machine, no videos in git.
**Talks:** blue-yellow-188 as video (the 3x3 team), white-white-324 as video-3x3 (hw).
