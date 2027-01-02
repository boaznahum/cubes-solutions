# 2x2x3 (tower cube): the work plan

A new cube, planned on 2 January 2027. Boaz, 01:13, in the manager's chat: "if these two also done ask cu e creator to design new cube 2x2x3 without me don't stop till implementation". How a plan is used: [`WORKING-PLAN.md`](../../how-to-create-a-cube/WORKING-PLAN.md). The state of each line is in its issue, not here.

**Where it stands, 2 January 2027, 07:10 Israel time:** lines 1 to 18 are done (the guide, both cheat sheets, the app 1.0, the videos on paper), line 15 with the exception written below the table. Left: line 22 (App), and 19 and 20. Line 21: the films have both voices, with the drawn cube; the realistic one waits for the photos of line 20.

**Folders:** `guides/2x2x3`, `apps/2x2x3`, `tools/2x2x3`. **Labels:** `2x2x3-guide`, `2x2x3-app`, `2x2x3-video`, `2x2x3-live`. **Name on the page:** "2x2x3 Tower Cube: Beginner's Method".

## 1. What is known

### The puzzle

- A 2x2 tower, three layers high: 8 corners (three colours each) and 4 middle pieces (two colours each). No centres.
- The two 2x2 faces are on top and at the bottom. The three layers turn by quarter turns: `U`, `D`, `E` (the middle layer, like `D`). The four 2x3 sides turn only by half turns: `R2`, `L2`, `F2`, `B2`.
- So white and yellow are always on top or at the bottom, and a corner is never twisted. Corners are only in the wrong place.
- **A middle piece can be in its own place with its two colours swapped.** It looks like a flipped edge, and it is not a broken cube.
- 241,920 positions (8! x 3!). Every order of the corners goes together with every order of the middle pieces.

### The sources

