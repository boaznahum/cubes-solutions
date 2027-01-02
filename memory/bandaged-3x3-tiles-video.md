Saved 2027-01-02 10:58 UTC, commit b4ee0b6f5

Role bandaged-3x3-tiles-video. Opus, medium. QA: bandaged-3x3-tiles-qa (talk red-blue-458, I am "video").

JOB qa:118, the films WITH a voice (#252, #253), logo and descriptions (#216, #264). No YouTube upload.
DONE, on my branch (29c7b0b4c and later), not approved yet, so not on main: hebrew.txt, both voices (sound/), youtube/ (titles, descriptions, tags, subtitles, both languages), thumbnails/ (realistic cube, Blender works in the cloud: venv with pip install bpy pillow numpy), full.py, count_cubes.py. README.md in the video folder says how to change a sentence.
MONEY: real characters 29,407 (10,315 English, 19,092 Hebrew), 0.88 dollars at list price, in the ledger. The manager's limit is 80,000. PAID_VOICE goes before the command, never in a script.
SENT to the QA for the test, all 16 films in Drive (English and Hebrew voice).
FILMS: VOICE=1 bash drawn_films.sh OUTDIR ..., then full.py --from OUTDIR. They go to Drive, folder "Temp, not for YouTube" (1h9_KN6Cs8hVc_75s2zhYlTG5t-WzQBee), small copies under 7 MB. The full film (18:55) is too big for the Drive connection: make it again with full.py on the home computer.
NEXT: 1 the QA tests. 2 after approval: push to main, and the realistic cube: realistic.py and make.py --real (model: tools/2x2/video), 5,349 cube pictures, 2,977 with --half; a short sample first; order from the hardware session (talk white-white-324), only final sentences.

WAITS FOR THE PUSH: 3284900f8 (#316, "launch position", approved qa:116) goes to main only after the guide with #316 (f9124886d) is there: git log origin/main -- guides/bandaged-3x3-tiles, or the QA rings. The voice work is on top of it and is not approved.
DRIVE: the eight silent films (1, 4-8 "launch position", 2 and 3 "new story") are in the folder "Silent films (before the voice)"; nothing was deleted.
NOT TESTED: I can't hear: nobody has listened to the two voices yet. No film was watched in motion.
TRAP: tools/scratch-scripts-check.py and role.sh by hand: add </dev/null.
