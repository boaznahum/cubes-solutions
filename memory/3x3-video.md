Saved 2027-01-01 08:11 UTC, commit 6bc021a58

# 3x3 video: memory, 2027-01-01, at the shut-down (Boaz asked for it)

**Nothing in work, everything on main.** #216 and #264: the 3x3 lines are set; the eight finished films stay without the logo and can be uploaded as they are (Boaz, 29 December: "Yes only new"). All 8 films with the GAN cube have their Hebrew voice (#110). Nothing is on YouTube.

**Where the files are:** Drive, "3x3/For YouTube": https://drive.google.com/drive/folders/1E2VaN1Vz2FlohYsjgTS0K90nxiqbwkeY . 8 folders, 8 files in each. `python3 tools/drive_videos.py` lists what must be there; `tools/beginner-3x3/video/UPLOAD.md` has the upload steps. Nothing old in Drive is deleted.

**Waits for Boaz:** the upload to YouTube (then links on the guide, by the QA's order, then tell hw which pictures may go). Nobody has listened to the Hebrew voices; the letter F (אֶף) may sound like "אף". Only Boaz closes #110.

**Money: no voice call without a new yes of Boaz.** On 1 January I spent about $0.35 by mistake: play() in make.py with voiced=True speaks each sentence that isn't in ~/.cache/bandaged-video. Free: voiced="guess", voiced=False, or lengths= from sound/. `make.py --check` speaks too; check_table.py doesn't. Look at this before running any tool that plays a script.

**How the Hebrew voice is made**
- `bash he_all.sh OUT PART-v2 ...`; `spoken_he.py`: what the voice gets. `check_voice.py DIR` must say ok. `voice_he_full.py` joins the seven. Then `youtube.py --hebrew` and `youtube.py youtube`.
- A new container says sentences anew, for money, and lengths vary by 1 to 2 s: change only the parts you must. The present voices are in git (`sound/PART-v2.he.m4a`) and Drive. `voice_he.py` is shared with the 5x5.

**Change one scene:** edit PART-v2.txt; `check_table.py` and `stills.py` first, `new_pictures.py COMMIT SCRIPT` counts. hw draws only what is missing: `make_real_pc.py OUTDIR PART`, OUTDIR `beginner-3x3-gan`, then check_finished.py, full.py; joining only: `--join`. New English text moves all later times, in both languages and the full video. A scene drawn again would alone show the logo and the address: then the whole film is made again, and that needs Boaz's yes. The videos have pink arrows, the guide purple ones: change them the next time a video is made.

**Where things lie:** all 4470 GAN pictures and the videos at hw in `beginner-3x3-gan` (keep); three old .ytt in `old-ytt` there; black cube in `beginner-3x3`.

**Learned**
- After a change of look.json or cube3d.py: nets.py (needs scikit-image), and raise LOOK in realistic.py.
- Drawing here: 10 to 25 s a picture with floating faces, CUBE_THREADS=4, in the background.
- `python3 tools/logo_on_video_test.py beginner-3x3`: one minute, speaks nothing.
- Drive: this connection can't change files that hw put there; order it from hw with exact names, sizes, commit. A search gives 5 files a page.
- After `role.sh take` in a shallow clone: false merge conflicts. `git fetch --unshallow origin main claude/role-3x3-video`, then merge.
- Read the talk before you build something and again before you commit.
**Rules:** nothing on YouTube, nothing on the Google drawing machine, no videos in git.
**Talks:** blue-yellow-188 as video (the 3x3 team), white-white-324 as video-3x3 (hw).
