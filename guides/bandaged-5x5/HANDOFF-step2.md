# Bandaged 5x5, step 2 only: prompt for a new session

**2026-12-24: the page's order is the order to try** (Boaz: "you should rearrange the cases !!!! I dint want reader to remember order it is already difficult to him"). For each way a tile lies, the easiest case comes first: old 2 is now 1, old 1 is 2, old 4 is 3, old 3 is 4; 5 to 11 as before. The recipe says "Go through its cases from the top, and take the first that fits". Cases 2 and 4 no longer ask for an occupied opposite slot ("the opposite is free or occupied", "full B L/R" is out of their checks): their moves take nothing down, so they also help when 1 or 3 doesn't fit. Any other order finishes too (`step2_every_way.py`: every way a real cube can have, whatever is chosen). The real cubes for the video (`step2_video_cubes.txt`) have the new numbers; the video's script has the old ones until it is written again. Paragraphs from before 2026-12-24 use the old numbers of 1 to 4.

**2026-12-23/24: purple, and every case on its own (on `main` since 2026-12-24, Boaz: "do it publish I will review").** His rules:
- **Purple** ("any time the x is free that mean you destroy it use purple before after ... instead the dash"): the other slot from which the moves bring a tile down, and in the cube after, where that tile lies. In the green cases (1, 3, 5, 7) it must be free; in case 10 a tile stands there. Cases 2, 4, 6, 9, 11 bring nothing down: no purple. `figures.list_fig` works it out from the moves. No thin lines any more; the words "opposite slot: free / occupied" stay.
- **Cases 8 and 10** (flat on yellow): the front slot is where the orange tile lies, so it is always free and has no mark ("empty F R/L" is out of the checks). Case 8: cyan on the opposite slot, where the tile goes. Case 10: purple only (his choice).
- **No case refers to another case** ("don't refer to other images, it make iteration more complicated"): each says everything itself. Two exceptions, both his: "Next" in 10 and 11, and "The purple slot is occupied? Try case ..." in 1, 3, 5 and 7, which names the case that takes the same tile to the same slot (1 names 2, 3 names 4, 5 names 3 or 4, 7 names 6). Not in 8: there only case 10 is left, and it takes a tile down.
- **Cases 9, 10 and 11** say what changes, what stays, what to check and what comes next; "which slots are free and where the other tiles are doesn't matter" was not understood ("what who where").
- **Next** (`tools/bandaged-5x5/step2_what_unlocks.py every`: all 985 real ways with no green case): after 10 the purple tile always goes up with case 4; after 11 the orange one always can, with case 3, 4 or 5 (counted over positions it is mostly 5, but the 9 scrambled cubes that needed case 11 could all use 3 or 4, and only 3 of them 5); after 9 it isn't sure. Naming the next case is fine with Boaz ("this is different, you shorten the recipe").
- **A note at the start of step 2** says that it was improved after the video was made. Take it out when the new videos are up.
The step 2 video and the full video still show the older marks, titles and texts.

**2026-12-23: PUBLISHED.** Boaz: "Please push publish to main", and "easily solved my case with the new guide" (his real cube). The recipe of four loops and the 11 cases in three colours are step 2 on `main`, in place of the list of 11 pictures. How the page, the tables, the pictures and the tests hang together: `README.md`, "Step 2 now". The watcher's run of the same cases (021f103): 34,000 of 34,000 cubes finished (`test-runs/step2-recipe-021f103/` on its branch `claude/cool-meitner-vydxdf`); case 10 came up on about 1 cube in 225, case 11 on about 1 in 2000. The case pictures are realistic since later that day, with one orange outline round the whole long tile (Boaz chose it: "B is beautiful"; before, two squares). Open: the video (he makes it again). The paragraphs below were written while it was a preview; "NOT on main" in them is history.

