# Bandaged 5x5: the work plan

## The plan of 2 January 2027: what the check found

By "Cube creator Bandaged 5x5", with [`CHECK-A-CUBE.md`](../../how-to-create-a-cube/CHECK-A-CUBE.md). **Boaz's order for the night:** both cubes (2x2 and this one) are finished today; the team works from feature to feature and doesn't wait for him. A question comes up: decide by the files, write here what you chose, go on.

**Live on that day:** the guide, both cheat sheets, app 2.41, the full video and "step 2 cases, advanced 1" on YouTube. **The method** is our own, steps 1 and 5 are the 3x3 guide with two-layer turns; the story is in [`guides/bandaged-5x5/README.md`](../../guides/bandaged-5x5/README.md). **Photos of Boaz's puzzle:** [`photos/`](photos/), the others as that README says.

**Good, nothing to do:**

- Guide: `model.py` passes, also whole solutions of 100 mixes; the words the app follows are unchanged; story, goals, hidden faces, purple arrows, contact line by eye on a phone (390 px, light).
- App: finished parts keep their colours (`_kept.mjs`, 12,685 pages); pink stays in all 2,247 turns that begin with it; the voice, "Moves", Auto, the ready cubes and the links `#ready=...&step=...` work on the live site.
- Films: all made, the links on the page are there.

**How the app work goes:** the App builds all its lines, each with a quick check of its own; then the QA runs the full test once; then **one push**, version 3.0. The shared code is on `main` (`apps/shared/README.md`): don't build it again. Examples: the 3x3 app, and the 2x2 app 2.0, made tonight from the same lines (read "What the app chose" in [`tools/2x2/PLAN.md`](../2x2/PLAN.md)). A shared file must change: only "Cube infra" does it, through the manager; go on with another line.

