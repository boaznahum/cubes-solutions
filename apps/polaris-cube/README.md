# Polaris Cube: the app

A live Polaris Cube on the phone. The plan: `PLAN.md`. The rules of all apps: `how-to-create-a-cube/HOW-TO-MAKE-AN-APP.md`.

| File | What |
| --- | --- |
| `build/from_guide.py` | Writes `src/guide.js` and `src/shape.js` from the guide's `model.py` and `real3d.py` and the clips' `moves.py`. `--check`: are they up to date? |
| `src/cube.js` | The 38 pieces and their matrices, every move; `rests('stars')` gives the state after each step |
| `src/render.js` | Draws the cube live (WebGL) |
| `src/player.js`, `src/pace.js` | What the buttons do; all times |
| `src/album.js` | The photos on the first screen: number, trash icon, the four dots, the line that says how far it is |
| `src/photos.js`, `src/find.js` | A photo -> where the side is, and the colours of its 13 fields |
| `src/assemble.js` | Six sides, any order, any way round -> the cube, or the few that fit, and the fields that were hard to read |
| `src/notes.js`, `src/version.js` | What the menu says; the version |
| `test/player.mjs` | The buttons: `node player.mjs` |
| `test/page.cjs` | The page and its menu on phone sizes |
| `test/rests.py` | `src/cube.js` against the clips' `moves.py`, all 38 matrices after each step |
| `test/look.cjs` | The live cube beside Blender's pictures of the clip |
| `test/qa.py` | All tests at once, with `live` also the page on the site; `test/qa_last.json`: what was tested last |
| `test/comments.cjs` | One test for each issue of the app |
| `test/first_look.cjs` | Pictures of the first screen, "About" and the two lists of apps, to look at |
| `test/site.cjs`, `test/live.cjs` | The page as a reader sees it, on four screens |
| `test/update.cjs` | A new version comes while a browser still keeps the old files |
| `test/stress.py` | Many mixed cubes against `model.py`; `broken`: does it find crude mistakes? |
| `../shared/test/_auto.cjs polaris-cube` | Auto and the speed (#211, #212), in the app itself |
| `test/photos.mjs`, `test/photos_all.sh` | Photos in every kind of light, real and drawn, against the true cube; `photos_all.sh` runs the kinds side by side |
| `test/photo_page.cjs`, `test/photo_look.cjs` | Six photos in the whole page; its pages on one screen size and in one language (`few_turns.mjs` draws photos that fit more than one cube) |
| `test/find_tilted.mjs`, `test/photo_say.mjs` | Is the side found in a tilted photo? What the reader sees in the real photos |
| `test/moves_close.cjs` | The list "Moves" opens and closes: with its button, the button back and a tap; is the button in sight? |
| `test/corner_look.cjs` | Pictures of each kind of page, and does the group with Auto cover something of the drawing? |
| `test/new_26.cjs` | The icons at the top, the click of a turn, the smooth zoom (from Step 2 to 3 the puzzle really turns to the new view: `look()` in `src/draw.js`), the locks that go with their star; `ONLY=` one of them, OUTDIR: pictures |
| `test/fours.mjs`, `test/fours_look.cjs` | Step 3, "Part 1 of 2": said when its four begin, and true; pictures of it |
| `test/like_2x2.cjs` | Back above the ready cubes; the 8 corners flash in Step 1 |
| `test/one_voice.cjs` | The speaker at the top: every sentence, off and on, while loading, clips missing; never the phone's own voice; with made-up clips |
| `test/real_voice.cjs` | The recorded clips through a whole cube and the lessons, both languages and ways |

## The photos (#236)

`find.js` looks for the side by its 20 lines and 13 even fields, because the puzzle has no black lines and its white side can lie on a white table. `assemble.js` tries the colours in one light for all photos, a light for each photo, and lamp shine. The first photo is the front.

- It never takes a cube without a word when another one fits nearly as well: the reader chooses, or the doubtful pieces have a pink frame.
- Two centres with lamp shine at once: about half are read right. The others ask for new photos, or show a cube with pink frames. The test's limit for this one kind is one half, for the others three quarters.
- A big lamp over most of every side (#255): 9 of 16 were read right, 4 asked for new photos, 3 showed another cube with a warning. Here the test only demands that no wrong cube comes without a warning.

## The voice (#154)

One clip for every sentence, in `voice/` and `voice/he/`: Umbriel. `build/sentences.mjs` lists them. A sentence changed or new, in this folder:

1. `node build/voice_list.mjs share`: takes what another app has already.
2. `node build/voice_list.mjs en > LIST.txt`, then `python3 ../../tools/bandaged-5x5/video/voice_clips.py LIST.txt voice`. Only what is missing is made.
3. `node build/voice_list.mjs he > LIST.txt`, then `python3 ../skewb/build/voice_he_clips.py LIST.txt voice/he`. Numbers become words, a few words get vowel points: `NUMBERS` and `ONLY` in `src/he.js`.
4. `python3 build/voice_check.py`: names every missing, silent, cut off, clipped, too fast or too loud clip, and old clips without a sentence: delete them. `--again LETTERS` makes the wrong ones new.
5. `python3 build/voice_listen.py`: a speech recogniser hears each English clip as its own sentence. Hebrew: only a person can say.
6. `node build/voice_list.mjs index`, and a new version. `node test/real_voice.cjs`: the clips themselves, through a whole cube.
