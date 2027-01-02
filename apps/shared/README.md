# Shared code for all apps ("cube infra", #140)

One copy of what every app needs. Only the session "Cube infra" changes it. The rules: [the common page](../../how-to-create-a-cube/HOW-TO-MAKE-AN-APP.md#shared-code-cube-infra).

| File | What | What the app passes in |
| --- | --- | --- |
| `net.js` | one photo -> where the face is, the colour of its squares, and which squares are one long tile | the size (or the fields of the face), how thick the lines are, a finder for faces without black lines |
| `shape.js` | a square seen from the side: its corners, points on it | nothing |
| `light.js` | the colours of six photos: which photo has which centre, in which light; and how far each square is from each colour, also with a lamp's reflection on it | the size (or how many fields, and which is the centre), the six colours |
| `menu.js` | the menu at the start of the first line: the guide, all apps (`apps/index.html`, #159), the release notes, about (#141); "About" names the makers and has the contact line (#161); its words, English and Hebrew, its looks, and Back closes it; the guiding waits behind it | the version, `hold(on)`, its own Pause, and `NOTES` and `ABOUT` from the app's `src/notes.js`; `photos: false` in `ABOUT` if the app takes no photos (#180) |
| `help.js` | "How to use the app" (#226), behind the green "?" beside the menu: its words, English and Hebrew, and its looks; `menu.js` opens it in the panel of the menu. A line is there only when the app has its button | `help: true` in `ABOUT`, or its own lines, `help: [{ en: [name, text], he: [name, text] }]`; in `index.html` the button `#helpBtn` after `#menuBtn`, with its looks |
| `settings.js` | what the reader can turn on and off (#272): the line "Settings", with a gear, in the menu; its switches, their words and looks; the choice is kept on the phone. An app without it has no gear. Test: `test/_settings.cjs APP` (a line in its `EXPLAINS` for the app) | `const set = settings(KEEP, { signs: true }, changed)`, `settings: set` for `menu()`, and it asks `set.now.signs` when it draws; also leave out the sentence that explains the signs; with `shadows: true` (#334, the hidden faces beside the puzzle) `set.sees(FACES)` at every place where the guiding says which hidden faces it draws (`drawing.look` and `drawing.sides` or `.faces`), and at a tap a soft change while the page stands still, as `shadows()` in `apps/redi-barrel/src/app.js`; a sentence that speaks of those faces is left out. Test: `test/shadows.cjs APP` |
| `top.js` | the links at the top of the guiding as icons, with a gear for the settings beside them (#275): compass = I'm lost, round arrow = Start again, arrow = Back, house = Home. The buttons stay the app's own, with their words for a screen reader. Test: `test/_top.cjs APP` | `top({ lost: $('lostBtn'), again: $('again'), back: $('out'), home: $('restart'), settings: set })`, after `menu(...)`; what an app doesn't have is left out |
| `signs.js` | the small signs on pieces (#266): a green tick, a red cross, a lock: `badge(g, [x, y], 'yes', r, alpha)` | on which pieces they stand, and how large: `r` (the 3x3 takes .13 of a piece); a mark with `badge` and `ids` fades like an outline |
| `rolled.js` | the rolling text when the phone is turned (#312): the last sentence gets its place again; not when the reader scrolled back. Test: `test/_rolled.cjs APP` | `stays($('rolled'), $('subtitle'), () => !voice.on)` after the app's own `roll` |
| `click.js` | the sound of a turning layer (#274): nine soft ticks, calculated, no sound files; the switch "Turn sound" with its list is in `settings.js`, on at first, an app without signs gets its gear by it. Design: `how-to-create-a-cube/designs/click-sound/`. Test: `test/_click.cjs` | `const click = clicks(), set = settings(KEEP, { signs: true, sound: click }, changed)`; `click.unlock()` in the tap where it calls `voice.unlock()`; in `play()` of the big cube, for a turn of a layer, not of the whole cube: `click.slide(ms)` before the loop, `click.click(quiet)` once at `f >= CLICK_AT`, `click.stop()` where the turn is broken off. An app plays it only while its voice is on (Boaz, 2027-01-01: "When sound is off, voice is off, the click sound is also off.") |
| `tutorial.js` | the page "Tutorial" (#230) and a lesson over a step, with every way back to the same turn (#267); the small buttons beside the cube. The 3x3 uses it; the Polaris and the Bandaged 3x3 have their own | the lessons: `rows` (name, line, "Try it"), and the functions that its first lines name: `play`, `hold`, `follow`, `ready`, `screen`, `home`; the link on the first screen; "Skip intro". Example: `apps/beginner-3x3/src/app.js`, "The Tutorial" |
| `none.js` | "Which one is your cube?": the line "Your photos are read", the button "None of these" and the page behind it (#145); it makes the pictures fit on the screen | its `screen`, how to hold the cube now, new photos; `words` if the puzzle isn't called a cube |
| `byhand.js` | "Enter your cube" (#188): the page on which the reader enters it by hand, one side at a time: the squares, the colours and how many are missing, one tap back, the small sides, its words and looks | the colours, the sides with their fields and how to turn the cube to each, its check, a function that draws the cube, `keep`, `done`, `leave`; `given` for centres; `words` if its fields aren't squares (#201); `put`, `paint`, `colourOf`, `named`, `turns` if a field is more than one colour or can lie in several ways (#328): each left out, all is as always |
| `marks.js` | the colours of the outline of the piece that moves: pink, with a white line on both sides (#156) | nothing |
| `drawing.js` | what the picture of every puzzle can do: it is drawn again when the phone emptied it; its outlines come, go and flash, its arrows grow, at the reader's pace; which spot was tapped | the app's `Drawing extends Moving` in `src/draw.js`, with its own `show()` and `play()` |
| `gl.js` | the WebGL canvas: its start, its programs and nets, a new one when the phone took it away; colours as light, `rotation` | the app's `Scene extends Canvas` in `src/render.js`: its shapes, its light and what it draws |
| `arrow.js` | how an arrow looks and grows | where the arrows lie: `src/arrows.js` |
| `voice.js` | the recorded voice: one sentence after the other, on or off in the middle, and the time to read it where there is no clip | what to do with each sentence, `voice.time`, `voice.speed`, `voice.held`, and `voice.key` if the clips are listed by other words |
| `cubes.js` | "My cubes" (#20, #43, #46): what the browser keeps of the cubes that were begun (the last one, five without a name, those with a name), and the page with the list, the pencil, the trash and the question | the page `#library` and its looks, how a cube looked at the start, where each stands, how it is drawn and opened. The bandaged 5x5 takes only the page: it keeps every cube from photos, `src/mine.js` |
| `photos.js` | The photos on the first page (#209): a number and a trash at each, and the texts that name them by number. In all apps but the 3x3, which has it in its own files | the looks of `#thumbs`, what stands on a photo (found, take it again), the Hebrew sentences |
| `auto.js` | "Auto", the play mode, and the speed button (#211, #212): the group in the corner under the cube, its words and looks, the break between pages, the phone's screen stays on | its times in `src/pace.js`, what a tap does, when it calls `show`, `rest` and `end`: `apps/PLAY-MODE.md`, the last part |
| `thing.js` | what the reader holds, in the sentences of `help.js` and `auto.js`: "cube", or the app's own word (#329) | only when it isn't called a cube: `thing: { en: 'barrel', he: ['חבית', 'חביות'] }` (one, many; a she-word in Hebrew), to `menu()` and in the `auto` of `new Bar()`. An app that doesn't speak yet gives `menu()` also `voice: false`: then the help says "Sound", not "Voice". The sentences of `byhand.js`, `none.js` and `cubes.js` have their own `words` |
| `bar.js` | the six buttons under the drawing (#140): how each looks at every moment, Pause, Back, >>, the jumps to a step, the open menu; with `auto: { box, PACE }` also Auto and what it does with the other buttons | the pages, `go(i)`, and what Next does in the middle of a page; the buttons themselves and their looks are in `index.html` |
| `link.js` | a link into the app (#219), `#ready=c06&step=2.3&way=advanced`: reads the address, and finds the page where a part of a step begins. The test of the ids and steps: `test/_link.mjs` | which pages belong to a step: `pageOf` in its `src/link.js`; an `id` for each ready cube, which never changes |
| `moves.js` | the button "Moves" and its page (#257): every move as a small picture with its letter, and every way back to the same step. Tests: `test/moves_page.cjs APP`, `test/_moves.mjs` | its letters and the small picture: `src/moves.js` |
| `solid.js` | the solid axis and ring for a turn of the whole cube (#260) | round which axis it turns: `ring` in its `src/arrows.js`; its drawing shows the body |
| `back.js` | "Back" at the top, beside "Home" (#231): one screen back, to where the cube was opened, also after a reload | the button `#out`, its screens, and how each one opens again: `opens` |
| `pace.js` | all times of the guiding | only the times that are other in this app: `pace({ outline: 2000 })` in its `src/pace.js` |
| `assign.js` | every piece has one place: the cheapest way | the costs |

## How an app loads it

- Plain ES modules, as everywhere here: no build step. A file in `apps/NAME/src/` writes `import { x } from '../../shared/FILE.js';`, and GitHub Pages serves both folders.
- **In here only `./FILE.js` is imported,** never something of an app. What belongs to one cube (size, colours, pieces, words) comes in as a parameter.
- The loader at the end of each `index.html` follows every import, so after an update a phone gets the newest shared files too. `test/loader.cjs` checks it.
- **A change here is a change of every app that uses the file:** each one needs its next version number. `tools/app-version-check.py` says so.

**A new app** takes the reader like this, `src/photos.js` of a cube with 4 squares in a row and black lines between them:

```js
import { reader } from '../../shared/net.js';
export const { findFace, readFace } = reader({ n: 4, around: 9, spot: .23, edge: .016, worst: 7, between: true, points: [3, .07] });
```

- `findFace(image)` -> `{q, sure}`, the four corners; `readFace(image, q)` -> `{squares}`, row by row. An image is `{data, w, h}`, RGBA. What each number means stands above `reader` in `net.js`; the two apps have tried theirs, a new cube must try its own.
- Then `src/assemble.js`: `colourReader({ n, plain, middle })` from `light.js`, with the app's own pieces. The 3x3's is the example.
- **It brings:** its size, its six colours, its pieces, its words, its sets of photos with the answers, and its own `test/qa.py`: `all.py` then runs it by itself.
- **Another face than a grid of squares** (a Skewb: a diamond and four triangles): in place of `n` the app gives `fields`, the middle of each field, and `dark`, the places of black lines with the fields beside them, all from 0 to 1 across and down the face. Then `spot` and `points` are parts of the whole face, not of one square. `colourReader({ fields: 5, centre: 0, plain, middle })`: how many fields, and which one is the centre. The example is `test/fields.mjs`. The outline of the face must still be a square.
- **Which face is it?** The reader only says which photo has which colour in its middle. What that means, the app decides: on a Skewb the centres change places, so its corners must tell.
- **The menu:** `menu({ version: VERSION, notes: NOTES, ...ABOUT, hold })` in `src/app.js`, a `src/notes.js` like the 3x3's, and in `index.html` the button `#menuBtn` beside `#version` in `.crumb > .home`, with its one line of looks. The language is that of `<html lang>`.
- **The voice:** `import { LOADING, Voice } from '../../shared/voice.js'` in `src/app.js`, and `src/pace.js` like the 3x3's. How the moves of a cube are spoken stays in the app: `src/voice.js`, for `build/voice_list.mjs`.
- **The drawing:** `src/draw.js`, `src/render.js` and `src/arrows.js` like the 3x3's: the shape of the puzzle, its light, its turns and the kinds of its arrows are its own, the rest comes from `drawing.js`, `gl.js` and `arrow.js`.
- **"My cubes":** `store({ key, start, copy })` and `myCubes({ T, show, list, draw, open, call, remove, lasts })` like the 3x3's `src/app.js`, and in `index.html` its section `#library` with the looks of `.own`, `.pick` and `.naming`. Never change `key`: the readers' cubes are under it.
- **Not shared yet:** the rolling text and the page itself (`go`). Until then copy them from the 3x3 app, with the same file names and ids.

**What stays in the app:** putting the pieces together (`src/assemble.js`), because each cube has its own pieces, and what the reader is told.

## Tests

```
python3 apps/shared/test/all.py                       # before every push: the shared tests in every app, then all tests of every app, of THIS checkout
python3 apps/shared/test/all.py --photos beginner-3x3=DIR --photos bandaged-5x5-step2=DIR      # with the sets of photos (the README of each app says how to make them)
python3 apps/shared/test/all.py --only shared         # the shared tests alone, half a minute; or the name of an app; or part of a test's name
python3 apps/shared/test/all.py --root DIR            # another checkout, for example origin/main: was a test wrong before the change too?
```

**Code is only moved, or a reader is changed?** `tools/cube-infra/same_reader.py OLD APP FOLDER...` compares two versions number by number. `tools/cube-infra/same_cubes.cjs OLD_CHECKOUT [APP]` does it for "My cubes". `tools/cube-infra/same_buttons.cjs OLD_CHECKOUT [APP]`: a reader who taps at random, at every moment, for the buttons under the drawing. `tools/cube-infra/same_drawing.cjs OLD_CHECKOUT [APP]` compares the drawing of two versions picture by picture: outlines, arrows, turns, taps, the canvas taken away. `tools/cube-infra/shine_faces.py` and `shine_try.mjs` measure photos with a reflection (#139) in a minute. `tools/cube-infra/voice_hangs.cjs` tries the voice in a browser with a clip that hangs (#207).

`test/_auto.cjs APP` (Auto and the speed, #211, #212) takes about 6 minutes, so each app's `qa.py` runs it in four parts. It takes the list of tests from each app's own `test/qa.py`, so a new test there is run here too. A shared test is a file in `test/`; it gets the app's folder name and runs once for each app. `NODE_PATH` is set by `all.py`; by hand: `NODE_PATH=$(npm root -g) node apps/shared/test/loader.cjs beginner-3x3`.