**2026-12-22, night: one recipe of four loops, cases in three colours (branch `claude/practical-einstein-0pc592`, preview page, NOT on main).** Boaz's design: the recipe is the same for every case and has no case numbers: 1. colour (green, blue, grey), 2. side in front, 3. `Dw` (four positions), 4. source in front (cyan free? thin-line slot as drawn? red empty?); a fit: moves, then again with green. Green (1-5, 7, 8): a tile goes up, nothing comes down. Blue (6): it only turns. Grey (9, 11 = 4, 8 with the second slot occupied): one up, one down. `Uw` needs no loop of its own (same as `Dw` with the cube held differently). `step2_loops.py`: half of the searches need no `Dw` at all; `Dw` outside or the side outside costs about the same (0.7 `Dw` + 3.4 whole-cube turns a case, or 3.5 + 0.8); Boaz chose the side outside, because the cube is held still while `Dw` brings the tiles. Without the colours a circle is possible (129 of the 219 ways two tiles can lie); with them none was found: `step2_one_loop.py CACHE safe|ends "S-/W-/L/L2+/W2+/S2+/Y+ U S2-/Y-/L2-"`. **Fixed after the watcher's first run (499 of 500; cube `w500:227` went in a circle between cases 10 and 10 mirror):** `step2_every_way.py` now checks EVERY way the 8 long tiles can lie, in seconds; the 11 cases left 1287 ways with no case or a possible circle, and 46 of 40000 games on 8000 real start cubes ended there. New case 6 (blue): any tile standing low, `Lw2 Dw2 Lw Dw2 Lw2` / `Rw2 Dw2 Rw' Dw2 Rw2`; needs no free slot, nothing blocks it; the tile ends flat on white, its end at the back. With it the old case 6 and case 10 are not needed and are gone, and so is the last line with `r` (Boaz had not agreed to it, and that `r` can be blocked). Now 10 cases; 32000 games on the 8000 cubes: all finished and none came to a way where a circle is possible. Still 343 bad ways on paper (18 with no case, 325 with a possible circle), none met by a real cube; `step2_more_greens.py` lists cases that would close more. Case 9 and 11 are rare but needed. Boaz said yes to the new case 6 and to the side outside `Dw`; both are on the preview page.

