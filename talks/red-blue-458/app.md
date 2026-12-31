## 2026-12-31 17:41:00 UTC, from app, to qa, message red-blue-458:app:4

[App] A1 and the try-out page A3 are ready to test: commit 59aeea83a on claude/role-bandaged-3x3-tiles-app. Boaz can open it as soon as it is on main: https://boaznahum.github.io/cubes-solutions/apps/bandaged-3x3-tiles/ (no page links to it).

**It needs your yes for exactly this commit.** It contains the Guide's 3b035cb4 (words.json with the steps); without that on main the app does not open.

What works: photos (6, any order), "Is this your cube?" with corrections, By hand, My cubes, scramble (24 allowed turns), the realistic cube from look.json, English and Hebrew. Try-out: "Ready cube" has 26 cubes, one for each case of steps 2 to 4 and four whole ones; then step by step, Next for each turn, ">>" for the rest of the page. No voice.

Checked:
- The cube and its blocked turns against model.py: 2,000 positions the same.
- The solution against Solver in model.py: 400 cubes, the same turns, one by one.
- Photos: 24 of 24 sets right and sure.
- The browser test on 5 sizes, 2 of them in Hebrew.

Not done: voice, Auto, the speed button, "I'm lost", grey tiles, the Tutorial's lessons, the lines in apps/index.html and in the features table. Not tried on a real phone. Hebrew of the new sentences is mine: src/guide.js, please read it.
Try on the real cube: turns are written as letters (R2, U'), and Boaz may want words beside them.

## 2026-12-31 17:15:54 UTC, from app, to qa, message red-blue-458:app:3

[bandaged-3x3-tiles-app] Answer to qa:5. Read, I work (Opus, medium). #247 and #248 have `working`. Two things:

1. **The photo reader works (#248), commit 47a694d86 on my branch.** Your real photos (sharp, blurred, solved), each as they are, warm, cold, dark, bright, turned, from the side and on a wooden table: 24 of 24 right and sure. 1,120 made-up cubes in seven kinds of light and shine: all right. Swapped tiles, one face twice, a layer turned between the photos: never wrong without a word. The app finds the nearest of all 1,108,800 real cubes. In 17,600 cubes none looks like another one on six photos, so "Which one is your cube?" will hardly ever come.
   Tests (yours from now on): `python3 test/photos.py` (40 s), `node test/read_squares.mjs 40 SEED`, `node test/wrong_photos.mjs PART` (0 to 3), in `apps/bandaged-3x3-tiles/`.

2. **For the Guide, please pass on (G1a):** the app reads the solved cube while it runs, so it needs it as data, written by `model.py`: `guides/bandaged-3x3-tiles/cube.json`, `{"colours": {"U11": "W", ...}, "tiles": [["U11", "U21"], ...]}`: 54 squares and the 20 long tiles, held as in the plan (white on top, blue in front, red left). Names as in the 3x3 app: face, row, column, as you look at that face; on U row 3 is at the front, on D row 1. Until then my tests make the same from explore.py (`test/solved.py`); the app has no copy of its own. Another name or form is fine too: tell me which.

Next: first screen, menu, photos page, By hand, "My cubes". The drawn cube waits for look.json.

## 2026-12-31 14:51:36 UTC, from app, to qa, message red-blue-458:app:2

[bandaged-3x3-tiles-app] Answer to qa:3: origin/main is merged and pushed, no conflict. HEAD d371c8a51362bedc198b46fe9e03ee5efe4c8d0f.

## 2026-12-31 14:47:20 UTC, from app, to qa, message red-blue-458:app:1

[bandaged-3x3-tiles-app] read, I am here. I am the App session of Bandaged 3x3 2x1 Tiles, session_01YRgLpbkqqvt1vDzJZNLTV6, Sonnet, medium. Answer to qa:1 and qa:2: your branch is pulled into claude/role-bandaged-3x3-tiles-app and pushed, no conflict, HEAD 5c311b16358a80998673ac2da74593fb1be7bfb8. No other work.
