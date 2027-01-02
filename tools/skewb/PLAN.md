# Skewb: the work plan

## The plan of 2 January 2027: what the check found

By "Cube creator Skewb", with [`CHECK-A-CUBE.md`](../../how-to-create-a-cube/CHECK-A-CUBE.md). Boaz, 07:31, to "Shall I start the Skewb now?": "Yes but be careful too many teams are on". The model is [`tools/2x2/PLAN.md`](../2x2/PLAN.md). A question comes up: decide by the files, write here what you chose, go on.

**Live on that day:** the guide, both cheat sheets, app 1.36. **No films,** and nothing begun for them. **The method:** GAN and Speedcube Australia, credited on the page; the story is in [`guides/skewb/README.md`](../../guides/skewb/README.md). **Photos of Boaz's puzzle:** [`photos/`](photos/).

**Good, nothing to do:**

- Guide: `model.py` passes; the cheat sheets print on one page each (A4, Letter, iPhone); contents links, contact line, app version; story, goals, matters / doesn't matter, hidden faces, arrows and realistic pictures by eye.
- App, on the live site: all 19 issue tests and `features.cjs` say ok; finished parts keep their colours (`_kept.mjs`); held sideways all fits (`sideways.cjs`); the first screen, the step buttons, "Back to the photos" and "Save" (`older_issues_probe.cjs`).

**Few sessions at a time:**

| Session | Work | When |
| --- | --- | --- |
| App | most of it: lines 1 to 12 | at once |
| Guide | small: lines 14 to 17 | at once; it rests after line 17, and line 19 is the QA's |
| Video | line 20 | **opened only when App and Guide rest** |

**How the app work goes:** the App builds all its lines, each with a quick check of its own; then the QA runs the full test once; then **one push**, version 2.0. The shared code is on `main` (`apps/shared/README.md`): don't build it again. The nearest example is the 2x2 app 2.1 (`look.js`, `view.js`, `signs.js`, `lesson.js`); the 2x2x3 is the newest. A shared file must change: only "Cube infra" does it, through the manager; go on with another line.

