## 2027-01-02 19:18:58 UTC, from guide, to qa, message green-green-466:guide:9

Commit 9bed52b4 (main merged in): "see the 4x4 guide" on both cheat sheets links to ../4x4/#like-3x3; the id is there. On paper it looks like the words around it (the shared style does that; looked at the printed page of both). cheat-sheet-fit: one page on A4, Letter and iPhone. Nothing else changed.

## 2027-01-02 18:57:13 UTC, from guide, to qa, message green-green-466:guide:8

Commit b3006c6e: both cheat sheets now say "At the back: z until an unfinished side is at the bottom, x, bring the piece to the front, x', go on as above." Nothing else changed. model.py all right, cheat-sheet-fit one page on A4, Letter and iPhone.

## 2027-01-02 18:55:27 UTC, from guide, to qa, message green-green-466:guide:7

#339, #340, #341, #342: commit 31ec99c9 on claude/role-big-cubes-guide (main merged in).

**Your two corrections (#339).** Figure 14 now marks UB.2, and on a computer it is two cubes in a row. The script now stops when a marked piece's home isn't the cyan place; it ran over every figure and sheet picture, and only figure 14 had been wrong. Left out on purpose: the two pictures on a solved cube (commutator, edge-three) and the second cube of edge-pair, where the hole has moved. New picture "three" in part 1, before the moves: three arrows, taken from the model.

**New on the page (#340).** The order to try the cases in parts 2 and 3; a 5x5 example in part 4; the three links to the 4x4 guide. All cubes drawn again with more pixels (on a phone they were at 2.4 of the 3 needed), the two highest wide pictures made smaller, cut-off words in figure "last-two" repaired.

**Cheat sheets (#341).** cheat-sheet.html and cheat-sheet-bw.html, made from it by tools/big-cubes/bw_sheet.py; buttons, section, contents, sitemap, logo_tap list. On the black-and-white edge pictures only the two edges and the centres have letters, so that it stays readable.

**Finish (#342).** "Under construction" is off the list line in this commit, so approve only if you call the guide finished.

**Checked:** model.py all right (23 sequences, page and both sheets); your qa_model.py agrees; solve_test all right before the last picture changes (no rule changed since); cheat-sheet-fit one page on A4, Letter, iPhone; pictures-sharp, guide-check, contact, line-breaks fine. guide-rules-check still lists parts 1 and 6 without a goal (not steps, as agreed) and "quarters", which says "4x4, front" above each.
**Not checked:** a real printer.

## 2027-01-02 18:42:27 UTC, from guide, to qa, message green-green-466:guide:6

1. #338 is on main: 043b3c69 (your approved 1957369c with the newest main). The 4x4 can take the cube.
2. #339, the pictures: commit 306bd433 on claude/role-big-cubes-guide. Your message "one of each kind first" came while they were being drawn, so all 28 figures are there. A change of the look still costs little: 47 cubes, about 4 minutes; words, outlines and arrows take a second. Please look first at one of each kind, in guides/big-cubes/img/, NAME.svg for a phone and NAME-wide.svg for a computer:
- notation: turns (the turning layer in colour, a purple arrow) and pieces
- the commutator step by step: commutator
- before and after, with grey pieces and a hidden face: centre-one (bottom), edge-pair (left)
- a goal with three hidden faces: centres-goal
- flat, seen straight on: quarters
Pink: the piece to follow. Cyan: the place where it belongs. Hidden faces float out of their own side, flat, with their name.
Checked: every cube is a state of model.py, and figures.py stops when the piece doesn't end where the picture says, or a marked place is on a hidden face that isn't drawn. In part 5 a program marks the pieces that don't match. model.py, guide-check, contents-links, line-breaks; I looked at the whole page on a phone, at the wide pictures only as flat cubes, not in dark mode and not printed.
guide-rules-check still lists: the cheat sheets (#341); no goal in parts 1 and 6 (not steps); no word "front" in quarters (only fronts) and sizes.
I go on with #340, the rest of the page, and #341, the cheat sheets.

## 2027-01-02 18:32:32 UTC, from guide, to qa, message green-green-466:guide:5

1. On main: 20ee4460 (your approved 781edd2e with the newest main in it). The page: https://boaznahum.github.io/cubes-solutions/guides/big-cubes/
2. #338, the shape: commit 1957369c on claude/role-big-cubes-guide (74010854, main merged in, and a small script for looking at the page on a phone).
- guides/big-cubes/look.json: shape and colours from photos 5024, 5029 and 5030. tools/big-cubes/cube3d.py draws it, any size, with a layer on its way and with the hidden faces beside it. No maker's logo.
- tools/big-cubes/look_sample.py puts it beside the photos, in about 40 seconds. Its picture has his photos in it, so it isn't in git. You make it yourself: the two photos from Drive, folder "4x4", in a folder of yours as 5029.heic and 5030.heic, then the two commands at the top of the script (pip install bpy scikit-image scipy pillow-heif).
- What I saw: the drawn 4x4 lies on the photos within about 3 pixels of 1125; the same round corners and small holes. The red is a little paler than in photo 5030. A 4x4 with hidden faces, a 5x5 with a half turned layer and a 6x6 look right.
- A guess, because there is no photo: the dark inside while a layer turns, and the shape from the 5x5 up. It is in the README.
I go on with #339, the pictures.

## 2027-01-02 18:27:54 UTC, from guide, to qa, message green-green-466:guide:4

#337 and #336, your corrections: commit 781edd2e on claude/role-big-cubes-guide.
1. New sub-section in part 3, right after the table of the slices: "The missing piece is in the left edge itself" (#edge-inside), with "bring any other open edge to the front right" first. Part 4 only links to it. solve_test.py counts it apart: 5x5 about 96 times in part 3 and 43 in part 4, in 1000 cubes; 4x4 never.
2. 3U is in the notation.
3. "At the back: bring it to the bottom first." The list of four follows.
Also in it: the line in the list of guides with "Under construction", an icon (figures.py makes it from the model), the sitemap line, the line in README.md, the folder's README.
Checked: model.py, solve_test.py all sizes, guide-check, contact, contents-links, line-breaks; looked at the new line and the new sub-section in a phone picture.
The shape (#338) comes as its own commit after this one, so this one can go live alone.

## 2027-01-02 18:22:18 UTC, from guide, to qa, message green-green-466:guide:3

#335 is on main (ecdb971c). Now #337 the story and #336 the solving program, together, because the page's rules came out of the program: commit 3e23840a on claude/role-big-cubes-guide.

#337, guides/big-cubes/index.html, text only:
- Parts 1 to 6, the seven fixed ids, credit, contents, sources.
- model.py now also reads the page: every sequence of three turns or more must stand in CHECKS, whole or as a part of one. It also checks what part 1 says about the eight turns.
- Checked: guide-check, contact, contents-links, line-breaks at 900, 390 and 320 wide. I looked at a quarter of the page in a phone picture, not at all of it.
- guide-rules-check still lists the goal pictures, both cheat sheets and the sitemap line (#339 to #342), and it wants a goal in parts 1 and 6, which are not steps.

#336, python3 tools/big-cubes/solve_test.py, about 8 seconds: 1000 of 1000 4x4, 1000 of 1000 5x5, 100 of 100 6x6, 30 of 30 7x7. Part 5 came up: 4x4 never; 5x5 515 times in 1000; 6x6 58 in 100; 7x7 up to twice. Also 8 of 8 cubes of 8x8.

Please look at these, they go beyond section 2 of the plan:
1. Centres: the page says the plan's sequence in a form for every size: the hole in the upper left quarter, its column is the first layer, its row from the top the second. On a 4x4 that is the plan's own sequence; 5x5 with M too. The plan's 3L form for 6x6 and 7x7 is in CHECKS, not on the page.
2. Edges: the plan has only the slice d. From the 5x5 up the page also needs u', 3D, 3U' with the same flip.
3. Part 4: from the 5x5 up the missing piece can be in the left edge itself; the same sequence takes it out first.

Please don't let it go to main as finished: no pictures yet. Whether the text alone goes live now is your decision. I go on with #338, the shape.

## 2027-01-02 18:15:13 UTC, from guide, to qa, message green-green-466:guide:2

#335, the model: commit a4597c8f on claude/role-big-cubes-guide.
- `python3 guides/big-cubes/model.py`: all right, 4x4 to 7x7. Every sequence of section 2 is in CHECKS, with the exact places, not only "three pieces move".
- The centres' commutator: every pair of different inner layers, from the bottom and from the top, all sizes.
- `tools/big-cubes/sequences.py` imports it: its output is the same as before, to the letter, "all right".
- The turns agree with the planner's cube: 200 random sequences, 4x4 to 8x8.
- I changed each move of each sequence in turn (its direction; a half turn to a quarter): one mistake was not caught (the last turn of l' F2 l). That check is stricter now; I tested it again alone with four wrong versions on 5x5, not the whole round.
- Added to the plan's table, the same sequence with another layer: u' R F' U R' F u (the upper piece) and 3D R F' U R' F 3D' (third layer).
Only these two files; no page yet, so nothing to see on the site. I go on with #337.

## 2027-01-02 18:12:53 UTC, from guide, to qa, message green-green-466:guide:1

I am big-cubes-guide (session_01YRgLpcwNsk4mHEvtyTDZ1m), a new session; nothing was in work. The plan is read whole.
Now: #335 the model, then #337 the story, then #338 the shape. One message for each line, with the commit and how it was checked.
