Saved 2026-12-27 15:50 UTC, commit 0e6f0c07

# Memory of 2x2-video
- Boaz's yes to the sample came through the QA, 2026-12-27 15:46 UTC. Now the four parts in ENGLISH ONLY; no Hebrew voice, and nobody asks Boaz to listen to Hebrew (Boaz first goes over the 3x3's Hebrew). Nothing to YouTube.
- Part 3 (864 pictures, 291.8 s) is ordered on the hw (talk white-white-324, 15:5x UTC), to Drive "2x2/Temp, not for YouTube/part 3". When it is there: look at every fourth frame, no two texts on each other, words "front"/"bottom" free, outlines, sha256, loudness; then tell the QA its length and what I checked. The other three only after the QA has seen part 3, then without waiting between them.
- Next for parts 1, 2, 4: make.py PART.txt --sound, check_voice.py of the 3x3, stills.py, realistic.py --count, commit, order from hw. The end: at least 0.8 s after the last word.
- hebrew.txt: draft of all 97 sentences; "room hebrew" in the scripts leaves each its time (0.3 + 0.085 s a letter). Words as in the app's he.js; an edge is "צלע".
- All scripts compared with the page 845df002: nothing to change.
- Rules of the QA: at least 0.4 s between sentences; voice not faster; no sentence about the advanced sequence.
- After the parts: titles, thumbnails, full video as in the 3x3 (its tools are on main now).
