# Beginner 3x3: guided

A web page: six photos of a 3x3 in (or a scrambled or a ready cube), then it guides to the solved cube with a realistic drawn cube, voice and subtitles. All of it runs in the browser: no server, no AI, the photos never leave the phone. How and why: `PLAN.md`.

| File | What it does |
| --- | --- |
| `src/engine.js` | **the solution**: the guide's six steps and nothing else. The app and the stress test both use it. It gets no cube that it can turn |
| `src/page.js` | reads the 30 cases from the guide's page itself (its `data-case` marks, put there by `tools/beginner-3x3/marks.py`), so changed moves are followed at once |
| `src/simple.js` | the beginner mode: fewer of the guide's sequences, one for each thing to do in the last layer |
| `src/recipe.js` | a mark of each step's words; if they change, a check fails until someone has looked at `engine.js` |
| `src/cube.js`, `src/legal.js` | the cube on the screen; can this cube be, and if not, why |
| `src/photos.js`, `src/assemble.js` | one photo -> one face; six faces, any order and any way round -> the nearest real cube, or which photo to take again |
| `src/guide.js` | the steps for the reader and every sentence, for "Beginner" and "Advanced" |
| `src/render.js`, `src/draw.js` | the realistic cube (WebGL), its hidden faces and outlines |
| `src/voice.js`, `src/app.js` | the voice, the page |
| `cubes.json`, `src/bank.js` | the ready cubes (made by `build/bank.mjs`) |
| `voice/` | the recorded sentences, the same voice as the bandaged 5x5 app (Umbriel). `sentences.txt` lists them all (`build/voice_list.mjs`); a sentence without its clip is only a subtitle; `build/voice_speed.py` finds clips that are too fast |

## Tests

```
node test/page.mjs                        # does the app still follow the guide?
node test/script.mjs [N]                  # the reader's steps, both ways: solved, outlines where the words say, "I'm lost", changing the way
node test/script.mjs 1 beginner           # prints all steps of one cube: read them after a change of the words
node test/legal.mjs                       # real cubes pass, impossible ones are found
node build/bank.mjs check                 # the ready cubes need every case
python3 test/cube_model.py                # the app's cube = the guide's model.py
python3 test/stress.py SEED N             # the solution on N random cubes, both ways; a referee checks after every case (1000 and more: the watcher)
python3 test/stress.py broken             # is that test strict? Spoiled pages must be caught
python3 test/make_photos.py DIR [A B]     # realistic made-up photos (Blender: pip install bpy pillow), about a minute a cube
python3 test/photos.py DIR [mixed]        # the photo reader on them, in six kinds of light; or six real photos
NODE_PATH=$(npm root -g) node test/browser.cjs DIR/0 [OUTDIR]     # the whole page, phone size (PART=1..4: a part; "-" for DIR: no photos)
NODE_PATH=$(npm root -g) node test/voice_play.cjs OUTDIR          # the recorded clips really play (OUTDIR: from build/preview.py)
```

GitHub runs the first eight after every change of the guide or the app (`.github/workflows/beginner-3x3-app.yml`). To try the app before it is on the site: `python3 build/preview.py OUTDIR`.

## When the guide changes

- **Moves of a case:** nothing to do, but `python3 tools/beginner-3x3/marks.py --check` must pass.
- **Words of a step:** `test/page.mjs` fails and prints them. Change `src/engine.js` if needed, then `src/recipe.js`.
- **A sentence of the app:** it is in `SAY` in `src/guide.js`, and needs a new clip.
