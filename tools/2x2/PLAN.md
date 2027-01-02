# 2x2: the work plan

## The plan of 2 January 2027: what the check found

By "Cube creator 2x2", with [`CHECK-A-CUBE.md`](../../how-to-create-a-cube/CHECK-A-CUBE.md). **Boaz's order for the night:** both cubes are finished today; the team works from feature to feature and doesn't wait for him. A question comes up: decide by the files, write here what you chose, go on.

**Live on that day:** the guide, both cheat sheets, app 1.34. **The method:** the 3x3 guide without its edges, sources credited on the page; the story is in [`guides/2x2/README.md`](../../guides/2x2/README.md). **Photos of Boaz's puzzle:** [`photos/`](photos/).

**Good, nothing to do:**

- Guide: `model.py` passes; sharp on a phone, dark mode, contents links, logo, contact line, versions; each sheet prints on one page (A4, Letter, iPhone); story, goals, hidden faces and realistic pictures by eye.
- App, on the live site: every issue that has a test says FIXED; finished parts keep their colours (`_kept.mjs`); the outlines stay (`outlines.cjs`); sideways all fits.
- Films: all five made, Boaz said yes to the four parts. The descriptions in git have the address and the links; so have the three read in Drive.

**How the app work goes:** the App builds all its lines, each with a quick check of its own; then the QA runs the full test once; then **one push**, version 2.0. The shared code is on `main` (`apps/shared/README.md`): don't build it again. The example is the 3x3 app, for small solutions also the Bandaged 3x3. A shared file must change: only "Cube infra" does it, through the manager; go on with another line.

| No. | Work | Who | Waits for | Done when | Issue |
| --- | --- | --- | --- | --- | --- |
| 1 | The hidden faces near the cube, only those that matter for the piece or the moves, and the cube as large as the buttons allow; the view is chosen for each new piece, never changed in the middle of one. Today all three hidden faces always float | App | - | at 390 and 320 px, both languages: the cube is wider than in 1.34, nothing is cut, every outlined square can be seen | #258, #268 |
| 2 | The smooth zoom when hidden faces come or go: `look()` and `film()` in the 3x3's `src/draw.js` | App | 1 | no jump between two pages of `#ready=c08`; with "reduce motion" no film | #271 |
| 3 | First words and arrows say what the moves will do, then all moves of the row on one page, in all three steps. Today Beginner gets a page for each turn | App | - | `#ready=c08`, both ways: a sequence is one page, Back and ">>" still stop at the right places | #259 |
| 4 | An arrow from the piece to its place, for every sequence. Seen today: Step 2 and the twist of Step 3 have arrows; in Step 1 `D'` has one, and none was seen at `R' D2 R D` and `D F D' F'` | App | 1 | a test goes through all ready cubes, both ways, and finds no sequence that moves a piece to its place without its arrow | #265 |
| 5 | Small signs on the corners in Steps 2 and 3 (`signs.js`): tick = in its place (Step 2), yellow on top (Step 3); cross = not yet; lock = the corner at the front right of Step 2 that stays. They travel with their corner while the cube turns, as in the Bandaged 3x3 | App | 1 | the signs are right on all ready cubes, and move with the turn | #266, #276 |
| 6 | Settings with a gear: the switch for the signs, on at first (`settings.js`) | App | 5 | `apps/shared/test/_settings.cjs` passes; the choice stays after a reload | #272 |
| 7 | The click when a layer turns, "Round" first (`click.js`; design: `how-to-create-a-cube/designs/click-sound/`) | App | 6 | `apps/shared/test/_click.cjs` passes; voice off: no click | #274 |
| 8 | Icons at the top in place of the four links, with the gear (`top.js`) | App | 6 | `apps/shared/test/_top.cjs` passes; three sizes, both languages; "?" names each icon | #275 |
| 9 | The link "Tutorial" on the first screen (today there is nothing), the introduction as a step of its own before Step 1, with "Skip intro" (`tutorial.js`, as in the 3x3) | App | - | a new cube begins with the introduction, one tap jumps over it; Tutorial and back | #230 |
| 10 | The lessons of the Tutorial and, beside the cube during a step, the ones that help there: "Read the moves"; in Step 2 "In its place?"; in Step 3 "Looks broken?". Each returns to the same turn | App | 9 | from a turn in each step to the lesson and back: the same turn; also after a reload | #267, #230 |
| 11 | "1 of 4 done" in Step 3 too; today only Step 1 counts. Step 2: `no`, it has one corner first and then one sequence for three | App | - | seen in Step 3, both ways and languages | #286 |
| 12 | The words are frozen, then the missing clips, both languages; only new sentences | App | 1 to 11 | `build/voice_check.py` and `test/real_voice.cjs` pass; no sentence without its clip | - |
| 13 | A test in `test/comments.cjs` for every issue that `issues` calls "has no test": #223, #224, #226, #229 to #232, #257 to #263, #265 to #268, #271, #272, #274 to #276. Look first at the Polaris's tests (commit e981cfa5) and `apps/shared/test/` | QA | - | `node test/comments.cjs issues` names only #279 | those |
| 14 | One picture with a number at each place, how often to do the sequence. Step 3: the yellow sticker on top 0, on the right 1, in front 2, times `(R' D' R D) ×2`. Step 2d: the places of the three corners, for the corner that belongs at one of them. As `times(step)` in `guides/bandaged-3x3-tiles/figures.py`. Both sheets too, if they stay on one page | Guide | - | each number comes from `model.py` and is checked there; seen on a phone, light and dark; `tools/cheat-sheet-fit.js` passes | #285 |
| 15 | The small words in the pictures with two cubes ("below its place", "front", "left") are tiny on a phone: larger | Guide | - | as large as the small words of the single pictures, at 390 px; `tools/pictures-sharp.cjs 2x2` passes | #287 |
| 16 | Links from the steps of the guide to a ready cube at that step, as the 3x3 and Polaris guides have; today only the first page of the app is linked | Guide | - | every link opens the right step on the live site | #219 |
| 17 | **The full test once,** then one push; then the cells of the column "2x2 app" in `CAPABILITIES.md` | QA | 1 to 13 | `python3 test/qa.py live` is all ok and the site shows 2.0; `python3 tools/cube-check.py 2x2` names only #279 and what has a reason | - |
| 18 | The links of line 16 once more on the new app | QA | 16, 17 | each opens its step | #219 |

