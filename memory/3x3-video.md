Saved 2026-12-27 14:51 UTC, commit 2ff406b

# 3x3 video: memory, 2026-12-27, about 14:55 UTC, at the closing

**Finished (#110).** Eight 3x3 videos (full 25:19, seven parts), English and with a Hebrew voice, are in Drive, "3x3/Temp, not for YouTube". The QA said yes to all. All work is on main. Nothing is in work.

**Waits for Boaz:** hearing a few minutes of a Hebrew video (voices only measured, nobody has listened), and a yes to YouTube. Boaz's list: tools/beginner-3x3/video/UPLOAD.md. #110 stays open, only Boaz closes it.

**After the yes to YouTube**
1. Names in tools/drive_videos.py ("4 Step 3, the second layer", PART-v2); files to "3x3/For YouTube", names as in HOW-TO-MAKE-A-GUIDE.md, section 8 (without "3x3 v2"; hw moves them).
2. The links on the guide: the 3x3 QA orders it.
3. Tell hw that the pictures may go. Until then hw keeps all 4552 pictures and the joined videos.

**Change one Hebrew sentence** (folder tools/beginner-3x3/video)
1. Try wordings: `python3 ../../bandaged-5x5/video/voice_he_try.py "sentence" ...` gives the seconds. Umbriel's length for the same words varies by 1 to 2 s.
2. Put it in hebrew.txt (`|` = new line). `bash he_all.sh OUT PART-v2 ...` makes voice and subtitles and names faults. A sentence must end before the next subtitle, and never into a turn.
3. `python3 check_voice.py DIR` must say ok; `python3 youtube.py --hebrew`; `python3 youtube.py youtube` writes the subtitles again.
4. The new voice into its folder in Drive (new file first, then the old one to the trash; only voices this role made). Then an order to hw: the full voice from the seven, the .ytt of that part and of the full one, the two videos with the Hebrew voice.

**The voices are said anew in a new container** (the cache was only here), so every sentence may get another length: change only the part you must, and check it again. The final voices themselves are in Drive.

**Change one English sentence:** the text in PART-v2.txt, the voice in sound/ (README.md there); times move, so all that comes after it changes in both languages, and the full video.

**Change one scene:** edit PART-v2.txt; `new_pictures.py COMMIT SCRIPT` counts the new pictures. `meanwhile shadows on/off` or `meanwhile picture ...` changes something while the voice speaks, so no time moves. hw draws only what is missing: `make_real_pc.py OUTDIR PART`, then full.py, then check_finished.py. Joining again: `make_real_pc.py --join`.

**Where things lie:** English voices in sound/ (git), Hebrew voices in Drive (one per folder), pictures and joined videos on the computer at home (hw), small copies for the QA in Drive. Versions "don't use" in the folder of the small copies.

**Didn't work / learned**
- Files over 10 MB can't be read from the cloud: small copies.
- The full Hebrew voice made in the cloud was too poor (26 kb/s): hw joins it from the parts' voices.
- The quiet between sentences wasn't the fault, voices running on past the next subtitle were.
- ffmpeg gave the first frame twice: check_finished.py uses passthrough.
- The guide's own picture of part 2 stays as it is (#184 is about it).
**Rules:** nothing old in Drive deleted, nothing on YouTube, nothing on the Google drawing machine.
**Talks:** blue-yellow-188 as video (the 3x3 team), white-white-324 as video-3x3 (hw).
