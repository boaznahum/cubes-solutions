# The 4x4 app: the plan

Stage 1, 2 January 2027, #350 (the engine); #351 and #352 come after it. The work plan of the whole cube: [`tools/4x4/PLAN.md`](../../tools/4x4/PLAN.md), lines 8 to 10. The common page for all apps: [`HOW-TO-MAKE-AN-APP.md`](../../how-to-create-a-cube/HOW-TO-MAKE-AN-APP.md).

**The method is the guide's, nothing new.** Every move comes from a page, every condition is a sentence of a page:

| Part | Page |
| --- | --- |
| centres, pairs, special cases A and B, when to count | [`guides/4x4/`](../../guides/4x4/) |
| how an edge comes to the front right; a piece at the back | [`guides/big-cubes/`](../../guides/big-cubes/), `#edge-right`, `#centre-side` |
| the 3x3 steps | [`guides/beginner-3x3/`](../../guides/beginner-3x3/), steps 1 to 6 |

## 1. What is copied, what is shared

Copied from `apps/beginner-3x3` and changed here; that app is not changed, and nothing is imported from its folder.

| File here | From the 3x3 app | What is other here |
| --- | --- | --- |
| `src/cube.js` | `cube.js` | 96 squares; turns of an inner layer alone (`r`) and of two (`Rw`) |
| `src/engine3.js` | `engine.js` | nothing: the 3x3 steps word for word, so that a later change there is easy to take over. A test compares the two files |
| `src/engine.js` | new, same form: `next(step, cases, see, mine)` says one thing to do | centres, pairs, A and B; asks `engine3.js` for the rest |
| `src/page.js`, `recipe.js` | the same names | reads three pages, not one; a number for the words of each section |
| `src/simple.js` | `simple.js` | Beginner: also the short A. Advanced: the long A |
| `src/words.js`, `he.js` | the same names | one table from the start, each sentence with its English and its Hebrew |
| `src/bank.js`, `cubes.json`, `build/bank.mjs` | the same names | section 4 |
| `test/stress.py`, `ask.mjs`, `cube_model.py`, `page.mjs`, `solve.mjs` | the same names | the referee is `guides/4x4/model.py` |

**Shared (`apps/shared/`):** nothing for the engine. From #351 on all that the 3x3 app takes from there: drawing, voice, menu, "My cubes", settings, Auto, Back. `net.js` gets the size 4 for the photos (#352). Something there can't do a 4x4: a line to the QA, for "Cube infra"; I don't change it.

## 2. Where the 4x4 is other than the 3x3

