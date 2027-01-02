# Bicube (Meffert's Bandaged Cube): the guide

The folder keeps its old name, bandaged-3x3-tiles; the title is the puzzle's own name since 31 December 2026 (Boaz: "there is a name for this cube ... fix the name"): Bicube on Jaap's page, Meffert's Bandaged Cube on Multiwingspan. The app is called "Bicube (bandaged) 3x3" (Boaz, 2 January 2027).

On the site since 1 January 2027 (#246). The app is linked from the page when it follows the same method (0.4). The contents box has only the sections, the steps and the sub-steps 1.1 to 2.4, and the loop (Boaz, 1 January 2027), not every sub-section. The plan and who does what: [`tools/bandaged-3x3-tiles/PLAN.md`](../../tools/bandaged-3x3-tiles/PLAN.md).

- **The puzzle:** a 3x3 on which 20 long tiles join the 26 pieces into 13 blocks, read from Boaz's photos (`tools/bandaged-3x3-tiles/photos/`): 7 pairs (corner + edge), 4 arms (centre + edge), the fixed block (red centre, yellow centre, the edge between them), the single corner white-blue-orange.
- **The hold:** white on top, blue in front, orange on the right. Red and yellow never turn. After step 1 the whole cube is turned once: orange on top, white in front, blue on the right, green on the left (`HAND` in `model.py`, `hold="orange"` in `figures.py`).
- **An arm turns round its centre and points at one of the sides next to it; that side can't turn.** So white, blue, orange and green can only turn when no arm points at them and no pair lies across their edge.
- 440 shapes x 2,520 exchanges of the pairs = 1,108,800 positions.

| File | What |
|---|---|
| `index.html` | the page. **Written by `tools/bandaged-3x3-tiles/page.py`: change the text there**, never here |
| `figures.py` | draws `img/*.svg` from the model; `NAME.svg` for a phone, `NAME-wide.svg` for a computer. **Run `tools/bandaged-3x3-tiles/real3d_guide.py` in its place:** the same pictures with the realistic cube; `figures.py` alone puts the flat ones back. A new session has no drawn cubes: first `store_from_pictures.py`, it takes them out of the live pictures, and no Blender is needed until a new cube is asked for. No `-wide` picture is higher than 790 (`HIGH`), a computer's screen |
| `cheat-sheet.html`, `cheat-sheet-bw.html` | the cheat sheets. **Written by `tools/bandaged-3x3-tiles/sheet.py`**. Two pages each (Boaz, 1 January 2027: "if more than two pages let me know"; then "Approved, do the color"), one text for both (`story`), with the steps, sub-steps and words of the guide (Boaz, the same day: the sheet before was "the old document, not follow the simplified story"): after a change of a step in `page.py`, change it there too. No advanced way on it: "we will add it later". `sheet_look.cjs` shows them, `sheet_moves.cjs` checks the gap between the moves of neighbouring cubes |
| `model.py` | blocks, blocked turns, names, count, the table `CHECKS`; `python3 model.py` must pass |
| `words.json` | the names of pieces, moves and steps, English and Hebrew; guide, app and videos read it |
| `cube.json` | the solved cube for the app: colour of each square, the two squares of each long tile; written by `python3 model.py --write` |
| `look.json` | how the real cube looks, measured on the photos |

`tools/bandaged-3x3-tiles/model_check.py` compares `model.py` with the QA's own `explore.py`, turn by turn.

**After a change:** `real3d_guide.py --store FOLDER` in `tools/bandaged-3x3-tiles/` (195 cubes, about half an hour the first time, in the background; with the same `--store` seconds after a change of arrows or words), then `page.py`, `sheet.py`, `sheet_test.py` (solves all 2,520 exchanges with only the sheets) and `page_test.py`: it solves all 440 shapes and all 2,520 exchanges with nothing but what `index.html` says, also the advanced way. A changed picture: raise `V` in `page.py`. To look: `page_shots.cjs`, `shots.cjs`, `part_shot.cjs`.

**Every step has the same order** (Boaz, 31 December: "the document need to be methodical"): starts from, goal, matters, what to do, then the cases or the example. What steps 2 and 3 share (the new hold, places, the loop) is a chapter before step 2. The example of step 1 has five short rounds (`START` in `figures.py`).

**Names** (Boaz, 31 December, late: "Why need to remember places every piece has its color code ... it belongs where these 3 faces meet exactly as in 3x3", "a corner is a much simpler name"): as on a 3x3. **Corner** = a corner with the edge stuck to it (`pair` in the code and in `words.json`), **centre** = a centre with its edge (`arm`), the red and yellow centre (`fixed`), the single corner. A corner goes home where the three centres of its colours meet. **No numbers for places**, neither in the text nor on the pictures: where a corner lies now is "top front left" (`AT` in `figures.py`).

**Step 1 is told for the hands** (Boaz: "I have no idea to apply it in my cube no method there"): find the single corner, try only the sides that meet there, turn a quarter, try again. Every free side has the single corner in it, in all 440 shapes (`page_test.py`). Its goal is "the pattern is right": where the long and the small tiles lie, without colours; only one of the 440 shapes has the solved cube's pattern. The three visible sides are enough: only three small tiles there, all of the single corner, and the arms white left, blue down, orange to the back (true for no other of the 440 shapes; `page_test.py` stops by this test).

**Goal pictures** have all three hidden sides (Boaz: "add bottom shadows in the goal of each step"); the black-and-white sheet only the back.

**Step 1 on the page goes tile by tile** (Boaz: "it's not human. This algorithm", "Let's try to do algorithm like the 3 on 3 cube that start from the white"; a trial, he hasn't judged it yet): the long white tile left, blue down, orange to the back, each by turning only what spoils nothing; then ten shapes are left, nine pictures with a sequence (`PARTS` in `model.py`, `check_parts`). 13 more pictures for the 4 + 9 cubes on which blue or orange can't get there. White, blue, orange, because then the fewest are stuck (`tile_by_tile.py`, `tile_parts.py`). 7 turns on average, 13 at most, if each part is done in the fewest turns. **The cheat sheets still have the loop below.** A sign of "ready" for any way to hold the cube (`ready_signs.py`), not on the page: the colours of the single corner are those of the three centres beside it, and all three sides there can turn.

**Before it, the loop without lists** (Boaz: "There must be a simpler way to describe it", then "Yes"): push the sides at the single corner; turn the one that moves a quarter (blue, green, white clockwise, orange anticlockwise); push the others: nothing moves, the same side again; a side moves, that one. Two: blue, green, white, orange. Stop when ready. A full circle needs no words: the side is back, so the one from before moves again. Words this short on purpose (Boaz: "we must find a simple English for it"). 58 quarter turns on average, 111 at most, from all 440 shapes (`page_test.py`, `first_stop.py`). **The rule with the arm lists below, and `ARM_LIST`, are the older way (12 turns, but each round tests three places): the app still has it.** `one_list.py`: the same with one list.

**The advanced way** (Boaz, 31 December: both on the page) is solution 1 of [Jaap Scherphuis](https://www.jaapsch.net/puzzles/bandage.htm), phases 2 to 6, in our letters: his U F R L are our R U F B. `JAAP` in `model.py`: 19 sequences, 38.8 turns on average, 59 at most. Not on the page, because not checked: his own way to the shape (phase 1) and his solution 2; the page links to them.

**Assumed on the page:** the Bicube has its blocks where Boaz's cube has them (the counts and Jaap's sequences fit; no Bicube was compared). Not tried on the real cube.

## The layer method: steps 2 and 3 of the page (since 31 December 2026, evening)

Boaz tried our own steps 2 to 4 on his cube ("four very long algorithms to do a simple move" for one case), asked for a pattern, and sent [Multiwingspan: Bandaged Cube](http://www.multiwingspan.co.uk/puzzle.php?solution=bandaged): "It's much, much simpler. Can you use it?" The site's certificate is broken, so the page itself was never opened from here: its sequences come from search results, and each is checked (`LAYER`, `CHECKS`, `check_layer` in `model.py`). Bottom layer first, the four pairs with red, then the top layer, like a 3x3.

| | To remember | Turns on average, most |
|---|---|---|
| Layer method | loop 7, home at the back 7 (ours; theirs has 13), home in front 7 (the loop with the next letters), straight home 7 (home at the back, backwards), top loop 9, last of the bottom layer 10 | 70.8, 144 |
| Ours before (below) | the six, the ending, which circle from where | 95.9, 178 |

`tools/bandaged-3x3-tiles/other_holds.py` finds the hold of another page's sequences, `layer_method.py` plays the method.

**The story of steps 1 to 3** (Boaz, 1 January 2027, his own words in the page). Step 1: each part is named after the piece that it brings ("it tooks me hours to understand why in 2.3 the corner is not in place if I just see the better name it wouldn't happen"): the white, the blue, the orange centre, the single corner. Steps 2 and 3: every step first says why the corner must be where it is, then the same two parts everywhere, **bring it to the launch position** and **bring it home**. The **launch position** (Hebrew עמדת זינוק; until 2 January 2027 "home gate", changed by Boaz for all cubes, #316) is the place from which one move goes home: top front left (2.1), bottom front left (2.2), top back left (2.4); 2.3 and 3 need none, their home is in the loop.

**Names:** the **long corners** (seven) and the **single corner**; the **loop** and the **top loop** (before: top circle).

**A corner that is not in the loop** (only in 2.1, bottom front right): one move straight home, `F' U L F U L' U2`, then "jump to step 2.2" (Boaz chose it, "A"). The whole cube is never turned in steps 2 and 3, and 2.2 has no "other way, only with the loop" any more ("take out the other way"). `loop_turned.py` still has the loop in other holds.

**Words:** a **face** of the cube, not "side" (Boaz, 1 January: "you usually use the term face").

**The bottom:** an outlined corner or centre (pink, or its place in blue) with a tile at the bottom: the picture also shows the shadow of the bottom (Boaz, 1 January: "I don't need to guess that the bottom is the red"). `P` in `figures.py` adds it by itself; the black-and-white sheet doesn't have it.

**The sheets have the same number pictures** (Boaz, 1 January 2027: "Add the number pictures to the cheat sheets"): `times-1` to `times-5`, black and white `bw-times-1` to `bw-times-5`, bigger than the picture of the last move beside them. What a number means stands once, at the start of step 2.

**Links into the app** (#270, 2 January 2027): one at the top, and "▶ See it in the app" under 14 pictures: `IN_APP` in `page.py`, the cubes are in the app's `cubes.json`.

**How a step is written** (Boaz, 1 January 2027, after the list of places with a picture for each: "Why you complvated it so much"; "highlight the all places in the loop and put number distance from home gate this is the number of times to play the loop"): **one picture** with a number at every place of the loop (`times` in `figures.py` and `page.py`), 0 = at the gate already. No list, no picture for each place, and no place that the step before has finished. Then the move from the gate home, with an arrow, and the corner at home: "It is home. Step 2.1 is finished." No "before" and "after". Each sub-step has a number (2.1.1), and its title says what it does.

## The method before it (#243, our own; steps 2 to 4 are no longer on the page, the app and the video may still have them)

A place has the name of the pair that belongs there. "The six" = `R B U R' F' U'`, backwards `U F R U' B' R'`: nearly everything in steps 2 to 4 is made of it. To remember besides: the arm lists of step 1, and the ending `F R2 B' R2`.

**Step 1: the shape.** From a scrambled cube to one on which every tile lies as when solved; the colours of the pairs don't matter. No sequence, one rule:

1. Turn a side that is free, but not the one you have just turned. Two to choose from: blue before orange before green before white.
2. Stop where another side is free. Can you stop in more than one place, look where the arm of the turning side points and take the first in its list:

   | Arm | points at |
   |---|---|
   | white | green, orange, red, blue |
   | orange | green, white, yellow, blue |
   | blue, green | red, yellow, orange, white |
3. No place frees another side: leave it, and turn the side before it again.
4. Ready when white, blue and orange are free and the arms point as on the solved cube: white and green at red, blue at yellow, orange at green. No other shape looks like that. Take this stop whenever it comes up.

**Step 2: the two white-green pairs.** The circle: `U'` the six `U` the six backwards = `U' R B U R' F' U F R U' B' R'`. It sends the pair at yellow-green-red to white-green-orange, that one to white-green-red, that one to yellow-green-red. Both pairs go home together: first the white-green-red pair to the place white-green-orange, where it waits; then the white-green-orange pair to the gate, yellow-green-red; then the circle.

**Step 3: two yellow pairs.** The same idea with `R` the six backwards `R'` the six = `R U F R U' B' R' B U R' F' U'` (yellow-blue-red → yellow-green-orange → yellow-blue-orange). The yellow-green-orange pair waits at yellow-blue-red, the yellow-blue-red pair goes to the gate, yellow-blue-orange; then the circle. The white-green pairs stay.

**Step 4: the last three pairs.** The six, then `F R2 B' R2` (yellow-green-red → yellow-blue-orange → white-blue-red), once forwards or once backwards. No parity: with four pairs home, the last three are right or go round. This circle also brings a pair to the gate of steps 2 and 3.

All cases of steps 2 and 3: `TO_WAIT` and `TO_GATE` in `model.py`.

**Checked by `model.py`:** a program that asks only where arms point, which sides are free and where a pair lies, solves all 440 shapes (begun with each free side) and all 2,520 exchanges; so every position. No later step moves what an earlier one has finished.

| Candidate | To remember | Cases for the pairs | Turns on average, most |
|---|---|---|---|
| **One sequence (recommended)** | the arm lists + **6 moves**, and `F R2 B' R2` | 10 to wait, 8 to the gate, 2 last | step 1: 12, 26; steps 2 to 4: 96, 178 (78, 134 with the best row for every case) |
| Three sequences | the arm lists + 9 + 9 + 10 moves | the same kind | step 1 the same; pairs 66, 113 with the best rows |
| Five sequences | the arm lists + 9 + 9 + 9 + 10 + 10 moves | 20, one pair at a time, no waiting | step 1 the same; pairs 55, 93 |
| Step 1 without lists | "turn a side always the same way round until another is free, then that one" | | step 1: 109, 267 |

Played by `tools/bandaged-3x3-tiles/candidates.py`. Not tried on the real cube yet.
