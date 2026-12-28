# Polaris Cube: the app

A live Polaris Cube on the phone. The plan: `PLAN.md`. The rules of all apps: `../HOW-TO-MAKE-AN-APP.md`.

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
| `test/one_voice.cjs` | Says so when a voice comes in without its test |