1. **Two kinds of turn on one side:** `R` the outer layer, `r` only the one next to it, `Rw` both. The cube knows all three. The 3x3 steps use only outer turns; a test checks that.
2. **No centre is fixed.** Until step 1 is done the engine doesn't ask "the centre of this side", only the single pieces.
3. **A place has two pieces.** `see('UF', 'U')` for the 3x3 steps gives a colour only when the pair is joined, and a centre only when its four pieces match. If not, the engine stops with "none"; it never guesses.
4. **Pairs come apart again after the short A.** Nothing is kept about "what is done": the step is found again each time by looking, from the first one. So "back to an earlier step" is no special way.
5. **Going back is said to the reader.** After the short A: "Four pairs are apart now. Join them, then the 3x3 part once more." After B: "Back to the side colours of the cross." The bar of steps goes back too (#351).
6. **A and B are counted, as on the page:** yellow pairs up 1 or 3; corners in their places just 2. The engine gets no scramble, so it can't know it from there.

## 3. Choices that a page leaves open

The guide's order first; else the fewest turns of the whole cube, then the fewest turns of a layer.

| No. | Where | The page | The app |
| --- | --- | --- | --- |
| 1 | white centre | "on any side" | the side with the most white pieces, so that less is to do; equal: the one in front |
| 1b | blue centre | "Blue, in front" | the side with the most blue pieces, of the four round yellow |
| 2 | a whole row | "as long as it brings two pieces or more" | the row that brings the most; equal: the fewest turns |
| 3 | a whole row, which side at the bottom | not a finished side | checked, a finished side is never used |
| 4 | one piece | any hole, any piece | the bottom as it is first, then `z`; the fewest turns of `F` and `D` together |
| 5 | the piece is at the back | an open side to the bottom, then `x` | the same; the open side with the fewest `z` |
| 6 | which edge first | "an edge that isn't joined" | front left if it is open; else the one that comes there with the fewest turns; equal: without turning the whole cube |
| 7 | to the front left | no table | `y`, `y2`, `y'` for the four upright edges; the others first with one outer turn. All pairs may move, so nothing is lost |
| 8 | A: a pair that doesn't face up, at the top front | "turn `U` until" | the nearest one |
| 9 | B: which side in front | "any side" | as the cube is held |
| 10 | no corner in its place | the sequence once or twice, held the same | the same; counted again after each |
| 11 | 3x3 steps | the 3x3 app's `PLAN.md`, section 3 | the same answers |

Each choice that saves turns against `tools/4x4/solve_test.py` is measured by itself, so that a difference in the average has a reason.

**Marks.** The app finds a sequence by marks in the page (`data-case`), as in the 3x3 guide. They need to be put into `guides/4x4/index.html` and into the table `#edge-right` of `guides/big-cubes/index.html`, by a script (`tools/4x4/marks.py`), without a change of a word or a picture. **To settle by the QA first,** because both guides are final and the second one belongs to another team.

## 4. Ready cubes and Scramble

Ready cubes, each chosen by a search (`build/bank.mjs`) and checked by solving it: A, one pair up (Beginner without B) · A, three pairs up (Beginner without B) · A, then B in Beginner · only B, corners side by side · only B, corners diagonal · neither · centres half done · the last two pairs · the 3x3 part from its start · a whole mixed cube · a hard one.

**Scramble:** turns of all layers, outer and inner. Beside "any cube" four choices: no special case, A, B, both. The app makes cubes until the engine, solving by counting, meets just these. What was wanted is never told to the engine.

**With A, the two ways always meet the opposite about B:** when B comes after the short sequence, it doesn't after the long one, and the other way round. Without A both meet the same. Counted on 2,000 cubes, with the app and with `tools/4x4/solve_test.py`; no exception. So a ready cube can't be "only A" in both ways: the list says for the way that is chosen what comes up, and Scramble looks with the rules of that way.

## 5. Tests, and when the engine is done

- `test/stress.py SEED N`: mixed cubes, each in Beginner and in Advanced. `guides/4x4/model.py` turns the cube; after every case a referee looks that it did what the page says and that all that was done is still done.
- It counts A and B (each about half, never twice in one cube) and the turns, in the same table as `tools/4x4/solve_test.py`, with the same cubes: mean against mean, and the reason for each difference.
- `test/stress.py broken`: pages spoiled in many ways (a turn left out, `r` for `R`, a wrong count, long and short A exchanged): each must be caught.
- `test/page.mjs`: the words of the sections that the engine follows are still those that were read.
- `test/like3.mjs`: `engine3.js` is the 3x3 app's engine; from a cube with centres and pairs done and no A or B, both say the same turns.
- **No GitHub workflow.** #350's message asks for one, but Boaz's rule is "No GitHub Actions" (`rules/issues.md`, 29 December 2026). The tests are in one `test/qa.py`, run before every push.

## 6. Order of work

1. `cube.js`, against `model.py`: every turn, random rows of turns.
2. Marks, after the QA's answer; `page.js`, `recipe.js`.
3. Centres, then pairs, each with its referee and 1,000 cubes.
4. `engine3.js`, A and B, both ways; 1,000 whole cubes; the table of turns.
5. Spoiled pages, `like3.mjs`, `qa.py`.
6. Ready cubes and Scramble; the texts in one table, English and Hebrew.
7. README; the QA gets the commit.

Then #351: drawing, free play with inner layers, colours by hand, guiding, voice. #352: photos.