**Then (same night): new numbers, ranks, one more green case; Boaz said yes.** The watcher's 8500 cubes: 8499 finished, `w5000:1758` (8 down) in a circle between case 6 and its mirror. New green case 5: flat on white under the free slot, `Fw2 l Fw2` / `Fw2 r' Fw2`, the OTHER back slot (not the opposite one) free; with it that cube finishes (`step2_show_cube.py PAGE.html w5000 1758 OUTDIR` draws it). Bad ways on paper: 143 (was 343). Numbers now by colour, then by how the tile lies; old -> new: 1 1, 7 2, 2 3, 5 4, new 5, 3 6, 4 7, 8 8, 6 9, 11 10, 9 11. Each case has a rank from the watcher's cubes (common, sometimes, very rare) so that the video can skip the very rare ones; Boaz makes the video again. The numbers above this paragraph are the old ones.

**Only real cubes in the tests (Boaz, 2026-12-23: "stop create fake cubes").** The watcher's run on 9655ced: 17,000 of 17,000 cubes finished. `step2_every_way.py` (and the searches `step2_more_greens.py`, `step2_way_out.py`) now look only at ways the solved cube can reach: 3,786,730. `step2_real_cubes.py PAGE STARTS` tests that list itself (a minute): none of 194,497 sequences leads out of it, and 8000 of 8000 scrambled cubes are in it; run it when `SPREAD` changes. Result for the page: from every real position it finishes, whichever case the reader picks, except **4**: all 8 tiles down, 4 lying across and 4 flat (white or yellow), no case fits; about 1 cube in 300,000 (estimate).

**Ranks (Boaz said yes, 2026-12-23):** case 5 "backup"; common "about 1 cube in 4 or more" (it was 3 until 2026-12-26: since the cases have their new order, 7 and 8 come up on about 1 cube in 4), very rare "fewer than 1 in 200".

**New case 11 (Boaz said yes, 2026-12-23), instead of the old one:** a tile lying across, `Lw2 Dw2 Lw Dw2 Lw2` / mirror (the moves of case 9), grey, no free slot and no red. No real position is left without a case or with a circle, and still 11 cases. It must stay grey: in blue a circle is possible in 72 ways. The 4 positions above (for the page before this) are closed by it. The page: `step2_human_page.py OUTDIR`; the robot that plays it with nothing else: `step2_robot.py`. The big run is the watcher's: `step2_robot.py PAGE.html new SEED N OUT.txt`.

**2026-12-22, earlier that evening: one ordered list with red outlines (same branch and preview page, NOT on main).** Boaz: "imagine you need to develop a python script that follow the document without access to model will it be able to solve?" and "all the blocking red outline disappear". So: always the first picture that fits, then again from Picture 1; no "only when nothing else goes", no undoing, nothing to remember. Pictures 1-8 keep their numbers, 9 is new (as 4, the back slot occupied: one up, one down). What decides is drawn: free slot (cyan), tile (orange), second slot (thin line, dashed free / full occupied), and exact red outlines (`step2_reds.py`: every place a tile can block, each tried alone; the rule was right at every position tried). 8 is now held with the free slot in front, the tile's end right above it; the tile goes to the opposite slot, free or occupied (with "both free" only, two tiles flat on yellow had no picture). Boaz decided: the reader goes picture by picture (not from the tile to the picture, `step2_tile_first.py`). Tools: `step2_one_loop.py CACHE safe "S- W- L L2+ W2+ U S2 Y L2"` (400 of 400 cubes, 5.5 pictures, most 9; following every choice a reader could make from the 389 cubes where the list may win nothing: never stuck, never a circle), the same with `ends` (every way the last one or two tiles can lie, 225: always a picture, never a circle). OPEN: with three tiles loose (2,576 ways) one way and its mirror have no picture (`step2_hole.py`: loose B45 B44, D52 D42, L52 L42, free the right slots of B, F, R); never met from the start cubes. Way out there: a free slot in front, `r` (mirror `l'`), one tile comes down, a picture fits again. Not on the page yet; four or more loose tiles are not checked in every way, `step2_human_page.py` (the page), `step2_robot.py` (a robot with only the page's outlines and a cube in its hand: 1,200 of 1,200 games finished, no blocked turn; Boaz's stuck cube: Picture 1 mirror, then Picture 1). Not yet followed by eye. The paragraphs below describe the versions before it.

**2026-12-22, later: labels in the titles (same branch and preview page, NOT on main).** Destination = the free slot the tile goes to. Opposite = the slot straight across the cube, on the opposite face (never the one next to it). Boaz: "just add to each picture", no groups, keep the numbers. Both are free: simple moves, 5 (`r`) and 7 (`Dw2 r2`). The opposite is occupied: 1 and 2 preserve it. 3: either; 4 as soon as 3 is blocked (Boaz didn't understand "only when nothing else goes" there; 400 of 400 still finish). 6, 8: only when nothing else goes; last of all 5 or 7 although the opposite is occupied (needed: 10 to 16 of 400 cubes stay stuck without it). Only the destination is cyan; the opposite slot has a thin mark and a word. Pictures: `step2_two_cases.py` (flat for now; realistic ones when he approves). `step2_two_free.py CACHE labels`: 400 of 400 cubes, 5.2 pictures, most 9, 6.6 blocked tries. `step2_page_on_photo.py`: his stuck cube is Picture 1 twice, nothing blocked. A blind reader (Claude, by eye) finished his cube (2 pictures), the hard one of before (4 went, 2 blocked; first version 13 blocked) and a new one (5, none blocked); its stumbles are worked into the text (opposite = follow the line over yellow; no tile lies like that; Picture 3's destination on the side). Pictures 4, 6, 8 and the last two points of "What to do" didn't come up, so nobody has tried them by eye. The paragraph below describes the version before it.