Guide lines 14 to 16 wait for nothing and are pushed on their own, after the QA's yes.

**No line, and why:**

- **Free play (#279):** Boaz wants it first in the 3x3.
- **Video:** no work, its session stays closed. #264 is done in git. #216: only new films get the logo (Boaz, 29 December: "Yes only new").
- **Figure numbers (#195):** old guides get them when Boaz says so.
- **#101, #103:** a 2x2 has no cross and no middle layer.

**What I chose, in place of a question:** sequences of Step 1 are one page too (they are like Step 2 of the 3x3); the signs begin in Step 2, because in Step 1 grey and colour already say what is done; one big version 2.0.

**What the Guide chose (lines 14 to 16):** the picture of 2d is for the corner that belongs at the front left, where the reader sees it and the corner below it. On the page the number pictures stand before the old ones; on the sheets they stand in place of the two pictures "once" and "twice" (both together don't fit on one page, and one picture for all places is the idea of #285). The links have another cube than the picture, as in the 3x3, and the page says so. "Which corner is next?" and 2c have no link of their own: the links under the next pictures show the same. `tools/2x2/app_cases.mjs` says whether each link still opens its case: run it for line 18.

**What went wrong in other cubes:** a cell said "yes" and nobody had looked. So a line is done only when its "Done when" was run. A test that clicks through many pages is cut by a time limit and then says OPEN: run the numbers in parts (`node test/comments.cjs live 173`).

**What the app chose (lines 1 to 12), for Boaz to change if he likes:**

- **Introduction:** a new cube (photos, by hand, scrambled) begins with it, three short pages, "Skip intro" beside the cube. Not a ready cube, not one from "My cubes", not after a reload, and not in "Advanced": as in the Bandaged 3x3.
- **One lesson button at a time** beside the cube: Step 1 "Read the moves", Step 2 "In its place?", Step 3 "Looks broken?". With two the cube gets too small on a small phone. All lessons are always on the page "Tutorial".
- **"Try it"** in the Tutorial opens the ready cube c08 at that step.
- **Hidden faces:** as few as cover every outlined square of the piece or round; they change only where a new one begins.
- **Signs:** tick, cross and lock only in Steps 2 and 3, on the corners of the top. They travel with their corner and change when the whole case is done. In the parity the lock travels too, and is back at the end.
- **Words:** sentences of the 3x3 app wherever they are true here, so that the voice is the same clip; 7 new ones in each language.

**What still needs Boaz** (no line waits for it):

1. To look at version 2.0 and the new pictures.
2. The Hebrew words of the films (`video/hebrew.txt`): nobody has read them over yet.
3. #216: the sample film with the logo, "2x2/Logo sample" in Drive: is it good?

**Not checked:** the films by eye and ear, the other files in Drive, print on paper, a real phone.

## Red in the full test only under load (2 January 2027, version 2.0)

`python3 test/qa.py live` was not green in one run. All of these passed when run again alone:

- `comments.cjs`: #33, #39, #82, #174, #187, #225, #256, and #166, which is open whenever one of the others is.
- `photo_page.cjs`, small phone, Hebrew ("put right, and it starts"). In the run before it was the same check in English.
  **This one was most likely a real fault of 2.0:** a new cube waited for `cubes.json` before the page changed, 3.4 s when that file came 3 s late (`tools/2x2/app_slow_start.cjs`). Repaired in 2.1: it waits for nothing.

**Why, as far as known:** for the tests of `comments.cjs` probably too little time, not a fault of the app. `qa.py` runs four tests at once, and `comments.cjs`, one of the four, runs all its issue tests at once, each with pages of its own. The error texts were not kept (`qa.py` prints only the last 14 lines of a red test), so this is not proven.

**In the next full test:** run each red one alone (`node test/comments.cjs live 33 82`; `SIZE=375,547 node test/photo_page.cjs - he`). Green alone: the load. Red alone: a real fault. A better cure, not built: `comments.cjs` runs only a few issue tests at once.
