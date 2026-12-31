# Polaris Cube

**New session? Read "Since 30 December 2026" below: that is how the guide is now.** Everything from "Where we are (2026-12-04)" on, and [`HANDOFF.md`](HANDOFF.md) (6 December), is history: who found what, and why. Its names, cases and next steps are the old ones.

Page: https://boaznahum.github.io/cubes-solutions/guides/polaris-cube/

A Skewb mod with 4-pointed star centres and corners that also turn on their own. Sold as the MoYu Polaris Cube or MeiLong Polaris (Boaz's came from AliExpress as "MY Polaris"). Some listings call it a 3x3; it isn't one.

## Since 30 December 2026: the letters, view D, and one rule for the stars (#217)

The page and the cheat sheets write every move with a letter: `R L B F` turn round the corners Right (`URF`), Left (`ULF`), Back (`ULB`) and Front (`DLF`); `r f` twist Right and Front; `y` and `y2` turn the whole puzzle (front to the left; half way round). `play()` in `model.py` runs such a sequence. One run of the stars is `R' L R L' y2`, twice. **The rule of Step 2** (`star_holds()`, `check_star_rule()`): the wrong star at the back, its home on top, a wrong star in front if there is one; at most 4 runs on all 360 arrangements. It took the place of the cases table (point 11 below) and of the words "Right down, Left up" that the older notes below use.

**Links into the app (#220):** under a picture, `<span class="inapp">`, to a move (`#learn=moves&step=R`) or a ready cube at a step (`#ready=p16&step=3.1`). "This puzzle": exactly the picture's (`tools/polaris-cube/app_examples.py`); "another": a different puzzle with the same case. No link: corner 2 at the bottom back left (the app always begins with two corners side by side, so it never meets it). New or changed example: run `tools/polaris-cube/app_links.cjs`.

**Since 31 December 2026 (#227), Boaz's words:** "Because we use f let's maintain also F, and replace T with B" (so `B` is now the top back LEFT corner, `l` and `d` are gone, and `F` is on the page though the solve never uses it: "we show all per case corners name even if only the small letter is used"); "3 target 2 source", "rotate only 5": every leaf goes from Right to Front with `B' r B`, only the half round Back turns. Two leaves swapped at Front: one goes to Right first, with the same three moves. A corner with its three leaves one place round waits for the very end: `B' r B r B' r B`, or with `r'`. `step3()` in `model.py` solves whole puzzles with these rules. Step 3 has its own view, `VIEW3` in `figures.py`: 10 degrees from the left in place of 25 ("Yes agree, but remember also the previous view"); the hidden faces keep their look. What a step has finished keeps its colours in the later steps (#228). The introduction has the app's order, the moves are part of "The pieces and how they move" ("combine them", #235). The older notes below still tell of the elevator with other corners, the short elevator and the far corner: all gone from the page.

**Every special case (Boaz, 30 December):** `python3 tools/polaris-cube/all_cases.py` solves mixed puzzles by the page's own rules, counts each case and fails when one has no section or no picture on the page. Its table `PAGE` is the list of cases. A new rule in a step: change the solver there too.

**Step 2 is Boaz's own plan (30 December):** what the star moves do, how to see that a star is in place, a first star (none in place: white), its opposite star, the last four. The rule is `star_next` in `model.py`, `check_star_rule` tries it on all 360 arrangements with every choice: at most 4 times the star moves, mean 2.6 (`tools/polaris-cube/step2_story_try.py`). The sequence is called "the star moves", not "a run". Three safe places: left, right, bottom, with a lock in the pictures (`badge` in `figures.py`).

**Colours of the outlines:** pink = the piece that moves, cyan = its place, as in the apps (`outline`, `home` in `figures.py` and `real3d_guide.py`). Steps 2 and 3 first show with an arrow what the moves will do, then the moves.

**White corners in place, then the yellow ones too:** a rule without exception, `check_white_then_yellow` in `model.py` (all 144 arrangements). Why: the corners are two families of 4 that never mix (2 white and 2 yellow in each), and a turn only sends three corners of one family round, so two alone can't change places.

**To read the whole page as on a phone:** `python3 tools/polaris-cube/phone_page.py OUTDIR`.

## Where we are (2026-12-04): history, not the state now

Boaz's solving order: corners (he can do them), then **stars** (on the page), then **leaves** (the current work, see "Leaves (Step 3)" below).

1. **The model is confirmed on the puzzle.** Boaz's own star algorithm gives the same result in `model.py` as on his puzzle: stars, corners and every triangle read from his photos (24 of 24 after the first run, 15 of 15 after the second). The check is `tools/polaris-cube/leaves_check.py`.
2. **Boaz's star algorithm** (a 3-cycle of stars, corners stay):
   - Hold the face that needs its star on top, and the star you want at the back.
   - **Right down, Left down, Right up, Left up.**
   - Turn the whole cube half way round, keeping the top on top.
   - The same 4 again: **Right down, Left down, Right up, Left up.**
   - Result: back star → top, top star → front, front star → back.
   - In the model: `URF' ULF URF ULF' ULB' URB ULB URB'`. It is in `CHECKS`.
3. **The direction of the half twist matters for the leaves.** Each corner can go into the turning position by a half twist either way. For stars and corners it makes no difference. For leaves it does: in Boaz's second run three corners (the ones on the green side) were twisted the other way, and the leaves ended in different places than with all corners twisted the same way. The model covers this as one extra twist of that corner before the turns and one back after. This has to be pinned down for the leaves step.
4. The earlier sequences from the model (`TR BL TR TL BL' TL' TR' BL'` and the other one below) failed on the puzzle when Boaz did them from my instructions. The model itself is now confirmed, so the fault was in how I described the turns. Use Boaz's move names from now on.
5. **The stars step is on the page**: the four moves, the algorithm, a demo on a solved cube with Boaz's photos, and a way to solve all six stars. Boaz's point for the page: a real solve starts from a scramble, but the algorithm is shown from a solved cube because that is far easier to follow.
6. The way to solve all six stars (page, "Solving all six stars") is now **Boaz's rule and the cases table** (see point 11 and "Star cases" below), put on the page on 2026-12-04 at his request. It replaced my earlier fixed order (first face, opposite face, hold them left and right; up to 6 runs). `model.py` (`check_star_method`) tries the rule on all 360 star arrangements with every choice: it always works, never more than 5 runs. Boaz has not tried it by hand yet.
7. **Step 3 (the leaves) is on the page** since 2026-12-04: the terms (source, target, rotation corner), the twin rule, the elevator with Boaz's photos, "Up twist, Down twist, Up twist, Down", and an order of work. Boaz confirmed these two sequences are all he uses, and asked for the second one to be shown in pairs with a last Down.
8. **What on the page is whose:** the two sequences are Boaz's (from the video) and were done on his puzzle. The twin rule is his; the "never more than one step" and "last corner of a group" facts are from the model. The section "Solving all the leaves" and the note about which leaf of the source corner changes place are my write-up. Nobody has solved a whole puzzle from the page's text yet.
9. **Boaz's first review note (2026-12-04):** "Up twist, Down twist, Up twist, Down" is needed only for the last two corners, when they are not diagonal to each other. In every other case where a leaf sits at its own corner in the wrong place, replace it with the elevator, because there is always an unfinished diagonal corner you are free to mix up ("a corner you can destroy"). The page now says this in the Step 3 intro, in the sequence's own section and in "Solving all the leaves". In model terms it is the same as "the last corner of each group of four".
   Boaz then sent a photo of that elevator case (`leaves-12-*.jpg`, on the page as `img/leaves-wrong-place.webp`) and confirmed my reading of it: the white-orange leaf is at its own corner (orange-green-white) in the wrong place, a yellow-green leaf from another corner sits beside it, and other corners are still unfinished.
   Then (same day) Boaz gave the **short elevator** for this case: bring the leaf up, twist its corner, bring it down into the right place. "Both work" (his words: the short one and the full elevator twice). Model: `URF dlf URF'` and `URF dlf' URF'` in `LEAF_CHECKS`; with the twist undone, `URF dlf URF' dlf'`, exactly 3 leaves change place: the leaf moves to another place on its corner, the leaf that was there goes to the third diagonal corner (not the one the leaf visits), and that corner's leaf comes here. The page has it as "A leaf at its own corner, in the wrong place". Which corner gets mixed up, and the 5-step wording, are from the model and me.
   Boaz also noted that the elevator's hold is free: the target can be above and the source below, or source and target can be on the right with the rotation corner on the left. The page says so in "The three corners" and under the elevator steps. Model: `URF' dlf URF` in `LEAF_CHECKS` (the mirror setup).
10. **Two photos with no words (2026-12-04, during the review):** kept as `tools/polaris-cube/photos/case13-*.jpg`. My reading, **not confirmed by Boaz yet**: corners in place, three stars wrong (yellow star on the white face, red star on the yellow face, white star on the red face). The page's rule solves it in one run: red on top, yellow at the back. I asked him whether he is doing a whole solve from the page and what he wants from the photos.

11. **Star cases (Boaz, 2026-12-04):** he wants the stars step classified by use case. His rule: "The point is to remember what is not changed. One star at position: put it on right, left or bottom and try to think what will bring another one to position." Tried in `tools/polaris-cube/star_cases.py` on all 360 arrangements (see "Star cases" below). **On the page since 2026-12-04** (Boaz: "Yes put the star cases table on the page"), with the checks moved into `model.py`.

12. **"I always rotate the wrong corner" (Boaz, 2026-12-04, about the star algorithm):** added "If you turn the wrong corner" to the stars step, all model-checked (`check_star_halves`): Left and Right are places, not pieces; down, down, up, up with the first one down first up; after each four moves front/top and left/right stars are swapped and all 8 corners are in place (top four turned where they sit); Left first moves the stars the same way; Right down, Left down, Left up, Right up moves nothing. Also found, not on the page: Right first in one four and Left first in the other gives the same star cycle but leaves the four top corners turned where they sit. I asked Boaz which slip he makes. His answer: "The two corners between the star up arms". Boaz then said it was not about his slip: it is to make clear on the page **how to find the rotation corners**. His way to say it is the two corners between the upper arms of the star facing you (one on each side of the arm that points up). The page now uses these words in the stars step (intro, photo caption, step 2 of the algorithm, the wrong-corner list) instead of "the two top corners", and calls the two corners the rotation corners (his word, the same as in the leaves step).

13. **Boaz on the elevator (2026-12-04):** "it can be used even if the corners are too far away, same principle". My reading, **not confirmed yet**: the target may be the third corner that the turn leaves in place (in the page's hold: behind the star's left corner), not only the one across the star facing you. Model: with rotation corner `URF` the turn carries one gap at each of `ULB`, `DLF`, `DRB` round, so `URF' ulb URF` and `URF' ulb' URF` send a leaf from `ULB` to `DRB.R` (in `LEAF_CHECKS`). On the page as "The far corner works too" in the elevator section. What stays impossible in the model: a corner next to the source, or the one straight through the cube (that leaf is the twin).

14. **Boaz (2026-12-04): "Advanced user after some practice can with the elevator fix leaves both on source and destination corners, you just need to learn which leaves are destroyed."** On the page as "With practice: fix both corners with one elevator", after "What else changes". The ring of three leaves is model-checked (`check_elevator_ring`), named by the source corner's own faces: the sent leaf goes to the target; the target's wrong leaf lands in the place that sat in the star's gap after step 1; the leaf from that gap moves to the place the sent leaf left; the source corner's third leaf stays. The wording of the note is mine; Boaz has not read it yet.

15. **Credits (Boaz, 2026-12-04):** special credit to the video at the top of the page, and the same rule for every solver page (in `CLAUDE.md` and the root `README.md`). Done for Polaris, 3x3 Octahedron and Centre Orientation. Star Square-1 has no outside source (Boaz: "I think Claude found the algorithm"); its opening now says so.

16. **Boaz's guess (2026-12-04), confirmed by the model:** in the last-corner sequence the twist direction decides which way the leaves go, so a practised solver does it once instead of twice. `URF ulb' URF' ulb' URF ulb' URF'` (every twist anticlockwise) sends the corner's three leaves one place round **clockwise**, the same as the clockwise version done twice; checked in all 24 holds and with either turn direction (`check_leaves`, `LEAF_CHECKS`). On the page in the "Up twist, Down twist, Up twist, Down" section. **Not yet tried on the real puzzle.**

17. **Boaz's three notes on the page (2026-12-04):**
    - *Name the pieces we use, and "we don't have a name for full corner".* Section 3 is now "The pieces and how they move" and starts with "The names": corner, star, leaf, gap, rotation corner, and **full corner** = a corner with everything that goes round with it in a turn (half the puzzle). Boaz confirmed (2026-12-04): "Full corner is the whole half that turns."
    - *As a beginner it was hard to understand the surfaces of the move and what they cut.* New part "A turn, and what it cuts" with the drawing `img/turn-cut.svg`, and "A twist". Facts are model-checked (`check_turn_cut`): a turn moves the corner, the 3 stars around it with their 12 leaves and the 3 corners next to it; the 3 diagonal corners stay and each loses the one leaf in a turning star's gap; the far corner and far stars stay; a corner next to the rotation corner goes with 2 of its 3 leaves.
    - *Do we discuss connected, reachable and paths between corners in the leaves step?* It was there as "diagonal corners" and "a group of four". Added a paragraph with his words in "Twins and diagonal corners": diagonal = connected (one elevator); reachable = a path of connected corners; the path is never longer than one elevator; the other group is never reachable.

18. **Next steps:** Boaz reviews the whole page (he said he will do it at the end). Then the corners (Step 1) if he wants it written.

### Leaves (Step 3): Boaz's "elevator" (2026-12-04)

Boaz does the leaves his own way, not from the model. He showed one leaf, step by step with photos (`tools/polaris-cube/photos/leaves-*.jpg`). The model gives the same result.

**His plan:** corners and stars are done. Take one layer (white) and give each white corner its 3 leaves, one leaf at a time.

**The case in the photos:** the white-blue leaf belongs at the white-blue-red corner (the **target** corner). It sits at the orange-green-white corner (the **source** corner).

**The hold:** blue in front, orange on top, white on the left. The target corner is the bottom-left corner of the front star. The source corner is the back-left corner of the top star. Both are on the left and do not move. Only the **Right** corner turns (orange-blue-yellow).

1. Twist the source corner so the leaf is **not** in the top star's gap. It then stays put in the turn. (In the photos it is in the white star's gap.)
2. Twist the target corner so the leaf's place **is** in the front star's gap. It then moves in the turn.
3. **Right up.** The front star goes to the top. It takes the leaf's place (with the wrong leaf in it) up to the source corner.
4. Twist the source corner so the leaf goes into that gap of the star now on top.
5. **Right down.** The star comes back to the front and brings the leaf to the target corner.

In the model, in this hold (F = blue, U = orange, R = yellow, L = white, B = green, D = red): Right = `URF`, source corner = `ULB`, target corner = `DLF`.

| Leaf waits in | Moves 3 to 5 | Result in the model |
| --- | --- | --- |
| the left (white) star's gap | `URF ulb' URF'` | place `DLF.F` gets the leaf from `ULB.L` |
| the back (green) star's gap | `URF ulb URF'` | place `DLF.F` gets the leaf from `ULB.B` |

- With the twist undone at the end (`URF ulb' URF' ulb`) exactly 3 leaves change places and nothing else moves: the leaf goes to the target, the wrong leaf from the target goes to the source corner, and one leaf of the source corner (the one that was in the top star's gap) moves to another place on the source corner.
- The target corner is never twisted in moves 3 to 5 and keeps its other two leaves. The photos show the same.
- This is the same idea as the 4-move leaf cycle found earlier from the model (turn, twist a corner on the far half, turn back, twist back).

**My mistake, fixed here:** I first took the turning corner to be orange-blue-white (a neighbour of both corners) and told Boaz the leaf must sit on the green side. Wrong corner. The turning corner is orange-blue-yellow. The source and target corners are on the half that stays. Boaz's words were "the two involved corners are on the left and I rotate only the corner on the right".

**Which corners can pass a leaf:** two corners that are diagonal across a face (Boaz calls them "reachable"). Here both are on the white face. A leaf never leaves its group of 4 corners: {white-blue-red, white-green-orange, yellow-green-red, yellow-blue-orange} and {white-green-red, white-blue-orange, yellow-blue-red, yellow-green-orange}. So the 24 leaves are in two sets of 12. Leaf arrangements are always even.

**Boaz rejected the hold words** ("it is not front top left") and asked to fix the terminology; he finds it very hard. He describes the setup by three corners instead, and gave a second example (photo `leaves-8-second-example-orange-star.jpg`):

- **Source corner** (holds the leaf): yellow-orange-blue, top left.
- **Target corner** (where the leaf belongs): orange-green-white, bottom left.
- The **orange star is between them**: they are opposite corners of one star.
- **Rotation corner**: on the right, far from both, where the white and blue stars meet (white-blue-red, taken from the model; asked Boaz to confirm it is not orange-white-blue).
- His key point: **the rotation surface cuts the source and the target.** In the model: each of the two corners stays, but has exactly one gap on the turning side (source: in the blue star, target: in the white star). That gap is how a leaf rides from one to the other.
- Model, frame F = white, U = red, R = green, L = blue, D = orange, B = yellow: rotation corner `ULF`, source `DLB`, target `DRF`. `ULF dlb ULF'` puts the leaf from `DLB.B` into `DRF.F`; `ULF dlb' ULF'` the leaf from `DLB.D`.
- For the page: use source corner, target corner, the star between them, rotation corner. Do not use front/top/left for this step unless Boaz asks.

**Second example, done by Boaz (photos `leaves-9a` to `9e`, sent without words; my reading, matches the model move by move):**

- 9a: the start, orange star in front. Source yellow-orange-blue on top, target orange-green-white at the bottom.
- 9b: from the side, before the turn. The blue star is next to the source corner. The rotation corner (white-blue-red) is far right.
- 9c: after the turn around the rotation corner. The **white star** has come to where the blue star was, next to the source. It brought the target's leaf place with the wrong leaf in it (shows blue; it is the yellow-blue leaf). The white-green-red corner now sits where orange-white-blue was. Model: `ULF`.
- 9d: the source corner twisted one click. A leaf showing green (the green-white leaf, hidden before in the yellow star's gap) is now in the white star's gap. Model: `dlb'`, **anticlockwise**. (Until 2026-12-27 this said `dlb`, read by eye. Read by program from all four photos together: the source corner shows yellow and then blue on the same side, and only `dlb'` does that. The green-white leaf waited in the orange star's gap, where it shows white.)
- 9e: turned back. The white star is home and the leaf is at the target corner, next to the white star. Model: `ULF'`.
- So: `ULF dlb' ULF'`. `tools/polaris-cube/photo_drawn.py` compares every surface of the photos with the model.
- General rule this suggests (my words, not yet confirmed by Boaz): the rotation corner has 3 stars; one touches the target, one touches the source. **Up** = turn so the star that touches the target goes to the source. Twist the source so the leaf gets into that star's gap. **Down** = turn back.
- I could not tell from the photos whether he twisted the source or the target before the turn in this example.

**Boaz on "reachable" and twin leaves (2026-12-04):**

- Every leaf has a twin with the same two colours (the two leaves on one cube edge). The solver cannot tell which twin belongs to the corner he is filling. Boaz's rule: if the one you found is at a corner that is not reachable, it is the twin; look for the other one. The model agrees: the twins are always in different sets of 12, so only one of them can ever reach the corner.
- His definition: two corners are reachable when they are diagonal across a star, and this carries on (reachable from reachable). The model adds: the path is never longer than one step. A corner has 3 diagonal corners, one across each of its stars, and those 3 are diagonal to each other too. So the right leaf is always at its own corner or at one of those 3. Told Boaz; not yet confirmed by him.
- For the page: say this as a search rule. "Find the leaf with the two colours. If it sits at the corner itself or at one of its 3 diagonal corners, it is the right one. If not, find the other leaf with the same colours."

**The case "leaf at its own corner, wrong place" (photo `leaves-10-*.jpg`, sent by Boaz without words after I asked what he does there):**

- My reading: the orange-green-yellow corner holds its own three leaves, each one place round. Next to the corner's yellow face the leaves show green, next to orange they show yellow, next to green they show orange. It looks as if the corner were twisted one click inside its ring of leaves.
- **Boaz's answer (from the same video, at 9:27):** same setup as the elevator: rotation corner on the right, the corner to fix at the upper left, any corner at the lower left. **Up, twist, Down, twist, Up, twist, Down.** "Twist" = the upper corner, one click **clockwise**. This is the same sequence the model found on its own.
- In the model (hold of the first example: Up = `URF`, upper corner = `ULB`): `URF ulb URF' ulb URF ulb URF'`. The three leaves of the upper corner each move one place round, against the direction of the twists (`ULB.U` -> `ULB.B` -> `ULB.L` -> `ULB.U`). The corner is back as it was (3 clicks). Nothing else moves. Three runs bring everything back; two runs = one place the other way.
- Both of Boaz's examples are the same kind of setup (one turns into the other by rotating the whole puzzle), so "Up" and "clockwise" mean the same in both.
- **Tried by Boaz on a correct corner (photos `leaves-11-*.jpg`): the result is what the model said.** Corner: yellow-green-red. Rotation corner: orange-green-white (right of the green star). The star that comes up is the white one. He sent 7 photos out of order and asked to arrange them by time (file names `IMG_4501` to `4507`, no 4504; no photo right after the first Up):
  - 0 before: green star beside the corner; green leaf by the green face, red by the red face.
  - 2 after Up + twist: white star beside the corner, corner twisted one click.
  - 3 after Down: green star back.
  - 4 after the second twist.
  - 5 after Up: white star again.
  - 6 after the third twist: the corner shows green on top and red in front again; a red-white leaf from the lower corner sits beside it for now.
  - 7 after Down: the corner is as before, but its leaves are one place round, anticlockwise seen from outside: red by the green face, yellow by the red face.

**Not known yet (ask Boaz, one at a time):** how he picks the hold in general; what he does when the leaf is at a corner in the same layer that is already done, or at a corner that is not on the same face; whether he twists the corners back; the last layer.

### Star cases (Step 2): Boaz's rule (2026-12-04)

One run moves back → top → front → back. Left, right and bottom stay. Boaz's rule: keep the stars that are home on left, right or bottom, and find the run that brings another star home.

A run can bring a star home in three ways:

| The star is | Hold | The third star that moves |
| --- | --- | --- |
| on a face next to its home | home on top, star at the back | the one opposite the star |
| on a face next to its home | home in front, star on top | the one opposite the home |
| opposite its home | star in front, home at the back | the one on top (any of the 4 side faces) |

The third line is shorter than the old page text, which used two runs for a star opposite its home (home in front, star at the back). One run is enough with the star in front.

The cases, by how many stars are wrong (`star_cases.py`, all 360 arrangements):

| Wrong | What you see | Runs |
| --- | --- | --- |
| 1 or 2 | never happens (2 swapped = a corner is wrong) | |
| 3, two of the wrong faces opposite (24) | hold the three on back, top, front | 1: all three come home |
| 3, the wrong faces meet at a corner (16) | the only case where the rule is stuck: every run moves a star that is home | 2: home on top, star at the back; then it is the case above. ("Home in front, star on top" leaves three at a corner again.) |
| 4 (45) | two pairs swapped; a run brings one home | 2 or 3 |
| 5 (144) | | best 2 or 3; the rule never more than 4 |
| 6 (130) | | best 2 to 4; the rule never more than 5 |

So the rule always works, with one exception to remember (three at a corner), and never takes more than 5 runs. The fixed order that was on the page before took up to 6. With the best choice at each run the rule is as short as possible (at most 4).

With 4 wrong: if the two home stars are opposite, any choice ends in 2 more runs. If they are neighbours, try to bring home a star so that two of the three left are opposite; when the two opposite wrong stars are swapped with each other it takes 3.

Boaz's two photos (`case13-*.jpg`) are "3 wrong, two opposite" (white and yellow faces are opposite): one run, red on top, yellow at the back. My reading of the photos is not confirmed.

### Boaz's move names

Hold a star facing you, in the turning position. Only two corners are used:

| Name | Corner | Move | Stars | Model |
| --- | --- | --- | --- | --- |
| **Right down** | top-right corner of the front star | anticlockwise | top → front, front → right side, right side → top | `URF'` |
| **Right up** | the same corner | clockwise | the reverse | `URF` |
| **Left down** | top-left corner of the front star | clockwise | top → front, front → left side, left side → top | `ULF` |
| **Left up** | the same corner | anticlockwise | the reverse | `ULF'` |

Clockwise is as you look at that corner from outside.

### The two runs of Boaz's algorithm

Photos are in [`tools/polaris-cube/photos/`](../../tools/polaris-cube/photos/).

- **Start** (`start-*.jpg`): the solved puzzle, in cube shape and in the turning position. In the turning position each star's 4 corners all show the star's colour. There is no photo of the green star.
- **Run 1**, from solved, held orange on top and yellow in front (`result-*.jpg`): the white star goes to the orange face, orange to yellow, yellow to white. Blue, green and red stay. All corners in place. 12 leaves move (each of the 3 stars takes its 4 leaves).
- **Run 2**, from that result, held orange on top and white in front (`run2-*.jpg`): all 6 stars are home again. The leaves are more mixed than after run 1, because of the twist direction (point 3 above).

### Colours on Boaz's puzzle

White opposite yellow, red opposite orange, blue opposite green. With white facing you and red on top, green is on the right.

### Link to the Skewb page (2026-12-17)

The Skewb page (`../skewb/`) uses the same four moves and the same star algorithm for its centres; the stars section has a note linking to it. The check lives in `../skewb/model.py` (it loads this model).

### Corners (Step 1) link to the Skewb page (2026-12-17)

Boaz asked to link the corners step to the Skewb page. The plan's Step 1 now says: use Step 1 of the Skewb page with the white star at the bottom; then all 8 corners are in place; how each is turned does not matter until the last step. `check_corners_from_skewb` loads `../skewb/model.py` and checks this on 2000 scrambles with turns and twists. Boaz (2026-12-17): a link that just mentions the Skewb page is fine, keep it; no corners step written out here. Only Skewb Step 1 is linked: Skewb Step 2 (the sledgehammer cases) assumes 0, 2 or 4 yellow on top, and the Polaris corner twists make 1 or 3 possible.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The page: the puzzle, how it turns, the story, Step 1 (the corners), Step 2 (the stars) and Step 3 (the leaves) |
| `cheat-sheet.html`, `cheat-sheet-bw.html` | The whole solve on one page. The black-and-white one is made from the colour one: `python3 bw_sheet.py` |
| `model.py` | The puzzle model in the turning position: turns (`URF`), twists (`urf`), corners, stars and leaves. Checks the page's four moves, Boaz's star algorithm (`CHECKS`), the stars method on all 360 arrangements, and the leaves step (`LEAF_CHECKS`, `check_leaves`: the two sets of 12, the twins, the elevator and the 7-move sequence in all 24 holds) |
| `figures.py` | Draws `img/icon.svg`, `img/face.svg` (one solved face), and `img/photo.webp`, the one photo on the page: **the hand and the background cut away** (Boaz asked for this on 2026-12-04), its outline traced by hand in `OUTLINES`; nothing is painted in |
| `../../tools/polaris-cube/photo_drawn.py` | Draws `img/corners`, `demo-*`, `leaves-setup`, `elevator-*`, `leaves-wrong-place` and `round-*`: what Boaz's photos show, in the same position from the same side, but drawn from the model (Boaz, 2026-12-27: "let's use it everywhere"). It reads the photo's colours by program and compares them with the model. About 10 minutes for all |
| `../../tools/polaris-cube/real3d_guide.py` | Draws all the other pictures (`turn`, `twist`, `m-*` (every move before and after), `n-*`, `s1-*`, `s2-*`, `s3-*`, `sheet-*`) with the realistic cube, about an hour for all in a new container (name the ones you need); the axis and the ring of a move are solid things from `arrows3d.py` (#217), `shadows()` of `figures.py` floats the hidden faces, slanted, near the cube at the places `PLACE` (Boaz's choice "C", the same as in the app); the point of view is `VIEW` of `real3d.py` (view D, 2026-12-30) for guide, app and videos; `--draft` a quick look at the layout, 12 seconds a drawing; `--gpu` on the computer at home, 9 seconds a drawing; `--bw` draws the line drawings with letters in `img/bw/`, in half a minute. The pictures are put together by functions in `figures.py`, so it is changed there |
| `../../tools/polaris-cube/picture_sheet.py` | Many pictures side by side on one sheet, to look at them after a new layout |
| `img/s1-simple.webp`, `s1-next.webp` | The simple cube of Step 1, an ordinary 2x2 (`figures.py`, `simple_cube()`); the example's pictures `s1-ex-*.webp` follow `step1_chain()` of the model, the hidden corner 2 (`s1-hid-*.webp`) `step1_hidden()` |
| `render.py` | The old flat 3D drawing generator (asked for by Boaz, 2026-12-04): `draw(state, out, front=, top=, yaw=, pitch=, roll=, at=, cube=, marks=)` draws any model state from any point of view, in the turning position or the cube shape. Shapes measured from `tools/polaris-cube/photos/face-solved-yellow.jpg`; `python3 render.py` checks them (cube shape blocks every turn, turning position frees them). Also `axes=` (axis arrow, rotation circle, cut line), `turning=(corner, degrees)` (a half part-way through a turn) and `labels=True` (numbers on surfaces, letters on points; key in `draw.key`). **Being tested with Boaz in the chat; not used on the page yet. On 2026-12-04/05 Boaz said the drawn cut is "not even close" to the real one. His method to correct it: I send a labelled drawing, he guides me by numbers and letters for one rotation corner. His two mid-turn photos are `tools/polaris-cube/photos/midturn-*.jpg`.** **Result (2026-12-05):** Boaz's fact is that the cut is one line (his points H, b, AC, d, AL). In the model those points are exactly in one cut plane; drawn from the front the cut looks bent, drawn looking along the cut (`along=`) it is one straight line, and Boaz said that picture "is the most accurate". So: draw a turn looking along its cut. **Confirmed (2026-12-16):** what turns with the Right corner (G) in `tools/polaris-cube/review/08-what-turns.jpg` matches the real puzzle: the corner at G, its three neighbouring corners and the three stars around G turn, and each leaf goes with its star, not its corner. Still open: Boaz says the leaves should sit closer to the star's inner corner and more inside the corner's cube; a fatter star (`V_IN` 1/3, nearer the photo) does that but then the leaves no longer just clear the cuts, so it was not kept. Needs numpy and Pillow |
| `img/photo.webp` | Boaz's puzzle, one solved face (yellow), background cut away (`figures.py`). The original photo is `tools/polaris-cube/photos/face-solved-yellow.jpg` |
| `../../tools/polaris-cube/` | Search and drawing scripts from the working sessions (see its README) |

## Pieces (from Boaz's photo of one solved face)

Per face: 1 star centre, 4 corner pieces, 8 triangles (two next to each corner, mirror images of each other). Measured 2026-12-26 on the straight-on photo `face-solved-white-straight.jpg` and on `face-solved-yellow.jpg` straightened to a square; the old "pinwheel" came from reading the angled yellow photo by eye.

## Checked by Boaz on his puzzle

- A turn goes around a corner and moves 3 stars (not 1, as on a 3x3).
- Pieces: 8 corners, 6 stars, 24 leaves. Each corner has 3 leaves around it. A leaf shows 2 colours (on the cube, the 8 triangles on a face are leaf faces: 24 × 2 = 48 = 6 × 8).
- From the solved cube nothing turns. First you twist all 8 corners half a click; a corner twists with its 3 leaves. Only then are the axes lined up for turns. At the end you twist them back half a click.
- In the turning position a corner also twists on its own with its 3 leaves: 3 clicks bring it back.
- In a turn (corner pointing at you): that corner spins in place with its 3 leaves; the 3 corners around it move round the axis, each with 2 of its 3 leaves (the third leaf stays); 3 stars turn, each with the 4 leaves in its gaps.
- One click = one turn (120°). After one click the puzzle is lined up again and the other axes can turn. 3 clicks bring it back to where it started (a 3x3 face takes 4).
- The corners sit between the star's arms, never at the tips.
- Solving the corners is easy for him: place 4 and the other 4 fall into place too.

## Notation

### Model notation (`model.py`)

- Turn: the corner's name in capitals, e.g. `URF`. That half of the puzzle (the corner, its 3 neighbours, 3 stars) turns one click clockwise, seen from outside that corner.
- Twist: the corner's name in small letters, e.g. `urf`. That corner alone turns one click with its 3 leaves.
- `'` goes the other way.

### Older hand notation (TL, TR, BL, BR)

Used before Boaz gave his own move names (above). Kept because the sequences below are written in it.

Hold one star facing you. Its 4 corners are **TL, TR, BL, BR** (top-left and so on). They are places, not pieces: after a turn, TR is the top-right corner of whichever star is in front now. Don't turn the whole puzzle between turns.

- `TR` = point that corner at you and turn the half nearest you one click clockwise, as you look at the corner. `TR'` = anticlockwise.
- In the model: TL = `ULF`, TR = `URF`, BL = `DLF`, BR = `DRF`.

| Corner | Clockwise sends the front star | Anticlockwise sends it |
| --- | --- | --- |
| TR | up | right |
| TL | left | up |
| BL | down | left |
| BR | right | down |

Boaz found arrow notation (TR↑) confusing. Use clockwise and `'`.

## Other star sequences from the model (not confirmed on the puzzle)

With the corners solved, the stars can only be in even arrangements (360 of them). Swapping just two stars is impossible; the smallest changes are a 3-cycle or two swaps.

| Sequence | What the model says | On the puzzle |
| --- | --- | --- |
| `TR BL TR TL BL' TL' TR' BL'` | front ↔ top and left ↔ right; corners unchanged | Tried twice, **did not work** (photos `failed-alg-*.jpg`) |
| `BL TL BR' TR' BL TL BR' TR'` | top → front, front → down, down → top; corners unchanged | Not tried |

Where the model puts each star after each turn of the first one (start: white on top, orange in front; "left star" means the star that started on the left):

| Turn | Front | Top | Down | Left | Right |
| --- | --- | --- | --- | --- | --- |
| 1 `TR` | right star | orange | down star | left star | white |
| 2 `BL` | left star | orange | right star | down star | white |
| 3 `TR` | white | left star | right star | down star | orange |
| 4 `TL` | left star | down star | right star | white | orange |
| 5 `BL'` | right star | down star | white | left star | orange |
| 6 `TL'` | left star | right star | white | down star | orange |
| 7 `TR'` | right star | orange | white | down star | left star |
| 8 `BL'` | white | orange | down star | right star | left star |

The back star never moves. Each turn moves 4 corners, so the puzzle looks scrambled until the last turn.

A Skewb "centre swap combo" from a beginner guide: in the model its U↔F + D↔B version leaves all 8 corners twisted. Not usable as written.

## Assumptions (not yet checked on the puzzle)

- The model's start is the solved cube with every corner twisted half a click **anticlockwise**. With that, the leaf in a star's gap at a corner shows the star's colour and the colour of the next face clockwise round that corner. Run 1 fits this on all 24 triangles read. It is a reading of photos, not yet checked with Boaz by hand.
- A corner twisted the other way is the same as one twist more on that corner, so the model still covers it (seen in run 2).
- `img/face.svg` was drawn before we understood the leaves; check it against the photo.

## Working with Boaz on this puzzle

- One step and one question at a time.
- He wants pictures. Draw on his own photo when you can (ring the corner, arrow for the direction).
- In drawings the corners go between the star's arms.
- Draw the puzzle as he sees it while holding it: front star facing him, top above. A side view confused him.
- Show every move in the pictures, not just half of them (he asked for the up moves too).
- Don't swap one algorithm for another mid-way. If you must, say so first.
- After each turn, say what he should see, so a wrong turn shows at once.

## Credits

- Boaz learned the method from this video: https://youtu.be/-k71Fdnp2j4. It explains the steps but gives no written algorithm. Boaz asked for it to be credited. The video is "How To Solve A Polaris Cube" by Simply Bailey (https://www.youtube.com/@SimplyBaileyJ; title and channel read from YouTube's oEmbed data). **Boaz's rule (2026-12-04): a special credit to the video at the very beginning of the page, and in general every reference is named in the opening of each solver page.** It is in a `<p class="credit">` box right under the title and again in the Credits section; keep both as the page grows.

## Open items


- Leaves, status (moved here from the page, 2026-12-23): both sequences were done on the real puzzle. Only checked on the model: the twin rule, the last-corner rule, the ring of three leaves, the anticlockwise twists. The order of work has not been tried from start to end.
- Boaz to try "Solving all six stars" (his rule and the cases table) by hand on a scrambled puzzle.
- Leaves: Step 3 is on the page. Boaz to review it. Open: a drawn picture of the setup from the holder's view (now pictures of the photos' position); try a whole solve from the page's text.
- Corners (Step 1): written out on the page (the QA's colour-order rule, `check_step1`), Boaz: "use the way in your draft of the guide" (2026-12-27), with the half click first. Boaz has not tried it by hand yet.
- Videos: the AliExpress video (46 s) showed only a scramble and part of a solve. Two YouTube videos Boaz found could not be read from the session (YouTube blocks it).

