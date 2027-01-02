# The beginner 3x3 app: the plan

Stage 1, 2026-12-24. The request: [`../PROMPT-beginner-3x3-app.md`](../PROMPT-beginner-3x3-app.md). What the first app taught: [`how-to-create-a-cube/HOW-TO-MAKE-AN-APP.md`](../../how-to-create-a-cube/HOW-TO-MAKE-AN-APP.md). 
**Boaz's answers, 2026-12-24:** yes to every suggestion below; "Step by step" plays a sequence slowly the first time and flowing after that; yes to the marks in the guide's page.

**2026-12-25: his simple rules, in both modes** ([`../PROMPT-beginner-3x3-simple-rules.md`](../PROMPT-beginner-3x3-simple-rules.md)). They win over everything below:

- **White cross his way:** the top turns so that the place comes to the edge, the edge goes in, the top goes back. The old way (down with `F`, middle layer there and back, `F' R' D' R F2`) is gone, in the guide too. A random cube's cross takes about 12 turns, 20 at most in 200 cubes.
- **One swap** in 4b, and the app says each time that it is the same swap.
- **One corner sequence** in step 5, in Advanced too. Nobody is asked which way the corners go round (choice 6 below is gone).
- **Advanced keeps the guide's two sequences for the yellow cross (4a)**: he was asked, and Advanced can use more. Beginner has only `F R U R' U' F'`.
- `test/rules.mjs` checks the three on the finished steps, `test/stress.py` on every case that is played.

**Two comments of his, the same day, after the plan:**

- **The cube must look realistic,** as in the guide's pictures. The first app drew it flat; this one should not.
- **Simple algorithms for the beginner mode,** not all those of the guide and the video. For the last layer he settled it the same day: **one sequence for each thing to do.**
  - Yellow cross: only `F R U R' U' F'`. Held as in the guide, it makes an L of a dot, a line of an L, the cross of a line.
  - Edges to their places: only the swap, `R U R' U R U2 R' U`.
  - Corners to their places: only `U R U' L' U R' U' L`, once or twice. The reverse is never spoken of.
  - **White corners** (his issue 10, 2026-12-25), Beginner only: a corner on top that is wrong first comes to the front right, by turning the whole cube; then `R' D' R`; then its place comes to the front right.
  - `src/simple.js` does this. It holds no moves of its own: it uses fewer of the page's.