| Source | What it gives | Good for us |
| --- | --- | --- |
| [Jaap's Puzzle Page](https://www.jaapsch.net/puzzles/cube223.htm), Jaap Scherphuis | The whole method, all cases, and the number of positions. On his page `R` is a half turn; here we write `R2` | **The steps and the cases of Step 3.** Complete |
| [Ruwix](https://ruwix.com/twisty-puzzles/2x2xn-cuboid-puzzles/), no author named | The same three steps, with one short sequence for the corners | **The sequence of Step 2.** Its middle layer leaves out cases: one piece fits, or none |
| [Speedsolving wiki](https://www.speedsolving.com/wiki/index.php/2x2x3) | The same three steps; a longer corner sequence (`R2 U R2 U' R2 U' D R2 U' R2 U R2 D'`), the same one for the middle; a fast method with 51 sequences | Seen only through a search, the page refused to open. Not a credit |
| [Fandom wiki](https://rubiks.fandom.com/wiki/2x2x3), [Kewbz](https://kewbz.co.uk/blogs/solutions/how-to-solve-a-2x2x3) (video), [a forum tutorial](https://www.speedsolving.com/threads/very-simple-2x2x3-cuboid-tutorial.77904/) | Seen only through a search | Not a credit |

Searched in English, German and Hebrew. No whole guide in Hebrew came up.

### Checked already

[`story_check.py`](story_check.py) solves **all 241,920 positions with the rules below and nothing else**, comparing only colours that the reader sees: 46.9 layer turns on average, 89 at most. It also prints what each sequence does. The guide's own `model.py` must show the same.

## 2. The story

Three steps, **two sequences to learn**, and one tiny one. Nothing from the 2x2 or 3x3 guide fits: their sequences need quarter turns of the sides.

| Step | Starts from | Goal | Moves |
| --- | --- | --- | --- |
| 1. White on top | any cube | four whites on top (the yellow ones are then at the bottom by themselves) | `R2`, and `R2 D R2` |
| 2. The corners in order, first the white layer, then the yellow one | Step 1 | in the first and the last layer the two stickers on each side have one colour | `R2 U R2 U' R2 F2 U' F2 U F2` |
| 3. The middle layer | Step 2 | solved | `(R2 U2) x3` |

Steps 1 and 2 don't care about the middle layer: grey in their pictures.

### Step 1: white on top

Matters: which corners have white on top. Doesn't matter: their side colours, the middle layer.

1. Fewer than two whites on top: turn the cube over.
2. **Two whites on top.** Side by side: hold them on the left. Across from each other: any hold. Then look at the bottom:

   | Whites on top | Whites at the bottom | Do | Then on top |
   | --- | --- | --- | --- |
   | side by side | side by side | turn the bottom until they are on the right, `R2` | four, done |
   | side by side | across | `R2` | three |
   | across | side by side | turn the bottom until they are on the right, `R2` | three |
   | across | across | turn the bottom until each white is below a white, `R2` | two, side by side, on both faces: the first row |

3. **Three whites on top** (Jaap). Hold the yellow one at the front right. Turn the bottom until its white is at the front left. `R2 D R2`.

At most two of these, one after the other, and white is on top. The cases of the page are six: turn it over, the four rows, three whites.

### Step 2: the corners in order

2a the first layer, the white one, on top. Then turn the cube over. 2b the last layer, the yellow one, on top: the same words again.

- **A pair:** two top stickers beside each other on one side, in one colour.
- Four pairs: this layer is done.
- **One pair:** hold it on the left. `R2 U R2 U' R2 F2 U' F2 U F2` (Ruwix). Done.
- **No pair:** the same sequence from any side. Now there is one pair: once more.
- What it does: it swaps two corners beside each other; the whole top layer also ends a quarter turn further (say so: the pair is then at the front or another side). The other layer stays as it is. It moves the middle pieces, which don't matter yet.

### Step 3: the middle layer

First turn the top until its side colours are those of the bottom layer. Now all corners are right.

- **A piece fits** when both its colours are those of the corners above and below it. One right colour is not enough.
- Turn the middle layer until **as many pieces as possible fit**, then count them:

| They fit | Hold it so | Do | Then |
| --- | --- | --- | --- |
| all four | | | solved |
| two, side by side | on the left; the wrong two are on the right | `(R2 U2) x3` | solved |
| two, across from each other | at the back left and the front right | `F2 (R2 U2) x3 F2` | solved |
| one | at the back left | `(R2 U2) x3` | count again: two fit |
| none | any side | `(R2 U2) x3` | count again |

- What it does: it swaps the two middle pieces on the right side, and nothing else. In the middle of it the cube looks broken: say so.
- Three at once never happens. At most three rounds.

Advanced, in a section of its own: two corners across in one go, `R2 U2 F2 U R2 U2 F2 U' R2 U2 F2`; three middle pieces in a circle, `R2 U D' F2 U' D` with the right one at the back left, once or twice (both Jaap).

## 3. Chosen without Boaz

He can change each of these in the morning.

| What | Chosen | Why |
| --- | --- | --- |
| The method | Jaap's steps and cases, with Ruwix's corner sequence | complete, and the fewest to learn. Jaap has one sequence for corners side by side and another for corners across; here one does both |
| Agreeing to the story | the Guide begins without it | his words of 01:13 |
| Name | "2x2x3 Tower Cube", folder `2x2x3` | the name in the shops and at Ruwix and Jaap; he said "2x2x3" |
| Colours and hold | those of the 2x2 and 3x3 guide: white on top first, then yellow; with yellow on top, blue in front and red on the right | one look on the site |
| White first, not "any colour" | white | as in the 2x2 and 3x3. Only the white and the yellow face are squares of four here |
| How far to turn the middle layer in Step 3 (the Guide, 2 January) | until the first position where a piece fits, not "as many as possible" | the same cases: in all positions the first one where any fits has the most. 37.6 turns on average, 77 at most, in place of 46.9 and 89 |
| Step 1 has rules, not "play until it works" | six cases | the page must be enough by itself |
| Jaap's 3-circle and his way for "none fits" | only in "Advanced", or left out | one sequence does the whole step |
| Pictures | drawn from the model, no realistic ones | no photos of his puzzle. Another cube's look is never taken |
| Photo of the real puzzle at the top of the page | left out for now | none there |
| App's voice, paid voice of the videos | waits | it may cost money. Until then the app shows each sentence as text |
| Videos | scripts, texts and drawn previews only, last | the same reason |

## 4. The work

Guide first. "Quick check" is the check of the line itself; the full test is one line of its own.

| No. | Work | Who | Waits for | Done when | Issue |
| --- | --- | --- | --- | --- | --- |
| 1 | `guides/2x2x3/model.py`: the puzzle, the sequences of section 2 in `CHECKS`, and a solver that follows only the page | Guide | - | `python3 model.py` passes, solves all 241,920 positions, and gives the numbers of `story_check.py` | #290 |
| 2 | `README.md` of the folder with the story, and the frame of the page: credit, contents, notation with every move before and after, the story | Guide | - | `tools/guide-rules-check.py 2x2x3` finds nothing in these sections | #291 |
| 3 | `figures.py`: the cube in the view of the 2x2 and 3x3, shadow faces, grey, outlines pink and cyan, purple arrows, phone and `-wide`, dark mode | Guide | 1 | one goal picture of each step, looked at by the QA on a phone and a computer | #292 |
| 4 | Step 1 on the page, all its cases, with the hidden bottom drawn | Guide | 2, 3 | each of the six cases has before, after and moves; `tools/guide-rules-check.py` | #293 |
| 5 | Step 2 on the page: one pair, no pair, turn over, the yellow layer | Guide | 2, 3 | as line 4, and the picture after the sequence shows the layer a quarter turn further | #294 |
| 6 | Step 3 on the page: does a piece fit (three examples: fits, colours swapped, wrong piece), the five rows of the table | Guide | 2, 3 | as line 4 | #295 |
| 7 | "Advanced", why a middle piece can look flipped, sources, "Figure 12" numbers, contact lines, logo | Guide | 4, 5, 6 | `tools/contact.py`, `tools/contents-links.js`, `tools/cube-infra/logo_tap.cjs` | #296 |
| 8 | `tools/2x2x3/all_cases.py`: reads the page, solves mixed cubes, fails when a case has no place or no picture | Guide | 7 | it passes, and fails on a page with one case taken out | #297 |
| 9 | Both cheat sheets, colour and black and white | Guide | 7 | `tools/cheat-sheet-fit.js`: one page each | #298 |
| 10 | Approve the guide, then on the site: `guides/index.html` with an icon, `README.md`, `sitemap.xml`, description, canonical link; marked "in progress" until the app is there | QA, Guide | 8, 9 | the checks of `HOW-TO-MAKE-A-GUIDE.md`, section 9, pass, and the live page is right on a phone | #299 |
| 11 | Set up the app: `NEW-APP.md`, sections 1 and 2; copy `apps/2x2`; the column "2x2x3 app" in `CAPABILITIES.md` with each cell `todo` or `no: why`; `PLAN.md` of the app | App | 10 | `tools/app-page-check.py` runs, and no row lacks a cell | #300 |
| 12 | The solution: the rules from the page, the cube against `model.py`, a referee after each case | App | 11 | all 241,920 positions solved, spoiled pages all caught | #301 |
| 13 | The guiding: both ways (explained, Advanced), ready cubes, outlines, arrows, play mode, links from the guide, English and Hebrew texts | App | 12 | `apps/shared/test/outlines.cjs`, `_kept.mjs`, `_back.cjs` for this app | #302 |
| 14 | The first screen: by hand, scramble, "My cubes", ready cubes, Tutorial, settings, help, menu | App | 12 | every row "The first screen" and "Behind it" of the list has its test | #303 |
| 15 | The photos: two faces of 2x2 and four of 2x3, any order, any way round; "Is this your cube?", "Which one is your cube?" | App | 13, 14 | no made-up set of any kind is read wrong; all ordinary ones (as they are, warmer, colder, darker; with reflections too) are read right; in hard light (very uneven, made brighter, pale), each kind counted alone, at least 90 of 100 are read right, the others ask for new photos (as the 3x3 app, `test/uneven.mjs`); from very far away or blurred the app may ask for new photos. The test prints the numbers of each kind | #304 |
| 16 | The QA's own tests: `qa.py`, one test for each issue, each seen failing once | QA | 11 | the command runs in a few minutes | #305 |
| 17 | **The one full test of the app,** then the push, the list of apps, the link at the top of the guide, "in progress" taken off | QA, App | 13 to 16 | the full test passes on the commit that is pushed, and the live app is right on a phone | #306 |
| 18 | The videos on paper: story, three steps, full; scripts, English and Hebrew subtitles, titles, descriptions, thumbnails, drawn previews without voice | Video | 10 | `make.py SCRIPT --check` passes for each script | #307 |
| 19 | The app's voice clips | App | 17 and Boaz | every sentence has its clip | #308 |
| 20 | Realistic pictures; the photo at the top; the real look in the app; the real photo sets of the app | Guide, App | 10 and Boaz's photos | one sample beside his photo, then all | #309 |
| 21 | The videos with voice and the realistic cube, in Drive | Video | 18, 20 and Boaz | `tools/drive_videos.py` | #310 |
| 22 | The photos in uneven light together with strong shine: fewer cubes that must ask again. Not by moving the limit of the app's doubt (`UNSURE`): that only hides it | App | 17 | each kind of hard light has at least 90 of 100 read right, none is read wrong, on cubes that were not used while repairing too | #311 |

**Line 15 has one exception in version 1.0** (the creator's decision, 2 January; Boaz can change it): of the three mixes of uneven light, one has 35 of 39 right (89.7%), one set under the goal. The four others ask for new photos, and three of them have strong shine. No set of any kind is read wrong, so nobody gets a wrong solution. The goal of 90 stays; line 22 is the repair.

**Line 22, where it stands** (2 January; all numbers are the App's, on made-up cubes): version 1.1 reads much better. 24 cubes kept aside and measured once, 1.0 in brackets: uneven 1, 2, 3: 22, 24, 24 right (20, 20, 22); as it is, warmer, flat 24 each; colder and darker 23; brighter 21 (18). None is read wrong. **Not done yet:** "brighter" is 21 of 24 (87.5), one under the goal. Cube 12, the strongest shine, asks more often than in 1.0. And a correction of the lines above: version 1.0 did read one newer cube wrong (89, strong shine, uneven 3); 1.1 reads it right. To go on: `photos.py`, `make_photos.py` makes the same cubes again; for the next measure take new ones, these 24 are seen now. Real photos (#309) may say more than more made-up ones.

**Line 22 in version 1.2** (2 January, made-up cubes): 48 new cubes (701 to 728, and every 7th from 733 to 866: half of them with strong shine), measured once after the code was frozen, 1.1 on the same cubes in brackets. As it is and flat 48 (48, 47), warmer 47 (47), colder 45 (43), darker 45 (45), brighter 45 (43), uneven 1, 2, 3: 43, 46, 44 (42, 46, 43). **None is read wrong; 1.1 read one wrong** (789, uneven 3), and one more on the cubes before (341, brighter). **Not done yet:** uneven 1 is 43 of 48 (89.6), one under the goal. The five that ask there are the cubes 740, 747, 796, 803 and 824, all with strong shine; one of them less, and the goal is met. A person then sees that the photos don't fit together, which photos are the least clear, and takes those again; no wrong cube is shown. All that ask have strong shine, but one. A photo of another cube isn't noticed in 4 of 1,537 sets, the same 4 as in 1.1. What was repaired: a square burnt to white is no witness, a rival is another cube, the two best cubes for each placing, and the order of the lights. Seen now, not for the next measure: 301 to 328, 334 to 467 and 502 to 635 every 7th, 701 to 728, 733 to 866 every 7th.

Side by side: 1 and 2; then 4, 5 and 6 can go in any order; 13 and 14; 16 beside them; 18 beside the app.

**Rows of `CAPABILITIES.md` that don't fit, or wait:** "A cube that can't be solved" is smaller here: any order of the corners is good, only one middle piece flipped alone, a mirrored corner or a wrong colour is not. "A smaller puzzle inside": none. Free play (#279): not yet, Boaz wants it first in the 3x3. The travelling lock (#276) is in the list (the manager's night order, 2 January). All other rows are for this cube too.

## 5. What went wrong in other cubes, and here

- **Ruwix's page looks complete and isn't.** Whoever copies it meets a middle layer that has no case. Use the table of Step 3.
- **Step 1 can run in a circle:** whites across on both faces, and `R2` without looking, brings the same case back. That is why each white must be below a white.
- **"The side is whole" is no test in Step 3:** a cube can have no whole side at all. Count pieces that fit on both colours.
- The app's outlines went out at the first turn on other cubes (#280): test them in every step from the first version.
- Tiny words in pictures with two cubes on a phone (#287, 2x2 guide): one cube below the other.
- Hidden faces too small, the back one missing (Polaris): place them as in the 3x3 guide.
- `R2` looks the same in both directions: the arrow must still say that it is a half turn. An arrow for a quarter turn is wrong here.
- The app of the 2x2 turns sides by 90 degrees, and its faces are all 2x2. Both are deep in its code: look for them first (moves, scramble, by hand, photos).

## 6. What still needs Boaz

Nobody waits for these, only the lines named.

1. Photos of his own puzzle: each of the six faces from straight above, two or three views of a corner, solved and with a layer half turned; in daylight without flash, sharp, full size. Line 20.
2. Six photos of a mixed one, as a reader would take them. Line 20.
3. May the voice be made, for the app and the videos, if it costs money? Lines 19 and 21.
4. A look at the story, the name and the colours (section 3).
5. YouTube, and closing the issues: always his.
