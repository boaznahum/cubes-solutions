# Redi Barrel: the work plan

By the creator, 2 January 2027. **Name** "Redi Barrel", **slug** `redi-barrel` (guide `guides/redi-barrel/`, app `apps/redi-barrel/`, tools `tools/redi-barrel/`). A new cube: all of [`CAPABILITIES.md`](../../how-to-create-a-cube/CAPABILITIES.md) is in the lines below.

Boaz, 2 January 2027: "Stop only in critical questions the attached link has the algorithm too search internet for name if capacity allows start the team". So there was no round of questions: what the creator decided alone is in section 2, and Boaz sees it on the site.

## 1. What is known

### The puzzle

- **Shape:** a cylinder, no stickers, four colours. Seen from one end, clockwise: blue, yellow, green, red. There is no white and no fifth colour: the two flat ends show the same four colours.
- **Moves:** it is a Redi cube in the shape of a barrel. Only the 8 corners turn, each by a third of a turn; the 3 edges round the corner go with it. Nothing else moves.
- **Pieces: 20.** 8 corners (two of each colour, one above the other), 4 long edges (the drop-shaped pieces on the side, one of each colour), 8 end edges (the five-sided pieces at the rims, two of each colour).
- **Solved:** each colour is a long edge, the corner at each of its ends, and one end edge at each end: **the next one clockwise from its corner, looking at that end.** So between two columns, on the side, one end edge has the left colour and the other the right colour (to be seen in photos 5015 to 5018).
- **Corners never change places,** they only twist. So the corners always show where each colour belongs: that replaces the "centres" of other cubes.
- **The two end edges of one colour are not the same piece.** From the geometry: when one lies in the other's place, its flat end doesn't lie in the flat end of the barrel. So every piece has one place only.
- **No parity:** two pieces alone can't be swapped. If it looks so, two end edges of one colour are in each other's places.

### The name, and how sure

