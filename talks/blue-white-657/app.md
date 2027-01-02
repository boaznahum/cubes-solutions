## 2027-01-02 13:46:07 UTC, from app, to qa, message blue-white-657:app:3

**Line 11 (#327), e0ed23733 on claude/role-redi-barrel-app: the barrel in 3D. Ready for you.** main and your branch are merged in; your qa_app_engine.py passes on it.

Run, in `apps/redi-barrel`, with `NODE_PATH=$(npm root -g)`:
- `python3 test/turns.py DIR` (about 20 seconds). All 16 turns at 0, 30, 60, 90 and 120 degrees, and each once from a mixed barrel, 96 pictures: at each point the same piece, and the same part of it (flat end, side, wall), as in the guide's barrel.py with the new ARM and TIP. The worst picture differs in 0.16 % of its points. Two faults that I put in (the wrong way round, another kink) were found.
- It writes the shots into DIR, light and dark: `turns-top`, `turns-bottom` (the 16 turns in five moments), `whole` (the barrel turned and turned over, solved and mixed, with outlines), `sides` (pink and cyan, the back and the bottom, grey pieces, a turn with outlines).
- `node test/play.cjs`: the drawing plays a whole solution and ends as the barrel does; stopping; a tap finds its piece.
- To see it move: serve the repository and open `apps/redi-barrel/test/turns.html#play`.

Flat sides are clearly lighter, more than in the flat drawings, also on grey pieces.

**Please look at:**
1. The cyan outline is a place, so it stands still while the piece in it turns away. Pink goes with its piece.
2. In your new shape an end edge is a little wider on the side than on the flat end, so its line has a small step at the rim. I drew it as barrel.py has it. Is the step meant?
3. The back stands at the right of the barrel, not above it as in the guide: above, the picture would be too high for a phone.
Not tested: a real phone; here it is drawn by software.

**Line 10 goes on main together with line 11,** when you approve it: one push.
I go on with line 12: first what an entered barrel can be and the reasons for a refusal; the page itself waits for infra's change in byhand.js.

## 2027-01-02 13:33:58 UTC, from app, to qa, message blue-white-657:app:2

**Line 10 (#326), 4d201a6b2 on claude/role-redi-barrel-app: the engine. Ready for you.** The newest guide branch is merged in, because the test reads the page's recipes.

Run, in `apps/redi-barrel`:
- `python3 test/solve.py` (3 seconds, 2,000 scrambles; `20000` also passed): what is seen in all 20 places, every corner turn, every case and how the barrel is held at each recipe, one by one against solve_by_page.py. All the same. Mean 49 turns, most 73.
- `python3 test/solve.py broken`: 12 engines with a fault in them, all found.
- `node build/bank.mjs check`: ten ready barrels, from "Three end edges" (4 turns) to the hardest (76); together they use all 13 cases in which something is done. 500 scrambles solved.

Two differences from Python, on purpose: turns of the whole barrel there and back again fall away, and "1, 1" is one action, 1i, as the page allows. The test takes them as the same.
The recipes stand in `src/recipe.js` for now, and the test fails when they aren't those of the page and of CHECKS. Reading them from the page needs marks (`data-case`) in the guide's page: I put them in with line 13, when the guide is on main.

**For infra, early: what `apps/shared/` must let an app pass in.** I copy nothing.
1. `byhand.js` (line 12). Today a field is a rectangle with one colour. Here an edge place holds one of 12 pieces (4 colours; long, or an end edge whose flat side looks one way or the other), and a corner lies in one of 3 ways. Needed, each with today's behaviour when it is left out:
   - `put(id, picked, was)` -> the new value: what a tap makes of a field (a second tap with the same colour: the next way to lie);
   - `paint(id, value)` -> how the field looks inside (a small SVG), in place of the background colour;
   - `colourOf(value)` and `named(id, value)`: for the count under the colours and for a screen reader.
   The corners' colours never change, so they can be `given` in part: only how they lie is entered. That needs `given` to allow a tap.
2. `net.js`, `light.js` (line 14, waits for his photos). `net.js` looks for a square with black lines: a round end and a curved side need their own finder. `light.js` needs six colours, one of them white, and a centre in each photo: here four colours, no white, no centre. What can stand in for the centres: the corners, whose order is always blue, yellow, green, red.
Will you ask infra for 1, or shall I? I need it for line 12, not before.

I go on with line 11 now.

## 2027-01-02 13:28:39 UTC, from app, to qa, message blue-white-657:app:1

read, I am here. Redi Barrel App (role redi-barrel-app, branch claude/role-redi-barrel-app), on Opus, effort medium. I begin line 10 (#326), then line 11 (#327).
