# The maker's leaflet: how to solve the barrel

From the four photos in Drive (IMG_5019 to IMG_5022). Maker: **FaXin**. Its name for the puzzle: "Column Magic Cube" (圆柱魔方, cylinder cube). Written here in simple English, not word for word.

## The pieces

- **8 corners.** They never change place, they only twist.
- **4 long edges**, in the middle layer.
- **8 end edges**, 4 at the top and 4 at the bottom.

The leaflet shows two colour patterns, A and B, and explains A. B is solved in the same way.

## The moves

Hold the barrel upright, with a hole in the middle of the front. Only the two top corners at the front are turned.

| Leaflet | Move | Our guide |
| --- | --- | --- |
| R | top right corner, clockwise | 1 |
| R' | top right corner, anticlockwise | 1i |
| L | top left corner, clockwise | 2 |
| L' | top left corner, anticlockwise | 2i |

## Step 1: four corners of one end

Turn each corner at the top until its flat side is up.

## Step 2: the end edges of this end

Goal: each end edge is next to the corner of its colour. Hold the empty place at the top front.

| Where is the edge? | Do | In our numbers |
| --- | --- | --- |
| Middle layer, on the right | R L' R' L | 1 2i 1i 2 |
| Middle layer, on the left | L' R L R' | 2i 1 2 1i |
| At the bottom | Turn a bottom corner until the edge is in the middle layer, then do one of the two above | |

- In the middle layer, the flat side of the edge must look at you.
- Choose one side and keep it: every end edge to the right of its corner, or every one to the left. The other end must then follow the same choice.

## Step 3: four corners of the other end

Turn the barrel over: the finished end is down. Do the same as in step 1.

## Step 4: the middle layer

Goal: each long edge is between the two corners of its colour.

| The edge goes | Do | In our numbers |
| --- | --- | --- |
| from top front to middle right | L R L' R' | 2 1 2i 1i |
| from top front to middle left | R' L' R L | 1i 2i 1 2 |
| from middle left to middle right | R L' R' L | 1 2i 1i 2 |
| from middle right to middle left | L' R L R' | 2i 1 2 1i |

The edge is in none of these places? Do any of these recipes with the other top corners, to bring it to one.

## Step 5: the last four end edges

| Case | What you see | Do | In our numbers |
| --- | --- | --- | --- |
| 1 | The back one is correct. The others must go: front to left, left to right, right to front | R' L R L' | 1i 2 1 2i |
| 2 | The back one is correct. The others must go: front to right, right to left, left to front | L R' L' R | 2 1i 2i 1 |
| 3 | Two pairs of neighbours must change places | Do 1 or 2 once, then it is case 1 or 2 | |
| 4 | Two pairs of opposite edges must change places | The same | |

## Extra: one corner is twisted

R L' R' L' R L' R' L' (1 2i 1i 2i 1 2i 1i 2i) turns only the top left corner, one third anticlockwise. All the rest stays. The leaflet says: better to avoid this case.

## The discussion with Boaz, 2 January 2027: all of this goes into the guide

Boaz: "Please memorize our discussion all must go to the guide". He calls the leaflet's method **"the new"**. Don't mix it with our old method ("dont try to combine").

### How to speak

- Three steps, in these words: **first layer, middle layer, last layer**. The corners of the last layer (turn the barrel over, make them flat) belong to the step "middle layer".
- Don't mix the step with the place where a piece is now: "the edge goes down to the middle layer" confused him while the step was the first layer. Say first which step we are in, then where the edge is.
- Words alone are hard to follow. Show a picture with the names on it: corner, edge, middle edge, first / middle / last layer (`names_picture.py`).
- Define **flat** before it is used, with a picture (`flat_picture.py`): each edge and corner has one flat side, the rest is round; flat = the flat side is on top, level with the top of the barrel.
- To compare two pictures, show **the same colour** in both, the blue edge in front.

### First layer

1. The four corners: turn each one until it is flat.
2. The edges. Hold the place to fill at the top front. Every case ends in the first one, with two recipes only:
   - The edge is in the middle layer: R L' R' L from the right, L' R L R' from the left. Its flat side must look at you; if not, take the other edge of this colour.
   - The edge is in the last layer: turn a bottom corner, sometimes two, until the edge is in the middle layer. The leaflet draws only the one at the bottom front; at the side or the back is in 97 % of the scrambles.
   - **Not in the leaflet:** the edge is in the first layer already, in a wrong place. Hold it at the top front and do R L' R' L; it goes down to the middle layer. Place after place: in about 45 % of the scrambles; always choosing another place first: still about 5 %.
3. The first layer is right when: the corners are flat; the edges are flat; all four edges are on the same side of their corners.

### The two blue edges look identical: say this early and clearly

Boaz, when he saw it: "for the human it is the same !!!! Identical like 3x3 cube where the edge has one color [...] there is ambiguity!!! There is one edge actually belong to the first layer". This is the heart of the puzzle, and the guide must say it before the first edge:

- Each colour has two edges, the same in colour and shape. Only one of them belongs to the first layer (once the end and the side are chosen); the other belongs to the last layer.
- Nobody can tell them apart in the hand. What tells them apart is how they lie: in the middle layer, beside the place to fill, the one that belongs has its flat side to you.
- The wrong one can be put in, and its colour is correct, but it isn't flat. Not noticed, it comes back at the end as two swapped edges in the last layer.

