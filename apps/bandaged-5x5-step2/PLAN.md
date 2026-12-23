# Step 2 helper: the plan

An app for the bandaged 5x5. You photograph the cube, and it guides you through **step 2 (the long tiles up)** by the recipe in the guide, with voice and subtitles.

**State (2026-12-24): plan only, nothing built.** Boaz's answers to "Questions" below come first.

## What Boaz asked for

1. Take a picture of the cube, or upload one.
2. The cube only needs step 1 done (the yellow layer). The rest can be mixed.
3. The faces can come in any orientation. The app works out the layout.
4. Help with step 2, step by step, showing how it follows the recipe.
5. It pauses where the reader has something to do. The reader can also pause at any time.
6. A real voice, text and subtitles.
7. No AI while it runs.
8. Only rules that are in the guide. No cheating.
9. When step 2 of the guide changes, the app follows.
10. The app and the stress test use the same solution code.
11. Its own folder, built like a proper code project.

## Where it runs: the phone's browser, no server

It is a web page on the site we already have (GitHub Pages), under `apps/bandaged-5x5-step2/`.

| | In the browser (recommended) | On Fly.io |
|---|---|---|
| Cost | nothing | a server to pay for |
| Photos | never leave the phone | are sent to a server |
| Upkeep | none | updates, restarts |
| Speed | starts at once | may have to wake up |

Nothing here needs a server: reading six photos and following 22 sequences is light work for a phone. Fly.io makes sense only if we later want to store cubes or photos.

## The parts

```
the guide's page (step 2)
      |  build_rules.py
      v
  rules.json ----> engine.js <---- where the long tiles lie
                    |      |
              the app      the stress test
     (photos, drawing,     (many cubes, and a referee
      voice, pauses)        that checks every case)
```

```
apps/bandaged-5x5-step2/
  PLAN.md  README.md
  index.html  style.css
  src/engine.js       the recipe: THE solution code, used by the app and by the test
  src/cube.js         the cube on the screen: turns, where the tiles lie
  src/photos.js       a photo -> 25 colours + long tiles
  src/assemble.js     six faces in any orientation -> one cube
  src/guide.js        what is said and shown, pauses, back, repeat
  data/rules.json     made from the guide's page, never by hand
  voice/              sound clips, made in advance, one for each sentence
  build/              build_rules.py, build_voice.py
  test/               the tests below
```

## The rules: `rules.json`, made from the page

- `build_rules.py` reads step 2 of `guides/bandaged-5x5/index.html`. Each picture there already carries its rule as data: colour, source tile, free slot, purple slot, red outlines, moves. The file also gets the titles, the texts and each picture's name.
- **Not `algs.json`.** It holds 45 step 2 sequences, but only 22 are on the page (11 cases and their mirrors). The other 23 are old rules, so an app that read it would cheat.
- The words that the data doesn't explain are written down once, in the engine:
  - Only the 8 edge-half long tiles count.
  - A slot is free when no long tile stands in it. One lying flat on yellow with its end above it doesn't count.
  - A red outline is occupied only by a tile that lies in exactly its two squares.
- The four loops are only words on the page. `rules.json` keeps a fingerprint of that text. If the recipe's text changes, the build stops until someone has compared the engine with it.

## The engine: the one solution both use

It does what the recipe says and nothing more:

1. Colour: green, then blue, then grey.
2. Side in front: four (`y`).
3. `Dw`: four positions.
4. Every source in front: is cyan free, purple as drawn, red empty?
5. It fits: give the case and its moves. Then start again from green.

**It can't cheat, because of what it is given:** `rules.json`, and the places of the 8 long tiles as the reader sees them. It gets no cube to try moves on, no search and no list of solutions. If nothing fits, it says so. It never invents a move.

- **Several cases fit:** it takes the first one in the recipe's order, then the lowest number. It doesn't look for a shorter way.
- **Cases 1 and 3:** their titles say "the opposite is occupied", so the app plays them only then. The step 2 session checked that the page always finishes both with this condition and without it.

Today the recipe is coded twice: in `tools/bandaged-5x5/step2_robot.py` (class `Robot`) and in `guides/bandaged-5x5/solve_test.py` (`step2`). `engine.js` replaces the `Robot` in the stress test. `solve_test.py` can stay as an independent second opinion.

## Is the stress test cheating today? No, but it is too lenient

Checked 2026-12-24 on `main` 24d605d, with the page broken on purpose:

| The page | Result on 500 new cubes |
|---|---|
| as it is | 500 finish |
| case 1 taken out | 25 go in a circle |
| red outlines taken out | 423 blocked |
| **case 3 with wrong moves (`Fw d2 Fw'`)** | **492 still finish** |