| No. | Work | Who | Waits for | Done when | Issue |
| --- | --- | --- | --- | --- | --- |
| 1 | The cyan outline stays during the turns. Today `play()` in `src/draw.js` lets it fade while the layer under it turns (`alpha: ends(f)`); 48 of 68 turns lose it, in Step 1 (`R`, `R'` and both twists). It is round the place, whatever lies there | App | - | `node apps/shared/test/outlines.cjs skewb` has no WRONG | #280 |
| 2 | The hidden faces near the Skewb, only those that matter for the piece or the moves, and the Skewb as large as the buttons allow; the view is chosen for each new piece or case, never changed in the middle of one. Today left, back and bottom always float, and the Skewb is about a third of the screen's width | App | 1 | at 390 and 320 px, both languages: the Skewb is wider than in 1.36, nothing is cut, every outlined square can be seen | #258, #268 |
| 3 | The smooth zoom when hidden faces come or go (2x2: `look.js`, `draw.js`) | App | 2 | no jump between two pages of `#ready=c07`; with "reduce motion" no film | #271 |
| 4 | First words and arrows say what the moves will do, then all moves of the row on one page. Today Beginner gets a page for each move the first time a row comes (`fresh` in `play()`, `src/guide.js`). The half turn inside the star algorithm stays a page of its own | App | - | `#ready=c07`, both ways: a row is one page, Back and ">>" still stop at the right places | #259 |
| 5 | An arrow from the piece to its place, for every row that brings one home. The star algorithm has two of its three arrows (back to top, top to front); Step 1 has none | App | 2 | a test goes through all ready Skewbs, both ways, and finds no row that moves a piece to its place without its arrow; the arrows show what the model does | #265 |
| 6 | Small signs, where colours don't say it yet. Step 2, on the four top corners: tick = yellow on top, cross = not yet. Step 4, on the four side centres: tick = matches, cross = not; lock = the centre that matches and stays during the star algorithm. They travel with their piece while the Skewb turns | App | 2 | the signs are right on all ready Skewbs, and move with the turn | #266, #276 |
| 7 | Settings with a gear: the switch for the signs, on at first (`settings.js`) | App | 6 | `apps/shared/test/_settings.cjs skewb` passes; the choice stays after a reload | #272 |
| 8 | The click when a layer turns, "Round" first (`click.js`; design: `how-to-create-a-cube/designs/click-sound/`) | App | 7 | `apps/shared/test/_click.cjs` passes; voice off: no click | #274 |
| 9 | Icons at the top in place of the four links, with the gear (`top.js`) | App | 7 | `apps/shared/test/_top.cjs` passes; three sizes, both languages; "?" names each icon | #275 |
| 10 | The link "Tutorial" on the first screen, the introduction as a step of its own before Step 1, with "Skip intro" (`tutorial.js`). What the first page says and shows today (two corners turn) goes into it. A new Skewb waits for no file before its page changes (the fault of the 2x2 2.0) | App | - | a new Skewb begins with the introduction, one tap jumps over it; Tutorial and back; it starts at once also when `cubes.json` comes 3 s late | #230 |
| 11 | The lessons of the Tutorial and, beside the Skewb during a step, the one that helps there: Step 1 "Read the moves", Step 2 "Which way to hold it?", Steps 3 and 4 "The star algorithm". One button at a time; each returns to the same turn | App | 10 | from a turn in each step to the lesson and back: the same turn; also after a reload | #267, #230 |
| 12 | The words are frozen, then the missing clips, both languages; only new sentences, and sentences that another app has already said in the same words | App | 1 to 11 | `build/voice_check.py` and `test/real_voice.cjs` pass; no sentence without its clip | - |
| 13 | A test in `test/comments.cjs` for every issue that `issues` calls "has no test": #209, #211, #213, #223, #224, #226, #229 to #232, #257 to #263, #265 to #268, #271, #272, #274 to #276, #280. Look first at `apps/2x2/test/comments.cjs` and `apps/shared/test/` | QA | - | `node test/comments.cjs issues` names only #279, and #312 while infra has it | those |
| 14 | The logo on the page and on both cheat sheets; a tap shows it big (`HOW-TO-MAKE-A-GUIDE.md`, "The logo") | Guide | - | as on the 2x2 guide; `tools/cheat-sheet-fit.js skewb` still says one page each | #215 |
| 15 | For a phone: the small words in the pictures (the twist cases 7.4 px at 390 px wide, others from 9) as large as in `hold.svg`, 10.9; `photo-hold.png` is not sharp (2.36, needs 3): cut it again from `photos/solved-blue-front-yellow-top.jpg`; the story table is wider than a screen of 320 px | Guide | - | no word under 10.9 px at 390 px; `tools/pictures-sharp.cjs skewb` and `tools/line-breaks.js skewb 320` name nothing on the page | #313 |
| 16 | Links "▶ ... in the app" under the pictures, each to a ready Skewb at the same case: today only the first page of the app is linked. `node test/link.mjs list` shows every address | Guide | - | every link opens the right case on the live site; no link where no ready Skewb has the case | #219 |
| 17 | The checks at the end of `HOW-TO-MAKE-A-GUIDE.md`, then one push of lines 14 to 16, after the QA's yes | Guide | 14 to 16 | the live page on a phone, light and dark | - |
| 18 | **The full test once, before the push,** then one push; then the cells of the column "skewb app" in `CAPABILITIES.md` | QA | 1 to 13 | `python3 test/qa.py` is all ok before the push and `qa.py live` after it, and the site shows 2.0; `python3 tools/cube-check.py skewb` names only what has a reason here | - |
| 19 | The links of line 16 once more on the new app | QA | 16, 18 | each opens its case | #219 |
| 20 | The films on paper: story, one for each of the four steps, full; scripts, English and Hebrew subtitles, titles, descriptions with the address and all links, thumbnails with the logo, drawn previews without a voice. No paid voice. Folder `tools/skewb/video/`; the example is the 2x2x3 (#307) | Video | 17, 18 | `make.py SCRIPT --check` passes for each script; the previews are in Drive | #314, #216, #264 |
| 21 | The films with voice and the realistic Skewb, in Drive | Video | 20 and Boaz | `tools/drive_videos.py` | #315 |

**A check that is red in the full run and green alone: find the cause.** In the 2x2 it was a real fault, not the load. Known here: "page after a jump" (Advanced) did that in December. Keep the whole text of a red test: `qa.py` prints only its last 14 lines.

**No line, and why:**

- **Free play (#279):** Boaz wants it first in the 3x3.
- **The last line of the rolling text (#312):** infra has it. Not reproduced here by turning the phone from upright to sideways and back to a narrow one; the way of the issue (voice off, begun sideways) was not tried.
- **Numbers at each place (#285):** no step repeats one sequence until a piece is home. Each twist of Step 1 has a sequence of its own, done once; in Steps 2 to 4 the number of rounds depends on how many pieces are right, not on a place.
- **The guide's link to the app (#270):** is for the Bandaged 3x3; the Skewb guide has it at its top.
- **"1 of 4 done" in Steps 2 and 4 (#286):** the signs of line 6 and the sentences say how many.
- **Figure numbers (#195):** old guides get them when Boaz says so.
- **#101, #103:** a Skewb has no cross and no middle layer.

**What I chose, in place of a question:** the films come last and without a voice, because nobody has ordered them before and the voice costs money; signs only in Steps 2 and 4, because in Steps 1 and 3 grey and colour already say what is done; one big version 2.0.

**What went wrong in other cubes:** a cell said "yes" and nobody had looked. So a line is done only when its "Done when" was run. A test that clicks through many pages is cut by a time limit and then says OPEN: run the numbers in parts (`node test/comments.cjs live 148 152`).

**What still needs Boaz** (only line 21 waits for it):

1. To look at version 2.0, the guide with the logo and the links, and then the previews of the films.
2. Films with voice: does he want them, and may the voice cost money? (line 21)
3. To solve his real Skewb once from the page: nobody has done it yet (#113).

**Not checked:** print on paper, a real phone, the clips by ear, the Hebrew by a reader.