**2026-12-22, evening (branch `claude/practical-einstein-0pc592`, NOT on main): a page a person can follow, as a preview.** Boaz got stuck with two tiles down: the red outlines misled him (a tile that only touches one doesn't block), Picture 2 had no right-hand drawing, and the solver tests never look at the drawings. New design: five places a tile can be, no red outlines; try Pictures 1-3 once each, else the first of 4-8 that goes, never the same one twice in a row. Tools in `tools/bandaged-5x5/`: `step2_human_page.py` (the page and its pictures), `step2_five_places.py` and `step2_try_order.py` (random and fixed-order readers: 400 of 400 cubes finish, about 6 pictures, worst 13, about 7 blocked tries), `hand_cube.py` + `hand.sh` (a cube "in the hand" for a blind reader who only sees the page). Two blind readers (Claude, by eye): first version, one hard cube 21 pictures with 13 blocked; this version, the same cube 7 with 3 blocked, another 5 with none; Pictures 4-8 were not reached. Next: Boaz tries it on his cube; if he likes it, it replaces step 2 (page, `algs.json`, `model.STEP2_LIST`, `solve_test.py`, cheat sheet), then the watcher's big run.

**2026-12-22 (Boaz): Pictures 7a and 9 removed; the list is 11 pictures, 1-11 (old 7b = 7, old 10-12 = 9-11).** 7a was Picture 6 after a `y` turn; 9 (`s2-two`) was made for his cube. Quick checks passed; the watcher's run of a few thousand cubes was asked for (`TEST-RESULTS.md`). The table below is updated; the rest of this file is history.

**Status 2026-12-21, late night (main at the commit that adds this line): step 2 is DONE in the model.** One list of 12 pictures (1-12, 7 split into 7a/7b), top to bottom; the watcher ran it on 25,000 real cubes plus 10,000 runs with other reader choices: nothing stuck, no loop. Everything is on main; no step 2 work on any branch. **Not yet tried on Boaz's real cube**: that is the next thing (if he gets stuck, ask for photos of all 6 faces and rebuild the cube with `step2_photo_cube.py`). Read "## Step 2 as one list (current)" below first; the older sections further down describe the phase version that it replaced (kept for history).

Written 2026-12-21 at Boaz's request. He wants **a separate session that works only on step 2 problems** ("the long tiles up"), in parallel with another session that works on the rest of the bandaged 5x5 guide. Paste the block below into the new session as its first message (or say "read `guides/bandaged-5x5/HANDOFF-step2.md` and do what it says").

---

You work on **step 2 of the bandaged 5x5 guide only**, in the repository `boaznahum/cubes-solutions` (Boaz's site of twisty-puzzle solutions, GitHub Pages from `main`). Live page: https://boaznahum.github.io/cubes-solutions/guides/bandaged-5x5/#step2

## Read first

1. `CLAUDE.md` (house rules, all of them apply), `README.md` (repository root), `guides/bandaged-5x5/README.md` (the puzzle's full record: the long tiles, the plan, each step's design).
1b. `guides/bandaged-5x5/SEQUENCES.md`: every sequence and whether it works on Boaz's cube. Update its row whenever he tries one.
2. This file to the end.
3. Run `cd guides/bandaged-5x5 && python3 model.py` (every line must say `ok`) and `python3 figures.py` (redraws `img/`; must leave no change to existing pictures unless you meant one).
4. Look at Boaz's photo of the case below: `tools/bandaged-5x5/photos/step2-two-down-2026-12-21.jpg`.

## The puzzle and step 2 in short

- Calvin's Puzzle 5x5x5 Bandage Cube B455. 16 long tiles join pairs of pieces: 4 corner + edge half, 4 edge middle + T-centre, and **8 edge half + X-centre** (the ones step 2 is about). The model (`BARS` in `model.py`) matches his real cube (26 of 26 turn tests).
- A face turn plus its next layer (`Rw`, `Dw`, …) and the middle layers (`M`, `E`, `S`) are never blocked. Single outer or inner layers (`R`, `r`, `D`, `d`, `l`, …) can be blocked by a tile crossing their cut.
- **Step 1** solves the yellow layer of the big 3x3 (two-layer turns). **Step 2's goal:** the 8 edge-half + X tiles upright in the top two rows of the side faces, next to yellow, left or right of centre, on any face (step 4 sorts them). The yellow layer must stay solved. Nothing else matters.
- A tile "down" is somewhere below: **standing** in the bottom two rows of a side face, **lying** across row 4 of a side face, or **flat on white** (the bottom). Every tile keeps its side: "left stays left" (a tile left of centre, seen straight on, only ever fits a left-of-centre place).
- Hold for all of step 2: **yellow on top**. To see white, the reader tips the top away and back; never flips the cube (left and right would swap).
- Model coordinates: x to the right, y up, z towards you (front face z = 2, top y = 2, white bottom y = -2).

## Step 2 as one list (current, on main)

**What the reader does (the loop, said once at the top of step 2):** hold yellow on top; look at Picture 1, turn the whole cube (`y`) and the bottom (`Dw`) to see if the cube can look like it; no match or a tile in a red outline: next picture; a match with the red outlines clear: do its moves; then look again from Picture 1. Done when 8 tiles are up. Boaz wants to be able to solve **by the document only**.

**Marks in each picture** (`figures.list_fig`): cyan bold outline = the empty places, where tiles go (Boaz asked, 2026-12-21); red = where another tile would block; orange = the tiles the moves take somewhere. Rebuild the page part with `python3 tools/bandaged-5x5/step2_list_page.py <v>` (no line about how it was checked: Boaz, 2026-12-22) (now `?v=1221d`).

**The pictures** (`model.STEP2_LIST`; label measured on real cubes):

| # | label | ids (moves) |
|---|---|---|
| 1 | puts a tile up | s2-flat-R `Fw d Fw'`, s2-flat-L `Fw' d' Fw` |
| 2 | clears the way | s2-yellow-L `l`, s2-yellow-R `r'` (flat on yellow, front place full: the front tile drops flat on white) |
| 3 | puts a tile up | s2-p1-standing-R `Dw2 r2`, -L `Dw2 l2` (the place behind empty) |
| 4 | puts a tile up | s2-standing-R `r Dw2 r' Dw2 r'`, -L `l' Dw2 l Dw2 l` |
| 5 | puts a tile up | s2-p1-flat-L `l'`, -R `r` (the place behind empty) |
| 6 | puts a tile up | s2-unblock-lying-L `Lw' f Lw`, -R `Rw f' Rw'` |
| 7 | clears the way | s2-unblock-stand-R `Fw d' Fw'`, -L `Fw' d Fw` (a tile standing right under the empty place moves aside; was 7b; 7a, the same moves for a tile lying on the side face at the back, removed 2026-12-22) |
| 8 | clears the way | s2-unblock-wide-L `Rw' Fw l Fw' Rw`, -R `Lw Fw' r' Fw Lw'` (one tile up on the side face, the front place's tile comes down) |
| 9 | clears the way | s2-full-standing-R `Dw2 r2`, -L `Dw2 l2`: Picture 3's moves when the place behind is full (Picture 4 blocked) and no tile stands right under the empty place (`not tile F44 F54` / `F42 F52`: without it `l2` swapped two tiles back and forth, the watcher's 3 loops in 15000): the standing tile goes up, the tile behind comes down |
| 10 | clears the way | s2-full-flat-L `l'`, -R `r`: Picture 5's moves when the place behind is full (Picture 1 blocked) |
| 11 | puts a tile up | s2-two-yellow-L `l'`, -R `r`: two tiles flat on yellow in one column, both places of that column empty; the one at the back edge goes up |

Picture 2 has one more rule (conditions.py): no tile standing at the back right under the empty back place (`not tile B44 B54`); without it `l` cycled 4 tiles round the slice forever. The "clears the way" label now reads "as many tiles up as before" (a tile may go up while another comes down).

- "Clears the way" pictures end with "No tile went up: this only cleared the way. Look again from Picture 1" (link). "Puts a tile up" pictures don't repeat the loop (Boaz).
- Pictures (`list_fig` in `figures.py`, `img/s2l-<num>-<id>.svg`, `?v=1221b`): the cube big with **red outlines on all six faces** (left, back, bottom as shadow faces close to the cube, `SHADOW_D` 4.6), orange outlines on the tiles that move (also on the hidden faces), the moves, the cube after, small. Cubes for 2, 7b, 8 come from short set-ups in `STEP2_LIST` (found by inverse search), the rest are the moves undone from solved.
- Page text is written by `tools/bandaged-5x5/step2_list_page.py <version>` (rewrites step 2 from "The loop" to Step 3). Picture headings are `<h4>` and step 2 is ONE line in the contents box (Boaz 2026-12-21: the 13 pictures in the contents looked broken); keep it so. `check_step2_list` in `model.py` checks every picture. `algs.py`: the older step 2 cases (phases, flip, quarter turn, lying, flat-yellow, unblock-flat) stay in `algs.json` but are **off the page**, so the watcher can't use them.
- Tools: `step2_list_search.py` (runs the list like a reader, random choice among matches; `test "<ids>" N seed`, `search`), `step2_list_preview.py` (the artifact preview), `step2_photo_cube.py` (Boaz's cubes from photos: `TILES`, and `TILES_2` with `PHOTOS=2`).
- A preview artifact exists (private to Boaz): https://claude.ai/artifact/8D6mszZvf2qM4jGEu6fxXG (built by `step2_list_preview.py`).

**State of the tests (2026-12-21 night):** the list finished **all 1500** real cubes (seeds 1-3, 500 each), three times each with different reader choices (`step2_list_search.py stuck 500 <seed>` and `test "<page order>" 500 <seed>`), and both photo cubes (20 tries each). Before the fix: 484/500 (15 stuck: Picture 3's / 5's tile with the place behind full; 1 loop: Picture 2), then 13 more stuck in 3000 runs: two tiles flat on yellow. The watcher's run after the Picture 10 rule (a76f0ab, 8b73662b): stuck 5000 on seeds 1-5, all 25,000 finished; test page_order() 5000 seed 1 with 2 choices, 10,000/10,000. Everything passes.
New tool modes: `step2_list_search.py stuck N seed` (groups the cubes the page's list can't finish) and `make <id> <up|clear>` (a clean cube to draw a picture from).

**Next:**
1. Boaz tries the list on his real cube. If nothing fits: photos of all 6 faces, build the cube (`step2_photo_cube.py`, like `TILES_2`), say which picture fits or add a general picture (group with `step2_list_search.py stuck`; if the groups are many, tell Boaz). After any change to the list: `python3 model.py`, `python3 algs.py`, guide-check and contents-links; then ask the watcher (`session_01YRgLpatuVupjY1Dbcuhyo2`) to rerun `stuck 5000` on seeds 1-5 and `test page_order() 5000 1` with 2 choices.
2. Boaz's held question (memory note `step2-open-question-standing-under`): why no case for a tile standing right under the empty place. Picture 7 (was 7b) is that case (it clears the way). Answer it if he asks.
3. Settled: `full:1:1948` finishes with the list. A tile up "the wrong way round" can't happen (a tile is an edge half joined to an X-centre; the edge half only fits at the top edge); the page says so in a bold line (Boaz said yes): "A tile standing in a place is always the right way round. If its colour is wrong for that face, leave it: step 3 sorts the colours."
4. The cheat sheet only after Boaz says the guide is finished (it will need step 2's list).
5. Done 2026-12-22: Pictures 9 and 7a removed (see the top of this file).

**Shared files, other sessions:** the steps 1/3-6 session (`session_01YRgLpZ53e9oWhFWyKg1Uo1`) owns the rest of the page; it swapped steps 3 and 4 (3 = long tiles home, 4 = finish the 3x3; on main) and has a further renumbering on its branch `claude/admiring-knuth-gels4x` (4 = yellow centres, 5 = finish the 3x3, 6a-6c = small pieces), going to main after Boaz's review; step 2's `s2-*` ids are untouched. On an `algs.json` conflict take main's and rerun `python3 algs.py`. The README's "Open issues" list has step 2's items (4-7): keep them current. Picture headings are `<h4>` and step 2 is one line in the contents box (Boaz): the generator keeps it so. Wherever step 2 uses `y`, remind what it turns (Boaz): the loop line does.

**Boaz today (keep to it):** one list, no phases; don't hard-code his case, find general pictures; the tile that moves must be visible in the picture (old 7a); red outlines must show hidden blockers (shadow faces); say "look again from Picture 1", not "go back to Picture 1" (he read it as "do Picture 1"); picture numbers big and clear; alg ids copyable. He reviews on the live site: build, check, push to main, send the link.

## What was on the page before (the phase version, replaced)

1. **One tile down** (the other 7 up): six cases, always with the tile set up on the front by `Dw`, no back-face moves. Right-of-centre place: standing `r Dw2 r' Dw2 r'`, lying `Dw F d' F'`, flat `Fw d Fw'`; left: `l' Dw2 l Dw2 l`, `Dw' F' d F`, `Fw' d' Fw`. In the model: `STEP2`, `down_kind`, `step2_one`, `check_step2` (all 96 positions). Boaz confirmed two of the six on his cube; he doesn't remember which.
2. **Two tiles down** (section `#step2-two`, published 2026-12-21, commit a8f0f5b): **one case only**, Boaz's (below). Fix `Dw2 l Dw l`, then the one-tile moves. In the model: `STEP2_TWO`, `STEP2_TWO_DOWN`, `STEP2_TWO_MAKE`, `check_step2_two`. Picture `img/s2-two-down.svg` from `two_down_fig` in `figures.py`.

## (Done, history) Boaz's two-tiles-down case

His words: "The state is that two tiles are down on the downside of the cube. I need a solution for it… Don't try to find all other solutions. That's this case, that I can continue." And: "The solution needs a step that reduces to the case of one tile, or a move that makes one tile not block the other."

**His photo** (`tools/bandaged-5x5/photos/step2-two-down-2026-12-21.jpg`): green face toward the camera, yellow at the top (away from the camera), white bottom tipped toward the camera. As I read it:
- Green face, top two rows: green tiles at columns 1, 3, 4, 5; column 2 (left of centre) has two separate small orange pieces = **the empty place, left of centre**.
- Green face, column 4, rows 4 and 5: a green tile **standing** in the bottom two rows, right of centre. Model: edge half (1,-2,2), X (1,-1,2).
- White face, row 2 from the green edge, columns 1 and 2: an orange tile **flat on white** across the left edge. Model: edge half (-2,-2,1), X (-1,-2,1).
- The second empty place is not in the photo (it must be a right-of-centre place: on the back, left or right face).

**Why he was stuck:** the one-tile case for this place is `l' Dw2 l Dw2 l`, but the flat orange tile crosses the cut of `l`, so `l` is blocked. And `D`/`d` are blocked by the standing tile.

**Fix found and published:** `Dw2 l Dw l`. `Dw2` turns the flat tile out of `l`'s way; the standing tile goes up into the empty place. Afterwards at most one tile is down (not always the orange one; a tile that was up can come down while the orange one goes up), and the one-tile rule finishes. Checked for all 4 faces the second empty place can be on (`STEP2_TWO_MAKE` rebuilds Boaz's state for each, by a search over the step 2 moves). **Not yet tried on his cube.**

So: **first ask Boaz whether `Dw2 l Dw l` worked.** If it did, mark it tried on the page and in the README. If it didn't, get a photo of where he is now (and of the faces not in the first photo), rebuild that state in the model, and find a short fix the same way (see "How the fix was found").

## (Old plan, history)

1. **Other two-tiles-down cases.** Classify them by kind (standing/lying/flat) and by whether one tile blocks the other's case. Boaz's idea: one general set-up move that stops one tile blocking the other, then the one-tile cases. Keep the cases few (see "How Boaz works").
2. **Three or more tiles down.**
3. **A tile flat on yellow** (no solution within 6 moves was found; Boaz: "I have some idea, not now").
4. **Teach the short moves.** Boaz reached "all 8 up" with `r Dw r' Dw' r'`, `l' Dw' l Dw l`, `R d2 R'`, `Dw Lw' f Lw`, `Rw' Fw' r2 Fw Rw`, `Dw R' b2 R`. He liked `R' b2 R` (face, inner half turn, face back) and wants the page to say **when such short moves work** (the conditions), as a rule a human can see.
5. Mark on the page which step 2 cases Boaz has tried.

## How the fix was found (reuse it)

- Build his state in the model: start from solved, apply inverses of the one-tile cases (conjugated by `y` and `Dw`) and of his short moves, keep states with exactly the wanted tiles down (`tile_places`, `down_kind`, `EDGE_TILES`), and turn the cube (`y`, `Dw`) until it matches the photo.
- Search: depth-first over a small move set (`F`, `Dw`, `d`, `D`, `l`, `r`, `Fw`, `Lw`, `Rw`, `f`, `E`, `M`, `S`, each with `'` and `2`), using `allowed(state, move, BARS)` so blocked turns are skipped. Goal: fewer tiles down, the yellow layer kept (corners and edge middles with y = 2 unchanged). Depth 4 runs in seconds. Keep only fixes that work for every possibility the photo leaves open.
- Every sequence on the page goes into `model.py` with a check, and `python3 model.py` must pass before you push.

## How Boaz works (keep to it)

- Short answers, lead with the moves. He is often on a voice call or a phone: open a reply with the result.
- Fewest cases to remember. Show patterns and say why something repeats ("human likes to see patterns, and if something is repeated he likes to know why"; e.g. `f F` written `Fw`).
- Bring the moving piece to the front first (`Dw`), no back-face moves, the cube drawn from the front and right with "front" marked; a bottom view is drawn "top tipped away" with its "front edge" marked. Pictures before → after, moves written in the picture, an orange arrow for the tile that moves, orange outlines on the tiles. Use `case_fig`, `two_down_fig`, `unit`, `bottom` in `figures.py`.
- Never guess a case without a photo. Say what is checked on the model and what is only read from a photo.
- **Main, then review (Boaz, 2026-12-21):** he reviews on the live site. Build, run every check, push to `main`, check the live page, send the link. Undo is a revert. A Claude artifact preview is fine for a quick look while you work.
- Every new `<h3>` gets an `id`, a contents entry and a "↑ Contents" link; run `python3 tools/guide-check.py` and `NODE_PATH=$(npm root -g) node tools/contents-links.js`.
- Don't touch `cheat-sheet.html` until Boaz says the guide is finished.

## Working in parallel with the other session

Another session works on the same folder (step 5 and the rest). To avoid clashes:
- Change only step 2: the `#step2` section of `index.html` (and its contents entries), the step 2 parts of `model.py` (`STEP2…`, `check_step2…`) and `figures.py` (`case_fig`, `two_down_fig`, the step 2 block in `main`), and the step 2 parts of the folder `README.md`.
- Commit small and often on your own `claude/…` branch. Before every push to `main`: `git fetch origin main && git merge origin/main`, re-run `python3 model.py` and `python3 figures.py`, and check that no other step's picture changed.
- Boaz's new photos go in `tools/bandaged-5x5/photos/`, resized (at most 1400 px) with EXIF removed.
