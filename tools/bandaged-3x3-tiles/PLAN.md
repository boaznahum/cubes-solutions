# Bandaged 3x3 with 2x1 tiles: the work plan

## Boaz's goal, 1 January 2027: the app is finished today

Boaz, in the QA's chat: "Ok make goal to finish app today with all issues in bandaged the cube creator update the list". All open issues of this app, also the ones that waited for his word. The list, from `python3 tools/cube-check.py bandaged-3x3-tiles`, in the order to build (numbers of the table below):

| Order | Issues | Line |
| --- | --- | --- |
| 1 | #280, #263 (0.11, in test) | 1, 2 |
| 2 | #272, #266; #257; #267 | 3, 4, 5 |
| 3 | #231: "Back" in "I'm lost" and on the corners page, and Back from "Is this your cube?" when nothing is kept | new |
| 4 | #260, #265, #259; #258, #268; #271 | 6, 7 |
| 5 | #275, #274, #276 | waited for his word |
| 6 | #230; #281; #282 | 8, 9, 10 |
| not today | #279, free play: **stays open, to remember.** Boaz, 1 January: "No, I want to do it first in the 3 on 3, but I need to leave it as an open. I want to remember that I need to do it." After the 3x3 app has it | waits |
| 8 | #251, the voice, with the words frozen | 13 |
| after | #270, the guide links to the app | 14 |

## The plan of 1 January 2027: what the check found

By the Designer, on Boaz's order, with [`CHECK-A-CUBE.md`](../../how-to-create-a-cube/CHECK-A-CUBE.md). Live on that day: the guide, both cheat sheets, app 0.10. The plan of 31 December is below, as history; its sections 1, 5 and 6 (the puzzle, Boaz's answers, the photos) still hold.

**Good, nothing to do:** the guide's model, story, recipes, realistic pictures, hidden faces, figure numbers and dark mode; both sheets print on one page; the app reads real photos, solves every cube as the model does, and all its texts fit on five screens in both languages.

**One issue for each thing** (Boaz, 1 January: "I don't want a global issue for all the application and also" one for this cube). Is there an "All apps" issue: only this cube's line there. #280, #281 and #282 were new.

| No. | Work | Who | Waits for | Done when | Issue |
| --- | --- | --- | --- | --- | --- |
| 1 | The light blue outline stays to the last turn (today it goes out at the first turn, 17 of 17 times), and Step 1 has one | App | - | `node apps/shared/test/outlines.cjs bandaged-3x3-tiles` says ok | #280 |
| 2 | On a phone held sideways the first screen fits (today 196 px too high) | App | - | `test/comments.cjs 263` says FIXED | #263 |
| 3 | Settings with a gear, and small signs on pieces: `shared/settings.js`, `shared/signs.js` | App | - | the switch takes the signs away, also after a reload | #272, #266 |
| 4 | "Moves" in the middle of a step, and back to the same turn: `shared/moves.js` | App | - | `apps/shared/test/moves_page.cjs` knows this app and passes | #257 |
| 5 | Lessons in the middle of a step, and back to the same turn | App | - | from a turn in Step 2 to the lesson of the loop and back: the same turn | #267 |
| 6 | Arrows: a ring and axis when the whole cube turns (`shared/solid.js`); an arrow from the piece to its place; what the moves will do, before they turn | App | 1 | seen in Steps 1, 2.1 to 2.4 and 3, both ways | #260, #265, #259 |
| 7 | The hidden faces nearer, the cube larger; the best view for each step | App | 6 | the cube is wider than today at 320 and 390 px, and every text still fits (`test/texts.cjs`) | #258, #268 |
| 8 | An introduction before Step 1, with "Skip intro" | App | - | a mixed cube begins with it, one tap jumps over it | #230 |
| 9 | "2 of 4 corners home" in Step 2; the same "Now" and "Goal" not twice in a row (Step 2.3) | App | - | seen in Steps 2.1 to 2.4, both languages | #281 |
| 10 | A check that compares the app's sentences and names with the guide's page | App | - | a word changed on a copy of the page makes it fail | #282 |
| 11 | In the app's QA: a test for the picture that comes back after the background, and one for each of #271, #272, #274, #275, #276, #279; "waits for infra" goes out of `comments.cjs`, the shared code is there | QA | - | `python3 test/qa.py live` is all ok | #196 |
| 12 | Guide: "Matters" and "Doesn't matter" in Steps 2.1 to 2.4 and 3; the photo at the top sharper (2.5 points, needs 3); eight pictures that are taller than a computer's screen | Guide | - | `tools/guide-rules-check.py` and `tools/pictures-sharp.cjs` name only what has a reason | #238 |
| 13 | The voice, both languages | App | 1 to 10, and the words frozen | no sentence without its clip | #251 |
| 14 | The guide links to the app, and its steps to ready cubes and lessons | Guide | 13 | the links open the right step on the live site | #270 |
| 15 | The realistic films with both voices, subtitles, thumbnails, the logo, and descriptions with all links | Video | Boaz on the drawn films, 13, his computer | every folder in Drive is complete | #253, #216, #264 |