- The robot sees only the page's data and where the tiles lie. A blocked turn counts as failed.
- **Hole 1:** the test looks only at the end. A wrong case passes almost unnoticed, because other cases repair the damage.
- **Hole 2:** it reads the data behind the pictures, not the pictures. A wrong drawing with the right data would pass.
- **Hole 3:** the automatic check on GitHub doesn't run the robot, only `solve_test.py`.
- **Not run yet:** the watcher's last big run (34,000 of 34,000 finished) was on 021f103. The page's data changed after it.

**The new test** (the watcher session agrees with the referee):
1. **A referee after every case**, in Python with `model.py`, apart from the engine. Was a turn blocked? Is yellow whole? Did the case do what the page promises?
   - Green: the orange tile is in the cyan slot, and no tile came down.
   - Blue, and case 11: nothing went up or down.
   - Case 10: orange up, purple down.
2. **Broken pages on purpose**, as in the table. Each must be caught. This tests the test.
3. **The drawn outlines** are compared with the data.
4. **The same cubes as before:** Python makes them from the same seeds and calls the engine once for a whole run. The result files keep their format, so old and new runs can be compared.
5. **Every position** a real cube can reach (3,786,730): `step2_every_way.py`, as now.
6. The big runs stay the watcher's job.

## From photos to the cube, without AI

1. **Six photos**, one of each face, in any order and any orientation. One button opens the camera, one uploads.
2. **Find the face** and straighten it. If the corners are wrong, drag them with a finger.
3. **Read the 25 squares.** The six centres show how each colour looks in this light. Each colour must come out 25 times, which helps to tell red from orange.
4. **Find the long tiles:** no black line between two squares. There must be 16, and 8 of them are the ones step 2 needs.
5. **Put the cube together.** The centre says which face it is. All 4096 ways to turn the six faces are tried, and only a way in which every piece is real stays.
6. **Show the cube.** "Is this your cube?" A wrong square is fixed with a tap.
7. **Check that yellow is done.** If not, the app sends the reader to step 1.

Point 5 is tested (`tools/bandaged-5x5/faces_any_way_round.py`, 5000 simulated cubes, step 1 done, read without mistakes): 4990 had exactly one way. The other 10 had two ways, but the 8 long tiles lie in the same places in both. So the reader never has to say which way a face was held.

**The biggest risk is points 2 to 4:** shadows, reflections, red against orange. Only real photos can test that, so it comes before the guiding (part 2 below).

## Guiding the reader

For each case:
1. **Hold:** "Green. Turn the whole cube once, `y`: the right face comes to the front." *Waits.*
2. **`Dw`:** "Turn the bottom two layers once." *Waits.*
3. **Why it fits:** the source in orange, cyan free, purple, red empty, in the guide's colours on the reader's own cube, next to the guide's picture of the case.
4. **The moves, one at a time**, each with an arrow. *Waits after each.*
5. **"Your cube now looks like this."** The buttons are "Yes" and "No, mine is different". After "No": go back, or take new photos.
6. "3 tiles left. Start again from green."

- Buttons: **Next**, **Back**, **Repeat**, **Pause**. Voice on or off.
- The subtitle is always the sentence the voice reads.
- Hidden faces float next to the cube, as in the guide.

**The voice** is recorded in advance, with the voice of the videos (`af_heart`). The sentences are a fixed set, built from the cases and turns. That voice is made by an AI program on our side, once; the app only plays the clips.

## When step 2 changes

1. **On every push** that touches the guide or the app, GitHub builds `rules.json` again and compares. If it is out of date, a sentence has no sound, or a test fails, the check fails and GitHub emails Boaz.
2. **The fix:** run the build. New cases, moves and texts need no code. Only new sentences are recorded.
3. **A change in the recipe itself** stops the build until the engine is changed too.
4. **The app protects the reader:** when it opens, it compares its rules with the live page. If they differ, it says that the guide has changed and links to it. It doesn't guide by old rules.
5. The step 2 session's list of checks before a push gets one more line: build the app.

## The order of work

Each part ends with something Boaz can try.

1. **Rules, engine and the new test.** Done when the engine finishes the watcher's cubes, the referee has no complaint and every broken page is caught.
2. **Photos.** Done when Boaz's own photos, in different light, give the right cube.
3. **Guiding, on the screen only.** Done when Boaz solves step 2 on his cube with it.
4. **Voice and subtitles.**
5. **Following the guide** (the GitHub check), and a link from the guide's step 2.

The guide's step 2 waits for Boaz's final confirmation. Parts 1 to 3 can start before it, because the rules are built from the page. The voice (part 4) is better after it.

## Questions for Boaz

1. **Where:** in the browser on the existing site, without Fly.io? *(suggested: yes)*
2. **The search:** the recipe looks through up to 16 positions for each colour. Should the app go straight to the position that fits, or stop at each one and say why it doesn't fit? *(suggested: straight there, with a button "Show the search")*
3. **Language:** English first, and Hebrew later when its voice is chosen? *(suggested: yes)*
4. **Photos for the tests:** six photos, one of each face, of the cube with step 1 done. Later two more sets in other light.
