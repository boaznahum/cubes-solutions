Saved 2026-12-27 17:08 UTC, commit 8066da7e

# 3x3 video: memory, 2026-12-27, about 17:10 UTC, at the closing

**Finished (#110).** All English 3x3 videos drawn again with the GAN cube (parts 1 to 7, full video 25:19), in Drive "3x3/Temp, not for YouTube/3x3 GAN", big and ", small". The QA said yes to all; the full video itself it did not watch (hw's check and byte comparison). The 16 thumbnails show the GAN too, in git and in Drive ("3x3 v2, for YouTube when Boaz says so"). Everything is on main, nothing is in work. Nothing on YouTube.

**Waits for Boaz**
- His review of the Hebrew: he listened to part 2 and found many faults (the QA told me, 2026-12-27). No Hebrew voice is uploaded before it is done and repaired.
- His yes to YouTube. His list: tools/beginner-3x3/video/UPLOAD.md. #110 stays open, only Boaz closes it.

**When his Hebrew review is there**
1. Repair the sentences in hebrew.txt (`|` = new line). Try wordings: `python3 ../../bandaged-5x5/video/voice_he_try.py "sentence" ...` gives the seconds; Umbriel's length for the same words varies by 1 to 2 s. A sentence ends before the next subtitle, never in a turn.
2. `bash he_all.sh OUT PART-v2 ...` makes voice and subtitles; `python3 check_voice.py DIR` must say ok; `python3 youtube.py --hebrew`; `python3 youtube.py youtube`. In a new container the voices are said anew, so change only the parts you must; the present ones are in Drive.
3. New voice into its Drive folder (new file first, then the old to the trash, only voices this role made). Order to hw: full voice from the seven, .ytt files, and the videos "with the Hebrew voice" **on the GAN pictures** (files_for_drive.py; the present ones show the black cube and have the one-frame flash of the shadow at 198.77 s in part 3).

**After the yes to YouTube:** names in tools/drive_videos.py; files to "3x3/For YouTube" named as in HOW-TO-MAKE-A-GUIDE.md section 8 (hw moves them); links on the guide: the QA orders it; then tell hw which pictures may go.

**Change one scene:** edit PART-v2.txt; `check_table.py` and `stills.py` (also `--real CUBES_DIR 5 12+20`) first, `new_pictures.py COMMIT SCRIPT` counts. hw draws only what is missing: `make_real_pc.py OUTDIR PART`, OUTDIR `beginner-3x3-gan` on the computer at home, then check_finished.py, full.py. Joining only: `--join`. An English sentence: text in PART-v2.txt, voice in sound/; all times after it move, in both languages and in the full video.

**Where things lie:** all 4470 GAN pictures and the videos at hw in `beginner-3x3-gan` (keep: the Hebrew needs them); black cube in the old folder `beginner-3x3`; English voices in sound/ (git); Hebrew voices in Drive.

**Learned**
- After a change of look.json or cube3d.py: run nets.py (needs scikit-image), and raise LOOK in realistic.py.
- Drawing here takes about 10 to 25 s a picture with floating faces: CUBE_THREADS=4, and in the background; finished pictures are kept.
- `make.py --check` speaks the voice anew when it isn't cached; check_table.py uses the saved lengths.
- Floating pieces fade in and out (`strength`), the shadow on the table too (`on_table`).
- Files over 10 MB can't be read from the cloud: small copies.
**Rules:** nothing old in Drive deleted, nothing on YouTube, nothing on the Google drawing machine.
**Talks:** blue-yellow-188 as video (the 3x3 team), white-white-324 as video-3x3 (hw).
