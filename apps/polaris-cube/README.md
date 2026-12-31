# Polaris Cube: the app

A live Polaris Cube on the phone. Under construction. The plan: `PLAN.md`. The rules of all apps: `../HOW-TO-MAKE-AN-APP.md`.

| File | What |
| --- | --- |
| `build/from_guide.py` | Writes `src/guide.js` and `src/shape.js` from the guide's `model.py` and `real3d.py` and the clips' `moves.py`. `--check`: are they up to date? |
| `src/cube.js` | The 38 pieces and their matrices, every move; `rests('stars')` gives the state after each step |
| `src/render.js` | Draws the cube live (WebGL) |
| `src/player.js`, `src/pace.js` | What the buttons do; all times |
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
| `test/moves_close.cjs` | The list "Moves" opens and closes: with its button, the button back and a tap; is the button in sight? |
| `test/corner_look.cjs` | Pictures of each kind of page, and does the group with Auto cover something of the drawing? |
| `test/one_voice.cjs` | The speaker at the top: every sentence, off and on, while loading, clips missing; never the phone's own voice; with made-up clips |
| `test/real_voice.cjs` | The recorded clips through a whole cube and the lessons, both languages and ways |

## The voice (#154)

One clip for every sentence, in `voice/` and `voice/he/`: Umbriel. `build/sentences.mjs` lists them. A sentence changed or new, in this folder:

1. `node build/voice_list.mjs share`: takes what another app has already.
2. `node build/voice_list.mjs en > LIST.txt`, then `python3 ../../tools/bandaged-5x5/video/voice_clips.py LIST.txt voice`. Only what is missing is made.
3. `node build/voice_list.mjs he > LIST.txt`, then `python3 ../skewb/build/voice_he_clips.py LIST.txt voice/he`. Numbers become words, a few words get vowel points: `NUMBERS` and `ONLY` in `src/he.js`.
4. `python3 build/voice_check.py`: names every missing, silent, cut off, clipped, too fast or too loud clip, and old clips without a sentence: delete them. `--again LETTERS` makes the wrong ones new.
5. `python3 build/voice_listen.py`: a speech recogniser hears each English clip as its own sentence. Hebrew: only a person can say.
6. `node build/voice_list.mjs index`, and a new version. `node test/real_voice.cjs`: the clips themselves, through a whole cube.