| No. | Work | Who | Waits for | Done when | Issue |
| --- | --- | --- | --- | --- | --- |
| 1 | The hidden faces near the cube, only those that matter for the piece, the slots or the moves, and the cube as large as the buttons allow; they change only where a new piece or case begins. Today left, back and bottom always float, far out (`OUT` 4.6), and the cube is small. Step 2 needs the face of every slot that its sentence names | App | - | at 390 and 320 px, both languages: the cube is wider than in 2.41, nothing is cut, every outlined square can be seen in all ready cubes | #258, #268 |
| 2 | The smooth zoom when hidden faces come or go: `look()` and `film()` in the 3x3's `src/draw.js` | App | 1 | no jump between two pages of `#ready=c08`; with "reduce motion" no film | #271 |
| 3 | First words and arrows say what the moves will do, then all moves of the row on one page, in all six steps. Today "Step by step" still spreads some rows over a page for each turn (seen in Steps 1, 3, 4, 5 and 6) | App | - | a test over all ready cubes finds no row on more than one page; Back and ">>" still stop at the right places (`test/substeps.mjs`) | #259 |
| 4 | An arrow before every row that moves a piece to its place. Counted over all ready cubes: there nearly everywhere; missing in Step 1 where only `Uw` turns the place to the edge (3 times) and in one corner, in Step 5 where `Uw` brings the next corner or lines up the last layer, and in 6b at the set-up and its undo (`r' U' r`, `l`) | App | 3 | a test over all ready cubes, both ways, finds none without; the second half of a twist may go without (`app_arrows.mjs none` counts them) | #265 |
| 5 | Step 5, the white cross: pink on all pieces that move, and the arrows of the 3x3 app 1.49 (the way of the sticker, the round sign, the small cube "After"); and its arrow for the turn between two corners. **One sequence** in Step by step (Q-4876: Boaz said yes) | App | 3 | `node test/like3.mjs` names only "other moves: here F R U R' U' F'" | #277 |
| 6 | **A bug:** in Step 4 the cyan outline goes out while `Uw` of a set-up turns ("Turn y2 Uw" and the like). Cause: `src/guide34.js:100` hands only the pink one to the turn (`along: orange`). The place stands still there: cyan goes along with `still: true` | App | - | `node apps/shared/test/outlines.cjs bandaged-5x5-step2 24` says ok (6 cubes: 3 of 1,738 turns wrong) | #288 |
| 7 | Small signs (`signs.js`). Step 3: a tick on a long tile that is on its face, a cross on one that isn't. Step 5: the last layer as in the 3x3. Steps 6a and 6b: a tick on a half that is home, a cross on one in a wrong place. A lock on the piece that stays while the others go round. They travel with their piece while the cube turns, as in the Bandaged 3x3 | App | 1 | the signs are right in all ready cubes, and move with the turn | #266, #276 |
| 8 | Settings with a gear: the switch for the signs, on at first (`settings.js`) | App | 7 | `apps/shared/test/_settings.cjs` passes; the choice stays after a reload | #272 |
| 9 | The click when a layer turns, "Round" first (`click.js`; design: `how-to-create-a-cube/designs/click-sound/`) | App | 8 | `apps/shared/test/_click.cjs` passes; voice off: no click | #274 |
| 10 | Icons at the top in place of the four links, with the gear (`top.js`) | App | 8 | `apps/shared/test/_top.cjs` passes; three sizes, both languages; "?" names each icon | #275 |
| 11 | The page "Tutorial" in place of the list of steps, with played lessons, and a link to a page of a lesson. Lessons: the long tiles and what blocks a turn; the 3x3 inside the 5x5 (`R` becomes `Rw`); the moves, also `r` and `f`; free and occupied slots (Step 2); "Looks broken?" (Step 5); two halves swapped (6b) | App | 1, 3 | `apps/shared/tutorial.js` in use; each lesson plays to its end and back in both languages; `#learn=...&step=...` opens its page | #230, #250 |
| 12 | The introduction before Step 1, with "Skip intro": what the puzzle is, the long tiles, the two-layer turns. **The opening of Steps 1 and 5 stays** (#93: the 3x3 flashes in cyan) and doesn't say the same again | App | 11 | a scrambled cube begins with it, a ready cube doesn't; `node test/comments.cjs 93` says FIXED | #230, #93 |
| 13 | Help lessons beside the cube during a step, back to the same turn: one button at a time. Step 1 "The 3x3 inside", Step 2 "Free or occupied?", Step 5 "Looks broken?", 6b "Two halves swapped" | App | 11 | `test/help.cjs` as in the 3x3: every way back leads to the same turn | #267 |
| 14 | The words are frozen, then the missing clips, both languages; only new sentences, 3x3 sentences where they are true | App | 1 to 13 | `build/voice_check.py` passes; no sentence without its clip | - |
| 15 | A test in `test/comments.cjs` for every issue that `issues` calls "has no test" | QA | - | `node test/comments.cjs issues` names only #279 | those |
| 16 | Links from the steps and cases of the guide to a ready cube at that step, as in the 3x3 and 2x2 guides; today only the first page of the app is linked, three times. Ids: `cubes.json`, the form: `src/link.js` (`#ready=c23&step=4.2`, `6b`, `5.middle.2`). A script like `tools/2x2/app_cases.mjs` proves that each link opens its case | Guide | - | the script finds every link right; all 11 cases of Step 2, Steps 3 to 6 and each part have one | #219 |
| 17 | The logo at the top left of the page and beside the title of both sheets: `tools/logo_on.py` | Guide | - | as on the 2x2 guide; each sheet has as many pages as before | #215 |
| 18 | The words in the pictures are tiny on a phone: measured at 390 px, 111 words in about 30 pictures are under 8 px, 16 of them under 6 ("front", "left", "front edge", "opposite slot") | Guide | - | none under 9 px at 390 px (`tools/picture-words.cjs bandaged-5x5`); nothing covers anything, light and dark | #289 |
| 19 | The goal pictures are a little less than sharp on a phone: 2.73 points, 3 are needed | Guide | 18 | `node tools/pictures-sharp.cjs bandaged-5x5` passes | #289 |
| 20 | One picture with a number at each place: Step 5, turning a white corner, how often `(Rw' Dw' Rw Dw) ×2`: 0, 1 or 2 times. Both sheets too, if their pages stay the same | Guide | 18 | each number comes from `model.py` and is in its `CHECKS`; seen on a phone | #285 |
| 21 | The descriptions of all ten films, English and Hebrew, as text files in `video/youtube/` like the 2x2's: the mail, all guides and apps, the app of this cube. English has the mail and the links by script; the Hebrew (`description-he.txt`) is checked and brought level. **No new film, and nothing is changed on YouTube** | Video | - | each of the 20 texts has the mail and the link to all guides and apps; the same texts are in Drive | #264 |
| 22 | **The full test once,** then one push; then the cells of the column "bandaged app" in `CAPABILITIES.md` | QA | 1 to 15 | `python3 test/qa.py` is all ok but for the one row of line 5, and the site shows 3.0; `python3 tools/cube-check.py bandaged` names only #279 and what has a reason | - |
| 23 | The links of line 16 once more on the new app | QA | 16, 22 | each opens its case | #219 |

Guide lines 16 to 20 and line 21 wait for nothing of the app and are pushed on their own, after the QA's yes.

**No line, and why:**

- **Free play (#279):** Boaz wants it first in the 3x3.
- **One sequence for the cross in "Step by step" (#278):** yes, it stays (Boaz, 2 January, Q-4876). In app 3.0; the guide says it too.
- **"0 of 4 done" (#281):** the app says how many tiles are not in place yet, the same thing for this cube.
- **The app's words against the guide's (#282):** there already, `test/words_of.mjs` and `test/page.mjs`; both pass.
- **Films:** the logo is only for new ones (#216, Boaz, 29 December: "Yes only new"), and the tools put it there. #125 and the pink outline in films (#109) wait until a film is made again.
- **Figure numbers (#195):** old guides get them when Boaz says so.
- **The word "front"** is missing in two drawings that show no cube from the front: one face (`face3x3`) and the names of the pieces.

**What I chose, in place of a question:** no signs in Steps 1, 2, 4 and 6c, where pink, grey and colour already say what is done and the signs would cover small squares; three shown faces at most, and never changed in the middle of a case; one big version 3.0; the picture of #285 only for the twist, because every other case of this guide is done once.

**What the guide session chose (lines 16 to 20):**

- **The cross in Step 5, one sequence (Q-4876, #278):** page and colour sheet say it as the 3x3: Beginner always `Fw Uw Rw Uw' Rw' Fw'`; Advanced also `Fw Rw Uw Rw' Uw' Fw'` for a line. `check_cross` in `model.py` goes the Beginner's way from every pattern. The black and white sheet names no sequence of Step 5, so it stays.
- Line 16: 55 links, all 11 cases of Step 2 too, made for app 3.0; `app_cases.mjs` proves each one. **Run it after every change of the app's moves:** 3.0 had moved 7 of the first 49 to another case. One link of Step 5's cross opens in Advanced: the line with its own sequence.
- Lines 18 and 19: `figures.readable` makes the words as large as the phone needs; the goal pictures are drawn with more points.
- Line 20: the picture has its words inside it, so the text that the app follows didn't change. **No picture on the sheets:** the colour one would need a fifth page on Letter paper, so it says it in words; the black-and-white one has one line for Step 5 (Boaz).

**What went wrong in other cubes:** a cell said "yes" and nobody had looked. So a line is done only when its "Done when" was run. A test that clicks through many pages is cut by a time limit and then says OPEN: run `test/comments.cjs` in its five parts (`PART=1` to `5`), three at a time.

**What still needs Boaz** (no line waits for it):

1. Answered (2 January): Q-4876, one sequence for the cross in "Step by step", as in the 3x3: yes.
2. The box "New (21 December 2026)" at the top of the guide: may it go?
3. The colour cheat sheet, first version (#109): is it good?
4. The YouTube descriptions of the two films that are online: he pastes the new text himself.

**The issue test on the live 2.41** (`test/comments.cjs`, all five parts): 68 of 72 said FIXED. #81 is open: line 5. #75, #196 and #202 failed in the full run and not when they ran alone or two at a time: on a loaded machine repeat such a test alone before you believe it; #202 alone needs more than 5 minutes.

**Not checked by the creator:** the dark mode, the sheets on paper, the app in Hebrew and in "Advanced" by eye (the tests cover both), the films by eye and ear, the files in Drive, a real phone.

### What the app chose (version 3.0)

- **One page for each row (line 3):** in the white and yellow cross the reason stands right before its turn, on the same page. A case with a setup and an undo is one page too. "Part 1 of 3" of a long sequence stays a page of its own, as in the 3x3.
- **Arrows (line 4):** an arrow shows where the piece goes; where a row leaves the piece alone (setup and undo in 6b), it shows the first layer that turns. Only the second half of a twist has none.
- **Hidden faces (line 1):** the opening of a step and the first page show all three, there the reader compares the cube. A lesson says itself what it needs.
- **Settings of a click (line 9), icons (line 10):** exactly those of `apps/shared/`.
- **Tutorial (line 11):** seven lessons, and the six steps with "Try it" on ready cube c23. A lesson is shown on a solved cube, or on c23, c08 (slots) and c22 (swapped halves). A row of moves stays on one page, as in the 3x3 (Boaz, 2027-01-01: "Keep lessons as now").
- **Introduction (line 12):** every new cube that begins with Step 1 (photos, by hand, scramble) has it, both in "Step by step" and in "Advanced"; not a ready cube, not a kept one. It doesn't speak of the 3x3: the opening of Step 1 does (#93).
- **Help lessons (line 13):** one button at a time. In 6b it stands only on the page that says that two halves are swapped, in Step 5 only while the corners are turned.
- **Words (line 14):** 86 new clips; three Hebrew clips that were cut at their loudest were made again. Other clips of the site that are a little faster or higher than usual stay: they were heard.
- **The cross in Step 5:** "Step by step" uses only `F U R U' R' F'`, as the 3x3 since its 1.50 (#278, #81: Step 5 is exactly the 3x3's).
- **A link to Step 2** now works also for cubes that begin with it: `#ready=c05&step=2.3` (line 16, #219).
- **Version 3.1:** the text stays whole after the phone is turned (#312, `apps/shared/rolled.js`); on a narrow phone the line under the cube has no indent, so "Pink: the piece. Cyan: where it goes." is one line.