Identified by its look and its pieces: **very likely** (a four-colour Redi cube in the shape of a cylinder). Shops and museums write "Redi Barrel" and "Barrel Redi Cube" for it. **Not known: the maker.** Three are named on the internet: MoYu, MFJS (MoYu's second brand), FanXin. Name no maker on the page. No Hebrew name was found; on Hebrew pages: "חבית רדי (Redi Barrel)".

From search results, the pages themselves could not be opened from the cloud (check them before you write them on the page): the Redi Cube is by Oskar van Deventer, made by MoYu in 2017; the barrel shape is by Jesus Palmero (PEAELE). [Museum](https://twistypuzzles.com/cgi-bin/puzzle.cgi?pkey=6864), [Oskar's page](https://oskarvandeventer.nl/MoYu.html), [MFJS in a shop](https://www.thecubicle.com/products/mfjs-barrel-redi-cube), [FanXin in a shop](https://speedcubeshop.com/collections/skewb/products/fanxin-barrel-redi-cube).

### The source of the method

- **The photos in the folder show only the solved puzzle, no algorithm.** The algorithm is in Boaz's own notes, the document "Redi Cube" of January 2026 in his Drive, in the folder "Redi Cube" beside "Cylinder". That they are what he meant is the creator's conclusion, not his word.
- The notes follow **[Ruwix, Redi Cube](https://ruwix.com/twisty-puzzles/redi-cube/)**, with his corrections: this is the credit under the title. The notes begin at the second layer; the first layer is from the same page.
- Videos on the barrel itself exist (not watched, only as a check): [one](https://m.youtube.com/watch?v=1HTObyy8vsQ), [two](https://www.youtube.com/watch?v=-VxWWU7wOBQ).

### His photos

Drive, folder " Cylinder " (`1trMhMg_3DKaT-Z_2sApOFrLF0rjh7znV`): six photos, each there twice, 3024 x 4032, HEIC (`pip install pillow-heif` opens them). 5013 and 5014: the two flat ends from above (5014 is cut off at the right). 5015 and 5018: the side between red and blue. 5016: between blue and yellow. 5017: green, between yellow and red. **They stay in Drive;** what the guide needs is cut out, without the table and without the data in the file (place, time).

## 2. The story, decided by the creator

Notation: that of his notes and of Ruwix. Hold a side towards you, **a gap between two columns in the middle** (the hole where the points meet): 1 = the corner at the top right, 2 = top left, 3 = bottom right, 4 = bottom left. A number alone: clockwise, looking at that corner; with "i": anticlockwise. Only 1, 2 and 4 are needed. A picture with the numbers stands at every recipe.

Each of these runs in [`method_check.py`](method_check.py): `python3 tools/redi-barrel/method_check.py` checks every sequence and solves 5,000 scrambles with these steps alone (49 turns on average, at most 72).

| Step | Start, goal | Recipe |
| --- | --- | --- |
| **1. The first end** | Any scramble. Choose an end, hold it up. Twist its 4 corners until they lie flat, then bring its 4 end edges | Hold the place to fill at the **top left**. Turn only corners of the bottom until the piece is in the long place under it (the left one at the front). Then **4i 2i 4 2**. A piece in a wrong place of this end: the same four turns take it out. An easier way for the first three may be shown, if it is checked |
| **2. The long edges** | Turn the barrel over: the finished end is down. First twist the 4 corners of the new top flat. Then each long edge goes between the two corners of its colour | The edge is at the top, in one of four places, seen from its goal. **Goal at the front left:** edge at the top right: **2i 1i 2 1**; top front: **1i 2i 1 2**. **Goal at the front right:** edge at the top left: **1 2 1i 2i**; top front: **2 1 2i 1i**. No long edge at the top, and one is still wrong: any of them takes it out |
| **3. The last end** | Only the 4 end edges at the top can be wrong | **Three wrong:** the right one at the back; **2 1i 2i 1** (front to right, right to left, left to front), the other way **1i 2 1 2i**. **All four wrong:** do it once from any side, then three are wrong. Two alone never |

The four recipes of step 2 are one idea: two are mirrors of the other two, and the "top front" ones are the others backwards. Say so on the page.

**Where the notes were not clear, and what the model says:**

| In the notes | Used | Why |
| --- | --- | --- |
| Case 3: "2, 1, 2i, 1", red side in front | 2 1 2i 1i, **blue** side in front | with a last "1" a corner stays twisted; the picture fits only with blue in front (further down the notes say 1i too) |
| Last layer: "2, 1i, 2i, 1 unlike in web" | as he wrote it | his correction is right: Ruwix's "1i" at the end twists a corner |
| "Don't understand": 1, 2i, 1i, 2i twice | 2 1i 2i 1, twice, as in step 3 | the one in the text twists a corner; all four wrong is solved by his own sequence |

Sides and colours: the page's examples hold red and blue as in his notes. Check each example against the real order of the colours, blue, yellow, green, red: between blue and red there is a gap, but the "goal" is now a long edge of **one** colour, not a two-colour edge. So the pictures of the notes are not copied, they are made new.

## 3. The work

The manager opens the issues; the numbers come in the last column. The state is in the issue.

| No. | Work | Who | Waits for | Done when | Issue |
| --- | --- | --- | --- | --- | --- |
| 1 | `guides/redi-barrel/model.py`: pieces, turns, colours, the flat ends; the seven sequences in `CHECKS` (begin with `method_check.py`) | Guide | - | `python3 model.py` passes; a solved barrel drawn from it has the colours of the six photos | #317 |
| 2 | A program that solves by the page's own rules, with only what a reader sees (also: which of two end edges of one colour belongs here) | Guide | 1 | 5,000 scrambles solved, each case of the page used | #318 |
| 3 | The barrel as a drawing: one point of view that shows the top end and a gap in the front, hidden places as shadow pictures, grey for what doesn't matter, the numbers 1, 2, 4 | Guide | 1 | the QA sees the solved barrel and one half turn beside the photos | #319 |
| 4 | The page: story, the pieces, the notation, steps 1 to 3 with goal, matters / doesn't matter, goal picture, cases, recipe; "two look swapped"; credit; contents, contact, logo, figure numbers | Guide | 2, 3 | the checks at the end of `HOW-TO-MAKE-A-GUIDE.md` pass, and the QA solves a scramble from the page alone | #320 |
| 5 | Cheat sheets, colour and black and white (in black and white the four colours need letters) | Guide | 4 | `cheat-sheet-fit.js`: each on one page | #321 |
| 6 | The Hebrew, by the rules of `HOW-TO-MAKE-A-GUIDE.md`, section 7 | Guide | 4 | the QA read it on a phone | #322 |
| 7 | Icon, row in the list, `README.md` of the folder (with the assumptions: shape of the pieces, "flat end"), `sitemap.xml`, `TODO.md`, canonical link; the guide goes on `main` | Guide | 4, 5 | `guide-rules-check.py redi-barrel` passes, live page looked at | #323 |
| 8 | Realistic barrel from the photos (`real3d.py`, as the Skewb), first from the six that are there | Guide | 3 | the QA sees it beside photos 5013 and 5016 | #324 |
| 9 | Realistic pictures in the whole guide and in the sheets | Guide | 4, 8 | no flat picture is left, `pictures-sharp.cjs` passes | #325 |
| 10 | App, the engine: the model in JavaScript, the solver of line 2, ready barrels, "Scramble" | App | 2 | the same answers as Python on 2,000 scrambles | #326 |
| 11 | App, the barrel in 3D: turning, the turn of a corner, outlines, hidden side, light and dark | App | 3 | every one of the 16 turns looks right, shots to the QA | #327 |
| 12 | App, by hand: colour by colour on a barrel laid flat. A colour alone is not enough: an end edge needs "flat" or "not flat", a corner its twist | App | 10, 11 | every scramble of a test can be entered; a barrel that can't be is refused with a reason | #328 |
| 13 | App, the guiding, in the words of the guide, both languages, the voice, and all other rows of `CAPABILITIES.md`, "The app" | App | 7, 10, 11 | `capabilities.py open` has no row of this app without a yes or a reason; version 1.0 live | #329 |
| 14 | App, photos: two ends and the sides, round a cylinder with no centres | App | 13, his photos of a scrambled barrel | reads his photos right, and asks when it isn't sure | #330 |
| 15 | Videos: story, steps, full, English and Hebrew, each with its files | Video | 7, 9 | `CAPABILITIES.md`, "The videos", every row | #331 |
| 16 | The guide and the app link to each other and to the videos | Guide | 13, 15 | `app-versions-test.cjs` passes | #332 |

Side by side at the start: 1, then 2 and 3 together; App begins with 10 as soon as 2 is there. This is earlier than the general order ("app when the guide is final"), because 10 and 11 take nothing from the page's words.

## 4. What went wrong in other cubes, and here

- **A case that no test saw.** Here line 2 comes before the page, and plays only by what the page says.
- **"yes" in the list without a proof.** Here a row gets its yes from the QA's test.
- **Colours that look alike in photos.** Only four here, but one piece has one colour in two places: the app must never guess between two end edges of one colour. It asks.
- **A shape copied from cubes.** There are no squares and no centres: the photo reader and the "by hand" page of `apps/shared/` don't fit as they are. Ask infra early what can be passed in, don't copy the code.

## 5. What still needs Boaz

Nothing stops for these; they come when he has time:

1. **Photos,** daylight, no flash, original files: the barrel with one corner half turned; a scrambled barrel, both ends and four sides; the second end again, whole. For lines 8 and 14; only 14 waits.
2. **To look at on the site:** the name, and that his notes "Redi Cube" are the algorithm he meant.
