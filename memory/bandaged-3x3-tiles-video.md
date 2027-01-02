Saved 2027-01-02 10:36 UTC, commit c1867b998

Role bandaged-3x3-tiles-video. Opus, medium. QA: bandaged-3x3-tiles-qa (talk red-blue-458, I am "video").

NOW: qa:118, the films WITH a voice (#252, #253), logo and descriptions (#216, #264). The yes for the voice money is in tools/manager/GOAL.md (Bicube). No YouTube upload. My plan is video:15 in the talk: at most 47,000 characters, 1.50 dollars; report the real characters to the QA after.
STEPS: 1 hebrew.txt (Hebrew of the 160 `text` sentences of part*.txt: English line exactly as in the script with |, then the Hebrew line), `room hebrew` after `voice Umbriel` in the eight scripts, make.py --check. 2 English voice (Umbriel, paid once), Hebrew voice (at most 4 takes). 3 eight drawn films with the voice, the full film with chapters, one Hebrew voice file each. 4 subtitles, titles/descriptions/tags with all links, thumbnails, both languages. 5 realistic pictures: count, order from the hardware session (talk white-white-324); not there: the drawn films are final. Steps 1-4 to Drive Temp and to the QA for testing.
STATE: nothing of it was written at this save, no paid voice used. git log of this folder shows what came after.
COPY FROM: tools/2x2/video (subtitles.py, subtitles_he.py, voice_he.py, voice_he_full.py, full.py, youtube.py, thumb.py, description-he.txt). Here the voice must also say 2.1.1, U F R L B and 3x3 well.
HEBREW WORDS: the app's, src/guide.js and src/lesson.js on its branch: plural "you"; launch position = emdat hazinuk; single corner = hapina habodedet; loop = halulaa.

WAITS FOR THE PUSH: 3284900f8 (#316, "launch position" in scripts, approved qa:116) goes to main only after the guide with #316 (f9124886d) is there: git log origin/main -- guides/bandaged-3x3-tiles, or the QA rings. Push only that state, no unapproved voice work. Then tell the QA.

DRIVE: folder "Temp, not for YouTube" 1h9_KN6Cs8hVc_75s2zhYlTG5t-WzQBee: the eight silent films (1, 4-8 "launch position", 2 and 3 "new story"). Older ones are in its folders "Old story..." and "Old name (home gate)". Nothing deleted.
NOT TESTED: no film was watched in motion, only stills and a picture every 6 seconds. The voice was never tried.
TRAP: tools/scratch-scripts-check.py and role.sh by hand: add </dev/null.
