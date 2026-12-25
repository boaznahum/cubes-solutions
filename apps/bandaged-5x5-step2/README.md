# Bandaged 5x5, step 2: guided

A web page: six photos of the cube in, then it guides through step 2 of the guide with pictures, voice and subtitles. All of it runs in the browser: no server, no AI, the photos never leave the phone. How and why: `PLAN.md`.

| File | What it does |
| --- | --- |
| `src/engine.js` | **the solution**: the guide's recipe and nothing else. The app and the stress test both use it |
| `src/page.js` | reads the cases from the guide's page itself, so a changed case is followed at once |
| `src/recipe.js` | the mark of the recipe's words; if they change, the check fails until someone has looked at `engine.js` |
| `src/cube.js` | the cube on the screen: turns, blocked turns, where the long tiles lie |
| `src/photos.js`, `src/assemble.js` | one photo -> one face; six faces, any order and any way round -> one cube |
| `src/guide.js` | the steps and every sentence, for "Step by step" and "Advanced" |
| `src/words.js`, `src/he.js` | the language: the code has its texts in English, and `he.js` has the Hebrew of each. `?lang=he` opens the page in Hebrew; the button עברית / English changes it, and the choice is kept |
| `src/draw.js`, `src/voice.js`, `src/app.js` | the drawing, the voice, the page |
| `cubes.json`, `src/bank.js` | the ready cubes to choose from (made by `build/bank.py`: add a cube there); the app solves them live |
| `voice/sentences.txt` | every sentence, for the recorded voice (made by `build/voice_list.mjs`). A sentence without a clip is only a subtitle, never the phone's own voice, so make the clips before an update. Clips that aren't used any more stay for one update. Hebrew: `voice/he/`, the same way (`node build/voice_list.mjs he`) |

## Tests

```
node test/page.mjs                        # does the app still follow the guide?
node test/lost.mjs                        # "I'm lost": from every look it offers, the rest leads to the end
node test/hebrew.mjs                      # is there Hebrew for every text, and can every sentence be spoken?
node test/bank.mjs                        # the ready cubes: solved, and together they use every case
python3 test/cube_model.py                # the app's cube = the guide's model.py
python3 test/stress.py SEED N OUT.txt     # the solution on N random cubes; a referee checks after every case (big runs: the watcher)
python3 test/stress.py broken             # is that test strict? Spoiled pages must be caught
python3 test/photos.py DIR or six photos  # the photo reader (DIR: from tools/bandaged-5x5/video/tap_page_photos.py)
NODE_PATH=$(npm root -g) node test/browser.cjs [OUTDIR] [six photos]     # the whole page, phone size (PART=1..5: a part)
NODE_PATH=$(npm root -g) node test/hebrew.cjs [OUTDIR]                   # the page in Hebrew: right to left, no English left, the moves not turned round
NODE_PATH=$(npm root -g) node test/one_voice.cjs [OUTDIR]                # only the recorded voice: the list of clips late, slow, never there, or with holes
NODE_PATH=$(npm root -g) node test/list.cjs [OUTDIR]                     # seven screen sizes: the newest case is always seen above the buttons
NODE_PATH=$(npm root -g) node test/turning.cjs SHEET.png [CUBE] [CASE]    # a sheet of pictures: the orange outline while a case is turned (both counted from 0)
node test/light.mjs [six photos, raw]      # the same photos in other light: warm, cold, dark, bright
```

GitHub runs all but the last six after every change of the guide or the app (`.github/workflows/bandaged-5x5-step2-app.yml`).

## When step 2 changes

- **A case, its outlines or moves:** nothing to do. New titles or moves: `node build/voice_list.mjs > voice/sentences.txt`, make the missing clips, `node build/voice_list.mjs index`. Then `python3 build/voice_speed.py` shows the clips that are spoken too fast.
- **A new or changed text:** its Hebrew in `src/he.js` (`test/hebrew.mjs` says what is missing), and its clip in both languages.
- **`test/bank.mjs` fails:** a ready cube is solved with other cases now. Look if its name still fits, and put the new cases in `build/bank.py`.
- **The recipe's words:** `test/page.mjs` fails and prints them. Change `src/engine.js` if needed, then `src/recipe.js`.

`python3 build/preview.py OUTDIR` makes a copy that stands alone, for a private artifact.

To try it here: `python3 -m http.server` in the repository, then open `/apps/bandaged-5x5-step2/`.