- **Two modes, then:** "Beginner" (step by step, the simple sequences) and "Advanced" (says less, waits less; for the yellow cross the guide's own two sequences).
- **A Scramble button:** unlike the bandaged cube, everybody can scramble a 3x3. The app gives a random cube and the moves to scramble one's own. **But first the photos must work.**

## 1. The rules come from the guide's page

**Marks in the guide's HTML.** They don't change how the page looks. A mark says which case it is and what the reader sees. **The moves are not in the mark:** the app takes them from the text that the reader sees, so there is no second copy that can go wrong.

```html
<li data-case="corner-front" data-at="DFR" data-white="F">White facing front: <code>D' R' D R</code>.</li>
```

32 marks: step 1 has 11, step 2 has 7, step 3 has 3, step 4a has 4, step 4b has 3, step 5 has 2, step 6 has 2. `tools/beginner-3x3/marks.py` puts them in, and checks each on `model.py`: do these moves do what the case says?

**The rest is code** in `engine.js`: the order of the steps, "turn `U` until ...", "one at a time". Each step's words have a hash. A changed sentence fails a check until someone has looked at the code.

**The engine can't cheat.** It gets the rules, the step we are in, and the 54 colours as they are now. It answers with one thing to do. It gets no cube that it can turn, so it can't try or look ahead. After every case it looks again.

It must be told the step: in step 6 the bottom looks broken, and from the colours alone it would think that it is in step 1.

## 2. The choices (all agreed)

Where the guide leaves a choice, the app needs one fixed answer. For choices 2 and 3 the order hardly matters: on 200 random cubes every way took 158 to 160 turns on average (`build/choices.py`). So it is always the one that is easiest to say.

| | The guide says | The app does |
| --- | --- | --- |
| 1 | step 1: four edges "one at a time" | blue, red, green, orange; an edge that is right is skipped, and the app says so |
| 2 | step 2: four corners "one at a time" | **first the place that is at the top front right now, then `y` to the next one** |
| 3 | step 3: "find such an edge" on top | **look at the front, right, back, left; take the first with no yellow** |
| 4 | step 3: a middle edge is stuck; which one, if several? | the same way round: the front right slot first, then `y` until a wrong one is there |
| 5 | "turn `D` (or `U`, `E`, `y`) until ..." | the shorter way: `U'`, not `U` three times. Only step 6 always uses `U'`, as the guide says |
| 6 | step 5: "look again" | the same sequence once more, if they are not all in their places |
| 7 | step 5: no corner in place, "from any side" | as the cube is held now |
| 8 | step 4b: how the cube is held | as it is held now |
| 9 | the start | white on top, blue in front. If the white layer is done already: yellow on top. Only Advanced (Boaz, 2026-12-25): from a layer that is done, in any colour; if none, from a cross; if none, white |

**Two choices about the guiding:**

| | |
| --- | --- |
| 10 | A solve is about 150 turns. One press of Next for each is a lot. **"Step by step": the first time a sequence comes, one turn for each Next. When it comes again, its turns are said and shown one after the other, and the app waits at the end.** Pause stops it anywhere |
| 11 | Step 6: before the first corner the app says that the bottom will look broken, and shows it, so that nobody stops there |

**Gaps in the guide:** none found. `model.py` solves 300 of 300 random cubes with it. One thing to know: in 4b, "swap, `U'`, swap, `U`" makes the reader turn `U` and at once `U'`, because the swap ends with `U`. The app plays it as it is written.

## 3. The photos

Six photos, any order, any way round, as in the first app. That is safe: of 500 scrambled cubes 497 fit in one way only, and of 500 with only the last layer left to solve 490 (`build/photo_ways.py`). For the rest the app never guesses: it shows the 2 to 4 cubes that fit and the reader taps theirs.

"Is this your cube?": tap a square to change its colour. Then the check: each colour nine times, every piece once, and solvable. If not, say which: a square read wrong, or a piece put in wrong.

## 4. The screens

The same as in the first app: photos, ready cubes, four dots, "Is this your cube?", guiding, "I'm lost". New:

- **At the top:** "Step 2 of 6: white corners, 3 of 4".
- **Orange outline:** the piece we take now; it stays on it during the moves. **Cyan outline:** where it goes.
- **Grey:** what doesn't matter yet, as in the guide's pictures.
- **Purple arrows** (Boaz, 2026-12-25): what an algorithm will do, only before its first turn. They come with the sentence before it (Advanced: with the name of the first turn, if there is no sentence), go when the first turn begins, and add no time. Not for each turn. Also (Boaz, 2026-12-25) for each turn that only brings something to where it must be: one round arrow on the layer that turns, from the orange piece (or, for a U in step 1, the cyan place) to where it goes, in steps 1 to 4. And for a turn of the whole cube (y, x2): from one face to the next. None for the turns between the corners of step 6.
- **The pieces that change places are orange from the first turn to the last** (Boaz, 2026-12-25): the three corners of step 5, both edges of the swap in step 4.
  - Middle layer: one, from the edge down to its place. A stuck edge: one, dashed: it only pops out. Yellow cross: always two that roll over the edge of the cube; an edge that loses its yellow goes down. The swap: one with two heads. Corners to their places: three. Turn a corner: one, from yellow up to the top.
  - None: white cross, white corners.
- **Hidden faces** float beside the cube, as in the first app.
- **Ready cubes** also start late in the method (only step 6 left, only the yellow layer left), so that one step can be practised. The last one is the hardest. Together they use all 32 cases.

## 5. The sentences

Each is one sound file, about 130 in all; some 15 exist already in the first app. A sentence of explanation is said once, the second time shorter. Drafts:

- **Start:** This is your cube. · The white face is on top, the blue face is in front. · Six steps, layer by layer. · Press Next to start.
- **Every step:** Step 1: the white cross. · The goal: a white cross on top, and each edge fits the centre below it. · Grey pieces don't matter yet. · The white cross is done already. · Step 1 is done.
- **1:** Now the white and blue edge: orange. · Its place is at the top front: cyan. · It is in the middle layer. · Turn the middle layer until the edge is in front. · Now turn the middle layer back. · It is at the bottom, white faces down.
- **2:** Now the corner for the front right: white, red and green. · It is on top, but wrong. First we take it down. · Turn D until it is right below its place. · White is in front.
- **3:** Turn the whole cube over, x2: yellow comes to the top. · This edge has no yellow. · Its front colour fits the centre now. · Its top colour is red: it goes to the right. · No edge on top without yellow: one is stuck. We lift it out.
- **4a:** Look only at the four edges on top. · A line. · An L. · A dot. · Hold the line from left to right.
- **4b:** Turn U until the right edge fits. · The back edge fits. · The back's edge is on the left. · Swap the front and left edges.
- **5:** This corner is in its place: it stays. · The other three go anticlockwise. · No corner is in its place. We do the moves once, then one is.
- **6:** From now on, don't turn the whole cube. · The bottom will look broken. That's expected: keep going. · Yellow is on the right: once. · Yellow is in front: twice. · The cube is solved.

## 6. The order of the work

1. **Plan** (this page), and Boaz's answers.
2. **The solution:** marks, `page.js`, `engine.js`, `cube.js`; the stress test with a referee after every case, and spoiled rules that it must catch.
3. **The guiding** with ready cubes, subtitles only. 4. **Boaz tries it.**
5. **Photos,** with his real cube. He sends six photos of it, scrambled; they stay out of git.
6. **The voice,** when the words are final: `video-creation-hw-server`, in its own folder `beginner-3x3-app-voice`.
7. **The site,** when he says yes. The marks change the guide's page, so they go live only then too. 8. **Hebrew** (asked for on 2026-12-25): the page is ready, right to left, with its own voice; `README.md` says how it works.

**From his review, 2026-12-25:** the cube must not change its size or place from step to step (every text line keeps its height; `test/browser.cjs` checks it). The recorded voice, not the phone's, with the voice and pace of the bandaged app: all 155 clips are there (143 new, also in Drive, "Needed by the tools, keep"; `build/voice_order.py` lists what is missing after a change of the words).

**Where it stands, 2026-12-24:** 1, 2, 3 and 5 are done. The photos work on his real cube (his words: "photos work, go on with the guiding"). The guiding, the ready cubes and Scramble are built and tested, with subtitles only; he tries them on the private page. Next: his comments, then the voice.