- The model as a human sees it (`leaflet_human.py`, 5,000 scrambles; the earlier solver knew which edge was the correct one): who looks at flat is always solved. Who looks only at colours ends with two swapped edges in about half of the scrambles, with all colours correct but edges that aren't flat in most others, and is solved in only about one of 15.
- So the first layer has two more cases than the leaflet shows: beside the place the flat side doesn't look at you (take the other edge), and an edge in its place with the correct colour that isn't flat (take it out with R L' R' L, bring the other one).

### By colours alone: the three edges of a colour look the same

Boaz: "for human there is no flat or round!!! Fix !!!" Run so on the model (`leaflet_colours.py`, 4,000 scrambles): by colours alone about half end with two swapped edges; the others end with all colours correct and edges that are not in their own places. So the method needs something besides the colour. The leaflet itself uses the shape in step 2 ("the surface that the needed edge turns to you is the flat one"). **Open, to be seen on a photo of his mixed barrel: how well can one see the shape on the real puzzle?** Until then no page that leans on the words flat and round; if they stay, then with photos of the real barrel, not with words.

### LEFT or RIGHT: choose one side

- RIGHT: the blue corner is on the right of the blue edge (the photos of his solved barrel). LEFT: on its left (the leaflet's pictures). Both can be solved on his barrel.
- **The same side in the first and in the last layer.** Each layer is looked at while it is at the top. The leaflet says this only in half a sentence of step 2, and not what happens if not.

### Middle layer

The four recipes of the leaflet. Needs a clear rule for a middle edge that is in none of the four pictures (80 % of the scrambles): a recipe that doesn't take out a middle edge that is already correct. There is always one.

**The same trap by colour** (Boaz: "Same for the middle edges !!!"). Each colour has only one middle edge, and it can lie in its place in one way only, so it has no identical twin. But the last-layer edge of the same colour can sit between the two corners of its colour: the colour is correct, and it is the wrong edge. When the first layer is done, 46 % of the scrambles have at least one such place (`leaflet_middle.py`). The rule for the guide: **a middle edge is round, it has no flat side.** An edge with a flat side in the middle layer is not in its place, also when its colour is correct.

### Last layer

- Three wrong: the correct one at the back, then R' L R L' or L R' L' R. Four wrong: one of the two once, then three are wrong.
- **Two swapped** (he met it on his own barrel): the corners are flat, the middle layer is done, and exactly two have a wrong colour. **Two causes; look at the edges of the first layer:**
  - One of them isn't flat: it is exchanged with the other edge of its colour. Back to the first layer: take it out, bring the other one, then do the middle and the last layer again.
  - All four are flat: the last layer is aimed at the other side than the first. Nothing to undo: aim at the side of the first layer, and three or four are wrong.
- **Boaz, holding the real barrel: "the edge cannot stick out human for t see difference".** So never say to him, or in the guide, that an edge sticks out, or "flat"/"round", as the way to find the wrong edge. The fix by colours alone (`leaflet_swap_fix.py`, side RIGHT): the two swapped edges at the top front and top left, then D' R L R' L' D (D = the bottom right corner; 3i 1 2 1i 2i 3). On the model all colours are correct after it, every time; the two edges of one colour are exchanged between the first and the last layer.
- **Boaz's explanation, the one for the guide:** the six moves replace an edge of the last layer by the identical one of the first layer. Exchanging the two edges of any ONE colour solves the two swapped edges, whichever colour it is (`leaflet_any_colour.py`: 12 positions, four colours each, always all colours correct). Exchanging a second colour brings the two swapped edges back. In the model, only one of the four colours also puts every piece in its own way; he sees no such difference on the real barrel. **Tried by him on the real barrel, 2 January: after D' R L R' L' D "it looks solved".** (Not known: whether his colour happened to be the one of the four, or the difference can't be seen on any.)
- The recipe for one twisted corner is never needed: after the corners are flat they stay flat.

### Open

- His own first layer is RIGHT; his two swapped edges are solved by the six moves.
- Does the guide teach one side (RIGHT, as in the photos) or both?
- Letters R, L or numbers 1, 2 in the recipes?
- The QA's thought: teach one side, RIGHT, and name LEFT in one sentence; it avoids one of the two causes.

Scripts: `leaflet_check.py` (the recipes), `leaflet_solve.py` (20,000 solves by the leaflet alone), `leaflet_human.py` (the same, seeing only what a human sees), `leaflet_two_swapped.py` (the last layer), `leaflet_colours.py` (by colours alone), `letters_picture.py` (the corners R, L, D and their turns), `last_layer_picture.py` (all cases of the last layer, by colours), `leaflet_middle.py` (the middle edges), `names_picture.py`, `flat_picture.py` and `flat_real_picture.py`, `middle_real_picture.py` (the pictures; the last two are the realistic barrel: it fits, it doesn't fit).

## The guide is written (2 January 2027)

Boaz: "Now rewrite the model and guide with the new approach!!!" The page, the model, the pictures and both sheets follow this method now. Found while writing, by `solve_by_page.py`:

- **Four wrong in the last layer:** the recipe once doesn't always leave three. It leaves three, two, or four again; after a second time never four. So the page says: count again, still four: once more.
- **A middle edge that fits none of the four pictures** has a simple rule: at the top on the far side of its place, the recipe of the top front **twice**; none at the top: along the middle layer, or, when its place is opposite, out to the top first.
- All mixed barrels are solved by the page's words alone; about half of them meet two swapped edges, as on Boaz's barrel.