**Waits for Boaz's word, nobody begins:** the smooth zoom (#271), the click (#274), the icons at the top (#275), lock and tick that travel (#276), free play (#279).

**What still needs Boaz:**

1. The eight drawn films: are the story, the steps and the speed right? (#252; line 15 waits)
2. The loop moves five corners, and guide and app outline only the one that the step is about. All five, or stay? (Q-ea3d, asked by the manager; no line waits)
3. A print of the black-and-white sheet: can the small letters be read? (#238)

**What went wrong before, and here:** a cell said "yes" and nobody had looked (outlines, "Skip intro"). So a line is done only when its check in "Done when" was run on the live site.

---

# History: the plan of 31 December 2026

By the QA, 31 December 2026, on Boaz's order ("plan work for the 3 sessions, you need to design the dependencies"). **Nobody starts before Boaz says "go".** Before that: Guide, App and Video on Opus, the QA on Sonnet; he changes them himself.

## 1. The puzzle, as measured

Read from Boaz's nine photos (Drive folder 1UYd-fr6ZcAKuQbRxu2MoxopNH5Bj5gHM, IMG_4928 to 4936, all of the solved cube), then counted by `explore.py` and `shapes.py` here.

- 20 long tiles join the 26 pieces into 13 blocks: **7 pairs of a corner and an edge**, 4 centres each with an edge, one block of three (red centre, red-yellow edge, yellow centre), and **one free corner, white-blue-orange**.
- The block of three holds red and yellow: **these two faces never turn.** White, blue, orange and green turn, when no tile is in the way. Hold: white on top, blue in front, red left. The cube is never turned as a whole; the one hidden face that turns is the back (green).
- 440 shapes x 2,520 exchanges = **1,108,800 positions, never more than 28 turns** from solved. These are the numbers published for Meffert's "Bicube", so it is almost surely the same puzzle. Jaap's page about it could not be opened from here; no beginner's method was found on the web.
- In 264 of the 440 shapes only one face can turn, in 160 two, in 16 three. The solved shape is at most 12 turns away.
- In the solved shape the 7 pairs are exchanged only evenly: **no parity.** The shortest 3-cycles have 9 turns, e.g. `F R F' U2 B U B' R' U`. The six of 9 turns never move the pair yellow-green-red; its shortest has 10 turns.

**So a method has two parts:** first the shape (a maze), then the pairs, three at a time. The shape is the hard part to teach: that is the Guide's first job.

## 2. What went wrong in the five cubes before, and what we do instead

| It happened | Here |
| --- | --- |
| The method was changed after page, app, voice or film were made (2x2 Step 2 #197; Polaris Step 2 #221, Step 3 #227) | Boaz gets the method to try on his own cube as early as possible (Gate 1). He chose that the work goes on meanwhile |
| Guide, app and clips used other words (Polaris audit, point 1) | One file of names, `guides/bandaged-3x3-tiles/words.json`: pieces, moves, steps. All three read it; the QA's test compares |
| Realistic pictures were made without photos, then again (#181) | `look.json` from the photos first, one sample beside a photo, then all three use it |
| "No shadow", "what is front?", small pictures on a phone (#217) | Back as a shadow face in every picture where it matters, "front" written, one view, one picture under the other on a phone, figure numbers |
| "You don't show what the moves are going to do" (#221), special cases only as text | Each sequence: first one picture with the piece pink, its place cyan, purple arrows; then each move. A program finds all cases; each has pictures |
| A finished step went grey, or was destroyed later (#232) | The method is chosen so; where a sequence breaks something for a moment, it says so. A test from the first day |
| Features came later, one by one | The app starts with the whole table "The features", the newest too: #188 by hand, #196, #202, #203, #204, #209, #211 Auto, #212, #219 links from the guide, #223, #224, #225 Quick, #226 "?", #229 Home, #230 Tutorial, #231 Back, #232, skip intro (#234), logo, version, menu |
| Voice spoken before the words were final | Voice only after Gate 2 |

## 3. The work, and what waits for what

A job starts when everything under "needs" is **approved by the QA**, never before. The QA gives each job out by its number; a worker without one waits, it doesn't look for work. "Guide", "App", "Video" are the sessions.

| No. | Who | Job | Needs | Done when |
| --- | --- | --- | --- | --- |
| Q1 | QA | Labels, issues (guide, app, video, one for each stage), row in the common page, all with this plan's numbers | "go" | `app-page-check.py` knows the app |
| G1a (#241) | Guide | `model.py` with the 13 blocks, blocked turns and names; `words.json` | "go" | equals `shapes.py`: 1,108,800; every blocked turn refused |
| G1b (#242) | Guide | `look.json` and the cube's drawing from the photos; one sample beside a photo | "go" | QA compares with the photos |
| G2 (#243) | Guide | **The method:** 2 or 3 candidates, each played by a program that has only the page's rules on all 440 shapes and all exchanges; table: sequences to remember, cases, turns (average, most); one recommended; the story | G1a | no position without an answer, no step destroys an earlier one |
| A1 (#247) | App | Cube on the screen, blocked turns, first screen, menu, By hand, My cubes, scramble with allowed turns only | G1a, G1b | `qa.py` runs; same as `model.py` on random turns |
| A2 (#248) | App | Photo reader with long tiles (from the bandaged 5x5), sets of photos | G1a | made-up photos read right; his six real ones are added when they come, before Gate 3 |
| A3 (#249) | App | **Try-out page of the method,** private, no voice: ready cubes, step by step | G2, A1 | all of G2's cases can be played |
| **Gate 1** | QA, then **Boaz** | The QA approves the method and the work goes on **at once**. Boaz gets A3 and the story to try; nobody waits for him | G2, A3 | the QA's yes |
| G3 (#244) | Guide | The page: notation, story, steps, every case in pictures, drawn cube | Gate 1 | all checks; the reader-test; phone, dark mode |
| G4 (#245) | Guide | Realistic pictures; then both cheat sheets | G3, G1b | one page each on A4, Letter and iPhone |
| A4 (#250) | App | The guiding: Beginner and Advanced, English and Hebrew text, read from the page | G3 | stress test with a referee, spoiled pages caught, all screens |
| V1 (#252) | Video | Script and drawn film of the story, then the steps; stills to the QA | G3 | `make.py --check` |
| **Gate 2** | QA | Guide, app and script say and show the same; the words are frozen | G4, A4, V1 | comparison test passes |
| A5 (#251) | App | Voice, both languages; live | Gate 2 | no sentence without its clip |
| G5 (#246) | Guide | Live; links into the app at a step (#219) | Gate 2, A4 | live page looked at |
| V2 (#253) | Video | Realistic films: a short sample first, then all; Hebrew voice; the files of section 8 | Gate 2, home computer | every folder complete |
| **Gate 3** | **Boaz** | **Reviews guide, app and films as a whole.** YouTube only on his word | A5, G5, V2 | his words, as issues |

**At the same time:** G1a and G1b, then G2 beside A1 and A2; after Gate 1 the page first, then G4, A4 and V1 together. **Video has nothing to do before G3,** so it waits and costs nothing.

**To keep a late change cheap:** after Gate 1 the order is G3 step by step, and the pictures that take long (G4), the voice (A5) and the films (V2) come last. **A change of the method after Gate 1** goes back to G2 and stops A4, V1 and all after them until it is through. A gap in the guide found by App or Video: stop, tell the QA; the guide is repaired, never the app.

**Only one owner for each file:** `model.py`, `words.json`, `look.json`, the page: Guide. `apps/bandaged-3x3-tiles/`: App, its `test/`: QA. `tools/bandaged-3x3-tiles/video/`: Video. Shared app code: only Cube infra, through an issue.

## 4. Taken without asking (Boaz can change any of it)

- Folder `bandaged-3x3-tiles`, name "Bandaged 3x3 2x1 Tiles"; the page says it is the pattern of Meffert's Bicube, once that is confirmed.
- The 3x3 guide's letters (U, R, F, B); the 3x3's view, front, right and top seen, back, left and bottom as shadow faces.
- The app has all features of today, also those still asked for the older apps (Tutorial link, skip intro, Quick, links from the guide): this one is new, so nothing is lost.
- "Under construction" in both lists until Gate 3. Everything approved by the QA is pushed.
- New films have the logo, both voices Umbriel, the purple arrows, pink and cyan outlines.

## 5. Boaz's answers (31 December, in the QA's chat, with buttons)

1. **The method:** we find one ourselves with the model. No source to credit.
2. **Few sequences to remember,** also if a solve takes more turns.
3. **The back turns, `B`.** The cube stays in one hold; the back is a shadow face whenever it matters.
4. **Photos of the scrambled cube:** later, start without. The app is built and tested with made-up photos; his real ones come before the final review.
5. **Voice:** "As much as need , report the new balance but that doesn't stop it block you". So: record without asking, both languages; after each recording report what was spent (and the balance, if it can be seen), and go on.
6. **His stops:** "Try it, but don't wait". He gets the method to try as soon as it is ready, the work goes on. Only Gate 3 waits for him.
7. **The home computer:** first come, first served, with Polaris.

**"Go": 31 December.** Guide, App and Video go to Opus before their first job. Q1 done: the labels `bandaged-3x3-tiles-*`, the whole issues #238 (guide), #239 (app), #240 (video) and one for each job (#241 to #253). The app's row and column in the common page, with its lines in the open "All apps" issues, come with A1: `app-page-check.py` fails on a row without the app's files.

**Later, 31 December, about [Jaap's page](https://www.jaapsch.net/puzzles/bandage.htm):** "Keep in the guide both in the application begginer our open issue to add them to advanced in the app". So the guide has both ways, Jaap credited; the app's Beginner is ours, Advanced gets his.

## 6. Boaz's second set of photos (asked by him, 31 December: "I want to do it once and good")

It replaces answer 4: he makes them **first**, before the work starts. 25 photos, in this order, into the same Drive folder. **Solved first:** he has no method yet to come back from a scramble; `explore.py`'s turns can give him the way back.

| No. | What | For |
| --- | --- | --- |
| 1 to 6 | solved, each side from straight above | `look.json`: tiles, gaps, colours |
| 7, 8 | solved, corner white-blue-orange (white on top); corner yellow-green-red | top of the page; the sample beside a photo |
| 9, 10 | solved, the blue layer half turned; then the orange layer | the inside |
| 11 | one corner from near, sharp | surface and the writing in the tiles |
| 12 to 17 | scrambled, each side from straight above, daylight | the app's photo reader |
| 18, 19 | the same scramble, two opposite corners | the truth for `truth.json` |
| 20 to 25 | the same scramble, six sides again under a lamp | reflections (#134) |

**Done, 31 December:** all needed are in `photos/` (its README says what is what); the set with shine is replaced by the blurred one, the close-up by `solved-orange-near`.

The first nine (IMG_4928 to 4936) are kept as a spare: seen from an angle, fingers in some, other things behind.
