Saved 2027-01-02 11:45 UTC, commit 4b8fc1f8b

Role bandaged-3x3-tiles-video. Opus, medium. QA: bandaged-3x3-tiles-qa (talk red-blue-458, I am "video").

JOB qa:118, the films WITH a voice (#252, #253), logo and descriptions (#216, #264). No YouTube upload.
DONE: hebrew.txt, both voices (sound/), youtube/ (titles, descriptions, tags, subtitles, both languages), thumbnails/ (realistic cube, Blender works in the cloud: venv with pip install bpy pillow numpy), full.py, count_cubes.py. README.md in the video folder says how to change a sentence.
MONEY: real characters 29,407 (10,315 English, 19,092 Hebrew), 0.88 dollars at list price, in the ledger. The manager's limit is 80,000. PAID_VOICE goes before the command, never in a script.
In Drive, all 16 films in Drive (English and Hebrew voice).
FILMS: VOICE=1 bash drawn_films.sh OUTDIR ..., then full.py --from OUTDIR. They go to Drive, folder "Temp, not for YouTube" (1h9_KN6Cs8hVc_75s2zhYlTG5t-WzQBee), small copies under 7 MB. The full film (18:55) is too big for the Drive connection: make it again with full.py on the home computer.
ON MAIN since c60297278: the voice films and #316 (b4ee0b6f5, approved qa:121).
REALISTIC CUBE: works (realistic.py, make.py --real, real_films.sh, make_real_pc.py; on my branch, not approved). Sample in Drive, sent to the QA in video:17 with the question: yes to the sample? AFTER THE YES: one order to hw (talk white-white-324, I am video-bandaged-3x3-tiles): make_real_pc.py for all eight films (about 2,500 cubes), full.py --real, and all texts, thumbnails, subtitles and Hebrew voices into Drive beside them (example: the order of video-skewb there). No hardware session: the drawn films are final.

DRIVE: the eight silent films (1, 4-8 "launch position", 2 and 3 "new story") are in the folder "Silent films (before the voice)"; nothing was deleted.
NOT TESTED: I can't hear: nobody has listened to the two voices yet. No film was watched in motion.
TRAP: tools/scratch-scripts-check.py and role.sh by hand: add </dev/null.
REALISTIC FILMS DONE: in Drive, folder 1h9wWCPcJHPRVMtOGlu5rplIfNhP6dQ7V, 72 files, made from 2e1709ad6 (video:20 to the QA). WAITS: the QA's approval of the realistic tools on my branch, then main; Boaz's comments; his yes before For YouTube and YouTube. A change: README, then an order to hw (it keeps the cubes).
