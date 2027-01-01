# Polaris Cube: the work plan

## The plan of 1 January 2027: what the check found

By "Cube creator Polaris", on Boaz's order, with [`CHECK-A-CUBE.md`](../../how-to-create-a-cube/CHECK-A-CUBE.md).

**Live on that day:** the guide, both cheat sheets, app 2.4. **The source of the method:** the video by Simply Bailey, credited on the page. **Photos of Boaz's puzzle:** [`photos/`](photos/).

**Good, nothing to do:** on the live site every issue test of the app passed (`test/comments.cjs live issues`: all "FIXED"); what a step finished stays (`test/steps_kept.mjs`); outlines stay while the moves are played; the guide has no overflow on a phone, its pictures are sharp, both sheets print on one page; contact line everywhere; the films' scripts solve the cube and pass `film.py all`.

**How the app work goes** (Boaz, 1 January, to the QA: "I want to implement all the feature then and then test them"): the App builds all its lines, each with a quick check of its own; then the QA runs the full test once; then one push.

| No. | Work | Who | Waits for | Done when | Issue |
| --- | --- | --- | --- | --- | --- |
| 1 | In "Choose a cube" (the ready cubes), Back at the top, and it stays while the list moves. Today it is only at the bottom | App | - | at 390 and 320 px, English and Hebrew: Back is seen at the top, also after scrolling to the end | #256 |
| 2 | Step 1 says it is like a 2x2: the 8 corners of the Polaris flash cyan while it says so | App | - | seen in Beginner, both languages; still with "reduce motion" | #284 |
| 3 | Cells of the app that nobody has proven: "Skip intro" (seen working today), lessons in the Tutorial, Advanced starts from what is done, "first four / last four" in Step 3, one way to do one job (the Back turn `B` is Boaz's own method) | QA | - | each cell of the "polaris app" column says `yes` after a test, `todo: what is missing`, or `no: why`; what is `todo` is a new line here | #230, and the rows |
| 4 | The 17 older "All apps" issues with no line for the Polaris: try each on the live site | QA | - | each issue has its "polaris app" line (through the manager) | see the list below |
| 5 | A test in `test/comments.cjs` for #256 to #263, #265 to #268 and #272 (today: "has no test") | QA | 1 | `node test/comments.cjs issues` names only #271, #274, #275, #276, #279 | those |
| 6 | **The full test once,** then one push | QA | 1 to 5, 10 | `python3 test/qa.py live` is all ok, and the live app shows the new version | - |
| 10 | Step 3 says which four it is on: "part 1 of 2" (the first four corners) and "part 2 of 2" (the last four), in both ways; today only the Beginner hears it, not in every solve. `test/cells.cjs` says TODO | App | - | `cells.cjs` has no TODO for Step 3, in both languages | - |
| 11 | Lessons: **not done, as Boaz said** (2027-01-01: "Keep lessons as now"): a row of turns stays on one page | - | - | closed | #230 |
| 12 | The click when a layer turns, with its settings (`apps/shared/click.js`) | App | - | as in the 3x3; voice off: no click | #274 |
| 13 | Icons at the top in place of the links, with the gear (`apps/shared/top.js`) | App | - | as in the 3x3, both languages, three sizes | #275 |
| 14 | The smooth zoom when the hidden faces appear or disappear | App | - | no jump | #271 |
| 15 | The lock and the tick travel with their piece (first look what the Bandaged 3x3 put in `apps/shared`) | App | - | the signs move with the turn | #276 |
| 16 | The star clip with voice, small enough to go into Drive | Video | - | in Drive; the QA looked at stills | #237, #228 |
| 17 | Free play, as in `how-to-create-a-cube/designs/free-play/`; first answer: can the app solve every cube that can be played? A version of its own, after 2.6 | App | 12 to 15 | a pencil on every page; Back goes on from the played cube | #279 |
| 7 | The films: joined and checked (in work today) | Video | Boaz's computer | `check_film.py` passes for the story, Steps 1 to 3 and the full video; all in Drive, in both languages | #155 |
| 8 | The short clips: finished pieces in colour; the leaf pink and its place cyan; text readable on a phone | Video | - | stills of each clip looked at by the QA | #237, #228 |
| 9 | New films and thumbnails have the logo, and the description has the email and all links | Video | 7 | seen in one still of each film; `tools/contact.py` passes | #216, #264 |

`cube-check.py` still runs the wrong "finished pieces" check for the Polaris: #283, for Cube infra.

The Guide has no line: nothing is missing that it can do without Boaz.

**The 17 issues of line 4:** #33, #38, #39, #42, #50, #57, #65, #69, #82, #90, #94, #97, #107, #127, #135 (the feature is in the list as `yes`), and #101 and #103 (line: `no`, the Polaris has no cross and no layers). #72 is closed and is part of #82.

**Boaz, 2027-01-01, "Yes"** to building the new features and the star clip: lines 12 to 16. Then, of the five missing features, free play too among them: "Those five" (line 17; before this he had said the 3x3 first).

**What still needs Boaz** (no line above waits for it):

1. #218: what is not good yet in the arrows?
2. #120: three old lines wait for him ("the drawings that you are reworking", "Right down", new photos on a plain background). Do they still hold?
3. Looking at what is live and closing it: #120, #154, #194, #201, #208, #217, #218, #220, #221, #222, #227, #228, #233, #234, #235.

**Not checked:** the films and clips in Drive, the voices by ear, print on paper, a real phone, dark mode by eye.

**What went wrong before, and here:** a cell said "yes" and nobody had looked. So a line is done only when its check in "Done when" was run.
