# What a cube must have

**Last commit scanned:** `976a492b`, 2027-01-01

(Say "sync the capabilities" to scan all commits since then: [`SYNC-CAPABILITIES.md`](SYNC-CAPABILITIES.md). Only that sync changes this line.)

**The one list, for every cube: guide, app, videos** (Boaz, 2027-01-01, #269). A new cube begins with all of it. "Check the 3x3" compares a cube with it: [`CHECK-A-CUBE.md`](CHECK-A-CUBE.md).

- **A feature or a bug of Boaz that is for all cubes gets its line here at once,** from the manager; infra adds what else is relevant (`rules/issues.md`). With the issue's number.
- **Only what, not how.** How it is made is in [the guide's file](HOW-TO-MAKE-A-GUIDE.md), [the app's](HOW-TO-MAKE-AN-APP.md) and [the videos'](HOW-TO-MAKE-A-VIDEO.md). No second list stands beside this one.
- **A feature that the Designer made links to its folder** (Boaz, 2027-01-01: "Capabilities are linked to a design and implementation MD"; "Every feature have a folder with the designer documents"): `([design](designs/NAME/DESIGN.md), [how to build it](designs/NAME/IMPLEMENTATION.md))` at the end of the feature's name. Who builds or checks that feature in a cube reads both first: [`designs/`](designs/README.md). The Designer writes them, and the line, after Boaz's yes.
- **Is it there already?** For the apps the cells of the table say it. For the guides and videos the issue of each guide says what is missing ([`TODO.md`](../TODO.md)).

## The guide

| A guide must have | How it is checked |
| --- | --- |
| Every sequence of the page in the `CHECKS` of `model.py` | `python3 model.py` in its folder |
| The story first: every step with its start and its goal; cases in the order to try | by eye |
| Each step: goal, matters / doesn't matter, goal picture, cases before and after, recipe | `tools/guide-rules-check.py`, and by eye |
| Every special case with an example in pictures; a program solves many mixed puzzles by the page's own rules | a script in `tools/<guide>/`, as `tools/polaris-cube/all_cases.py` |
| First say and show what the moves will do, then the moves | by eye |
| Only the reader's words: nothing about the model, the checks or Boaz; the names of the layers with their colour | `tools/guide-rules-check.py`, and by eye |
| Credit under the title, contact line, the line that asks for comments | `tools/guide-rules-check.py`, `tools/contact.py` |
| Contents box, and never more than 2 phone screens to the next "↑ Contents" | `tools/guide-check.py`, `tools/contents-links.js` |
| The logo in the top line and on both cheat sheets; a tap shows it big (#214) | `tools/cube-infra/logo_tap.cjs` |
| Pictures from the model, one point of view, "front" written, grey for what doesn't matter | `tools/guide-rules-check.py`, and by eye |
| Shadow faces wherever a hidden face matters for the moves of the picture | by eye |
| Arrows where the movement is hard to see; arrows and outlines in different colours | by eye |
| Sharp on a phone, one picture under the other, right in the dark mode | `tools/pictures-sharp.cjs`, and by eye |
| "Figure 12" under each picture: in a new guide; the old ones when Boaz says so (#195) | by eye |
| Realistic pictures, from photos of Boaz's own puzzle | by eye |
| Cheat sheet in colour and in black and white, each on its page | `tools/cheat-sheet-fit.js` |
| A line in the list of guides, icon, `README.md`, `sitemap.xml`, description, canonical link | `tools/guide-rules-check.py` |
| A link to its app, when there is one, with the app's version | `tools/app-versions-test.cjs` |

## The app

### The features

**A new app begins with all of them,** without being asked. A new one, wished for one app, gets a line here and a cell for every other app.

`yes`: it has it. `#14`: this issue is about it. `todo`: missing, no issue yet. `no: ...`: not for this app, and why.

**A `yes` must be proven** (Boaz, 2027-01-01: the Bandaged 3x3 app said `yes` for outlines that went out at the first turn, and no check saw it).

- **A test shows it,** in every step and in both ways; not the word of the session that built it. The QA writes the `yes`, after the test.
- **A row that names its test, `apps/shared/test/NAME APP`, is run by the check of a cube** (`tools/cube-check.py`), for every app that says `yes` there. A new feature for all apps gets such a test where one can be written.
- **Half there is `todo: what is missing`,** never `yes`.
- **`no` is only for what makes no sense on this cube.** "Hard to build here" is a `todo`, and Boaz hears of it.

| Feature | 3x3 app | bandaged app | skewb app | 2x2 app | polaris app | Bandaged 3x3 app | 2x2x3 app | Redi Barrel app |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **The first screen** | | | | | | | | |
| "Take a photo" opens the camera (`capture="environment"`), only on phones; "Add photos" opens the gallery; the page counts how many are missing (#7, #12) | yes | yes | yes | yes | yes | yes | yes | todo: photos, line 14 of its PLAN |
| All ways to start a cube, with photos and without, are in one row and one look: small buttons with the symbols that everybody knows (camera, gallery), a word below where it fits, on the screen without scrolling, also with photos there (Boaz: below them "the user don't see it"); "My cubes" is below the row (#39, #40, #41) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| **"By hand": enter the cube colour by colour, without photos (#188):** a symbol of its own in that row. One side at a time, big; a tap on a colour, then on its squares; the drawn cube beside it makes the same turn as the reader, and a line says it. How many of each colour are missing; one tap back, also after "Empty all"; a reload keeps all. After each tap the check. While squares are missing it says only what is wrong however the sides are held, as a colour too often, because each may be held any way round (#203). All there and no cube has them: it names the piece and frames its squares, on every side. All there: "Is this your cube?", as after the photos; "Back" from there leads here. Shared code: `shared/byhand.js`; the app brings its sides with the turn to each, and its check (`src/hand.js` of the 2x2) (#189, #190, #191, #192, #193) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Ready cubes, from easy to the hardest, some that start late in the method; together they use every case | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| "Scramble a cube": the moves to do on a solved cube, and "Another" (#76) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| "My cubes" with names, there also when the list is empty; the last cube (#5, #20) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| In "My cubes", Back stands at the top of the list, not at the bottom (Boaz, 2026-12-28, #204) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| In the list of ready cubes too, and it stays there while the list moves (Boaz, 2027-01-01, #256) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| "Which one is your cube?": when the photos fit more than one cube, the app never chooses: it shows them all, on one screen, and the reader taps theirs; it comes only then. Up to four cubes: all at once. More: first the yellow and the blue face together, each layout once, then the next two faces, until one cube is left (Boaz, 2026-12-25). **On an odd cube (3x3, 5x5) a face is always named by its middle square**, which is the colour of the face, in the words and in the picture; never by the squares or tiles beside it: they are not all of one colour. An even cube (2x2, 4x4) has no middle square: ask Boaz how to name its faces, before you build it (Boaz, 2026-12-25) (#53, #55, #57, #58, #59, #60, #64) | yes | yes | yes | yes | yes | no: no two of its cubes look alike (`test/all_cubes.mjs`) | yes | todo: photos, line 14 of its PLAN |
| The same question says first "Your photos are read. More than one cube fits them.", and has "None of these" beside "Back": a page with three things to do, then "Look again" or "New photos"; all of it on one screen, also at 320 x 568 (#145); shared code: `apps/shared/none.js` | yes | yes | yes | yes | yes | no: no two of its cubes look alike (`test/all_cubes.mjs`) | yes | todo: photos, line 14 of its PLAN |
| "Save" on the page "Is this your cube?", in the row with "Back" and "Yes, start": it opens the field for the name, OK and Cancel lead back, and a saved cube shows ✅ on the button; it is in "My cubes" also when it is never started (#50, #51, #52) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| A trash icon in the row of every cube in "My cubes", with a name or without: it deletes this one, after one question in the row (#42, #43, #44) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Another cube, also one from a link, never deletes one: "My cubes" keeps the last five without a name too; the same cube again is no second row. The newest one from photos stays also after five others (#46, #48) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Right in the first minutes after an update too: new looks (CSS) with a new page, always. In the 3x3 app they are inside the page; or the address of `app.css` changes with its content, and each drawn symbol has its size and `currentColor` in the page itself (#45, #47) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| A link back to the guide, and a link to the app at the top of the guide, before the contents (#31) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Hebrew, from right to left; the button עברית / English on the first screen, and עב / EN beside the speaker while solving, on the screen without scrolling. Not behind a secret address: hidden is `blocked`, not live (#4, #17) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| **The photos** | | | | | | | | |
| Six photos, any order, any way round; a face that isn't found: four dots on its corners (Polaris: #236) | yes | yes | yes | yes | yes | yes | yes | todo: photos, line 14 of its PLAN |
| Each photo has a number, and beside it a trash icon that takes the photo away with one tap; every text names photos by number, "Photos 1 and 6", never "the red photos" (Boaz, 2026-12-28, #209) | yes | yes | yes | yes | yes | yes | yes | todo: photos, line 14 of its PLAN |
| "Is this your cube?" always; tap a wrong square and choose its colour (#16) | yes | yes | yes | yes | yes | yes | yes | todo: photos, line 14 of its PLAN |
| Stickers in wrong places: said plainly, the squares framed, "Yes, start" off, and no good cube blamed (#6, #15) | yes | yes | yes | yes | yes | no: it shows only cubes that can be solved, and refuses photos that fit none | yes | todo: photos, line 14 of its PLAN |
| Before "Yes, start" the app solves the cube once, silently, with a sand clock and "Analyzing your cube…". Cubes that can't be solved are not offered; if the reader's own can't be, the page says so, and there is no "Yes, start". Also when there is no doubt about the photos (#65, #66, #67) | yes | yes | yes | yes | yes | no: it shows only cubes that can be solved, and refuses photos that fit none | yes | todo: photos, line 14 of its PLAN |
| Squares that were hard to read have a pink frame, and the page asks to compare them | yes | yes | yes | yes | yes | yes | yes | todo: photos, line 14 of its PLAN |
| No wrong square without a word: count the colours, every piece must exist (#27) | yes | yes | yes | yes | yes | yes | yes | todo: photos, line 14 of its PLAN |
| A cube that can't be solved: say why, a flipped edge or a twisted corner (#77) | yes | yes | yes | yes | yes | no: it shows only cubes that can be solved, and refuses photos that fit none | yes | todo: photos, line 14 of its PLAN |
| Photos in very uneven light: each photo is read in its own light (#19, #107) | yes | yes | yes | yes | yes | yes | yes | todo: photos, line 14 of its PLAN |
| Reflections of a lamp on the stickers: the cube is still read right; a test has such photos (#134, #139) | yes | yes | yes | yes | yes | yes | yes | todo: photos, line 14 of its PLAN |
| **The guiding** | | | | | | | | |
| Two ways: every step explained, or straight to what to do ("Advanced"); changed at any time | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Back, Pause, Next. With the voice, Next is off while the app speaks or turns; without it, Next works at any moment (#94) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| **">>" runs fast to the start of the next sub-step,** at any moment: it stops the talk and runs all that is left, setup, algorithm, undo and closing words. A sub-step is one thing to reach (one edge home); every page, sentence and turn belongs to one; the opening and the ending of a step are their own. Next and ">>" are two buttons, always there, each in its own place; ">>" is never grey. The two older ideas, only the sequence (#33, #34, #35) and only the talking (#72, #73, #74), are part of it (#82, #83, #84) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| **A play mode:** one tap, and the solution plays by itself to the end, or until the reader goes back to the regular mode; Pause works in it (Boaz, 2026-12-28). **The design, with his yes of 2026-12-29: [PLAY-MODE.md](../apps/PLAY-MODE.md)**, the states of the screen, the buttons in each, the break, and how to build it. Live in the 3x3 app first, since 1.30 (#211) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| A link from the guide opens a ready cube at a step: the cube has an ID that never changes, and the step counts parts (a corner, a leaf), not pages (Boaz, 2026-12-29, #219; live in the Polaris app first): `shared/link.js`, and `src/link.js` of the app | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| **The speed also with the voice,** in one button beside Auto (Boaz, 2026-12-29): [PLAY-MODE.md](../apps/PLAY-MODE.md), "The speed" (#212) | yes | yes | yes | yes | yes | yes | todo: the speed is built, the voice is #308 | todo: the speed is built; no voice yet, #329 |
| **A fourth speed, "Quick", between Normal and Fast** (#225; Boaz, 2026-12-30: "start with the Polaris application"): the shared part is there, the app takes it with two small changes, [PLAY-MODE.md](../apps/PLAY-MODE.md) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| **The app pauses when the reader leaves it** (another app, a locked phone), the voice too, and stays on Pause until they tap "Go on", with Auto and without (Boaz, 2026-12-30: "No, user need to continue"; 2026-12-31: "Stays paused, yes"). In `apps/shared/bar.js`, nothing to do in an app (#224) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| **After a reload in the middle of a page it goes on after the same movement,** not at the beginning of the step (#223) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| **A green "?" beside the menu opens "How to use the app"** (Boaz, 31 December: "Button in nice color", then "Green"): one text for all apps in `shared/help.js`; an app adds lines of its own with `help: [...]` in `ABOUT` (#226) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| **"Back" at the top, beside "Home":** one screen back, to where this cube was opened (the ready cubes, "My cubes", the scramble, "Is this your cube?"), also after a reload; the photos and the scramble are gone then, so the first screen comes (Boaz, 2026-12-31: "For all cubes open issue"). `apps/shared/back.js`, test `apps/shared/test/_back.cjs` (#231) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| **What a step has finished keeps its colours** (#232), never grey or pale, in every later step, and no later step destroys it (Boaz, 2026-12-30: "every step that finished should keep its color", for all cubes). Only the last step may look broken on its way, and says so. The check: `apps/shared/test/_kept.mjs APP`, where a new app adds its steps; the Polaris: its `test/steps_kept.mjs`, the Bandaged 3x3: its `test/kept.mjs` | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| **The first screen has one link "Tutorial"** in place of the list of steps, with a way back (Boaz, 2026-12-31: "too heavy"). For all apps (Boaz, 2027-01-01, #230) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| The introduction is a step of its own before Step 1, and can be skipped: "Skip intro" (Boaz, 2027-01-01, #230) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| The Tutorial has lessons that are played on the page of the guiding, with its buttons: each sentence with its own outlines, every turn on a page of its own; a link opens one page of a lesson, `#learn=loop&step=loop1` (Bandaged 3x3 app 0.6, #250) | yes | yes | yes | yes | no: Boaz, 2027-01-01: "Keep lessons as now": a row of turns stays on one page | yes | yes | todo: built in 1.0, the QA tests it |
| A button straight to the next step, in the bar at the bottom right beside Next: only a symbol, drawn, at least 40 px (Boaz: at the top "this is hidden"); then "Your cube must look like this now." (#29, #30) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| A button back, the mirror of it at the other end of the same row, as in a music player: the first press goes to the start of the step, a second one within 2 seconds, or at the start already, to the previous step; no turns are played on the way. All buttons in one row (six, with ">>"), each at least 40 px; Back and Pause become symbols where there is no space (#38, #36, #37) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Advanced starts from what is done already; the beginner always at the same place | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| A step that is a smaller puzzle inside the big one begins with what is done and what is left, lit up on the cube one after the other; its titles name the smaller puzzle: "Step 5, 3x3: the second layer" (#80) | no: it is the 3x3 itself | yes | no: it has no smaller puzzle inside | no: it has no smaller puzzle inside | no: it has no smaller puzzle inside | no: it has no smaller puzzle inside | no: it has no smaller puzzle inside | no: it has no smaller puzzle inside |
| A part that is done twice, for two places, says which time it is ("part 1 of 2"), and a turn of the whole cube between them says what goes where (#86) | no: it has no such part | yes | yes | no: it has no such part | yes | no: it has no such part | no: it has no such part | no: it has no such part |
| How much of the step is done, "0 of 4 done" (#281, #286) | yes | no: it says how many tiles are not in place yet | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Grey: what doesn't matter yet | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| "I'm lost", "Start again", "Home" at the top; "Home" was "New cube" (Boaz, 2026-12-31: "home is better, all cubes", #229) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| **The version number at the top,** small and gray, x.y; a new one with every push (section 8) (#97, #98, #99) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| The version stands in the first line, beside text that is there anyway; no line and no height of its own on a phone (#127) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| **The pages that lead to an app show its version** (the list of apps, the list of guides, the guide), read from `src/version.js`, so a new version changes no page (Boaz, 2026-12-29) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| **The logo,** one for everything (Boaz, 2026-12-29) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| A menu at the top left, in place of "← The guide": the guide, all apps (the page `apps/`, #159), release notes, about. Release notes: the current version, then each version, its features and fixes in one line at most; every new version adds its line (#135, #136, #137); "About" begins with "Made by Boaz Nahum and Claude" (Boaz, 2026-12-26: "Give me credit", "Boaz and Claude", #161); shared code (#141): `apps/shared/menu.js`, and each app's texts in `src/notes.js` | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| The line at the top says which step it is, and is never cut on a phone (#28) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Pink outline with white edges on the piece that moves, from the first turn to the last, also while a layer turns; **every** piece that changes places has one, not only the one that the step is about (#3). Pink since 2026-12-28 (Boaz, #156), before that orange; the colours: `apps/shared/marks.js`; in the code its mark is still called `orange`. Test: `apps/shared/test/outlines.cjs APP` | yes | yes | yes | yes | yes | todo: the loop moves five corners, and only one has an outline | yes | todo: built in 1.0, the QA tests it |
| Cyan outline on the place; it stays from the explanation to the last turn, in every step, also while a layer turns, and goes with the turns that carry it; at the end the piece stands in it (#9, #75). On a cube with pieces that are stuck together too: the outline is round the place, whatever lies there at that moment. Test: `apps/shared/test/outlines.cjs APP` | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| The outline that is named flashes softly while its sentence is said, pink for the piece, cyan for its place, then stands still; not if the phone is set to reduce motion. No English sentence ends in ": pink" or ": cyan": "the edge, highlighted in pink". Hebrew keeps its words, and flashes too (Boaz, 2026-12-28: "Of course", #202) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Purple arrows before the first turn of a sequence, of a set-up move and of a turn of the whole cube; gone when it begins (#2, #3, #14, #63) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| A layer is named by its role first, then its colour: "the first layer, the white one", "the second layer", "the last layer, the yellow one"; not "top" or "bottom", which change when the cube is turned over (#1) | yes | yes | no: it has no layers | yes | no: it has no layers | no: after Step 1 the cube is held one way to the end, and the guide says "bottom layer" and "top layer" | yes | todo: built in 1.0, the QA tests it |
| One way to do one job; the beginner turns the whole cube rather than use moves on the back (#10, #11, #88, #89, #102) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Every step of the guide, from a full scramble to the solved cube (#22 to #26) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| The cube never changes its size or place from step to step; each line of text keeps its height (#32) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| A short text on the first screen that says the app is safe: free, nothing to install, no sign-up, the photos stay on the phone, everyone can read its code (a link). Only true sentences (#90, #91, #92) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| A part that is solved like another cube says so first: the squares of that cube flash in cyan, and the words tell how its moves are written here ("R becomes Rw") (#93) | no: it is that cube | yes | no: it is like no other cube | no: its moves are written as on that cube | yes | no: it is like no other cube | no: it is like no other cube | no: it is like no other cube |
| **Voice off: the text rolls by itself,** like the credits of a film: a fixed place, the new sentence comes in at the bottom and pushes the older ones up; Next and ">>" work at any moment (#94, #95, #96) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Voice off: Next before the turn of a page is seen shows that turn first, at once and at the usual speed, then the next page; a second tap, also while the cube turns, goes straight to the next move (#157, #158, #182, #183; Boaz, 2026-12-27: "yes, jump straight to the next move") | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| **The pace is in one place,** no fixed numbers in the code: the time for a sentence and a letter, the pauses, the speed of a turn and of ">>". The app only says "say this and wait"; with voice that is the end of the clip, without it a time from there. The reader chooses slow, normal or fast (#94, #95, #96) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| A cube drawn as in the realistic pictures, with floating hidden faces (#78, #160); it looks like the reader's real cube, from the guide's `look.json` (#181, #186) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| A phone that takes the WebGL picture away in the background gets the cube again (#100) | yes | yes | yes | yes | yes | todo: a test in its QA (#196); it works, looked at on 1 January with `tools/designer/check/picture_lost.cjs` | yes | todo: built in 1.0, the QA tests it |
| The phone may empty **every** canvas in the background, and the camera sends the page there at each photo (#196). When the page is back all is drawn again: the floating faces that were kept, the small cubes of the lists, the six photos, the big one with its corners, the photo in "Which one is your cube?". Keep a photo as its points in the memory, not only as a canvas. Test: empty them all and compare point for point (`apps/2x2/test/picture_lost.cjs`) | yes | yes | yes | yes | yes | todo: a test in its QA (#196); it works, as the line above | yes | todo: built in 1.0, the QA tests it |
| A phone without WebGL still gets a cube, drawn flat | no: Boaz, 2026-12-26, #121 | yes | no: as in the 3x3 app, #121 | no: as in the 3x3 app, #121 | no: as in the 3x3 app, #121 | no: as in the 3x3 app, #121 | no: as in the 3x3 app, #121 | no: as in the 3x3 app, #121 |
| The cyan outlines of a move stay from its first turn to its last (arrows go at the first turn), in every step (#280) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| The place from which the last moves take a piece home is called "Launch position", "עמדת זינוק", not "Home gate" (#316) | no: never said "home gate" | #316 | no: never said "home gate" | no: never said "home gate" | #316 | yes | no: never said "home gate" | no: never said "home gate" |
| **The voice** | | | | | | | | |
| A recorded voice for every sentence, never the phone's own; a sentence without a clip is only a subtitle | yes | yes | yes | yes | yes | yes | todo: no voice yet, #308 | todo: no voice yet, #329 |
| The speaker at the top right: off at once, the step goes on with the text; the choice holds for every cube and the next visit (#8, #13) | yes | yes | yes | yes | yes | yes | todo: no voice yet, #308; it mutes the click | todo: no voice yet, #329; it mutes the click |
| Off also while "The voice is loading …" (#21) | yes | yes | yes | yes | yes | yes | todo: no voice yet, #308 | todo: no voice yet, #329 |
| **Behind it** | | | | | | | | |
| A reload goes on with the same cube at the same step; an update never loses a cube or stops the page | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Only the guide's rules, read from its page; a check fails when its words change (#282) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| One QA command, and one test for each issue (#18) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| **From the Polaris app, common to all** (Boaz, 2027-01-01) |  |  |  |  |  |  |  |  |
| A "Moves" button: every move with its letter, and a clear Back to the step (#257) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Hidden faces drawn near the cube, the cube as large as the buttons allow (#258) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Says with arrows what the moves will do before they turn, then all moves on one page (#259) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Clearer arrows: an axis and ring when the whole cube turns, thicker in the small pictures (#260) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Six photos on one page: camera, gallery, four dots (#261) | yes | yes | yes | yes | yes | yes | yes | todo: photos, line 14 of its PLAN |
| A "Save" button on "Is this your cube?" (#262) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| On a phone held sideways all fits: the first screen, the photos, "Is this your cube?" (#263) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| An arrow from the piece to its place, before the moves (#265) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Small signs on pieces: done, wrong, safe (#266) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| The lock and the tick on a piece travel with it while the cube turns (Boaz, 2027-01-01, #276; not to be started before his word) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Help lessons beside the cube during a step, which return to it (#267) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| A settings icon, with a switch for the signs on pieces, on by default (#272) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| A click when a layer turns: in the settings a switch for on and off, and while it is on, a choice of nine soft sounds (Boaz, 2027-01-01, #274) ([design](designs/click-sound/DESIGN.md), [how to build it](designs/click-sound/IMPLEMENTATION.md)) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| Free play: a pencil on every page of the guiding opens the cube to turn it, with buttons and with the fingers; Back goes on with the solution from there, at the first step that isn't solved (Boaz, 2027-01-01, #279). **The 3x3 first, begun 2 January 2027 on his word; the others wait for his word** ([design](designs/free-play/DESIGN.md), [how to build it](designs/free-play/IMPLEMENTATION.md)) | yes | todo | todo | todo | todo | todo | todo | todo |
| Icons at the top of the guiding in place of the links "I'm lost", "Start again", "Back" and "Home", with the settings icon beside them (Boaz, 2027-01-01, #275) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| The cube shows the best view for each step (#268) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| A smooth zoom when the hidden faces appear or disappear, without a jump (#271) | yes | yes | yes | yes | yes | yes | yes | todo: built in 1.0, the QA tests it |
| A switch in the settings for the shadow faces (#334) | todo | todo | todo | todo | todo | todo | todo | todo |

## The videos

| The videos of a cube must have | How it is checked |
| --- | --- |
| The story with a quick solve, one slow video for each step, and the full video | by eye |
| The steps, names and sequences of the guide, and every move checked | `make.py SCRIPT --check` |
| One real solve: the cube never jumps, nothing changes its colour unsaid | by eye |
| Pink for the pieces to look at; grey for what doesn't matter | by eye |
| The realistic cube, as in the guide | by eye |
| Both voices, English and Hebrew, and subtitles in both | `tools/drive_videos.py` (on Boaz's computer) |
| Title, description and tags in both languages, and both thumbnails | `tools/drive_videos.py` |
| The logo and the public address in the picture, in new videos (#214, #216) | by eye |
| In every description: the links of the cube, all guides, all apps, the address (#264) | `tools/contact.py` |
| The files in Drive, in `For YouTube`; nothing uploaded before Boaz says so | `tools/drive_videos.py` |
