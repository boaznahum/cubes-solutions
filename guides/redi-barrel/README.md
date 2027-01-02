# Redi Barrel: Beginner's Method

Page: https://boaznahum.github.io/cubes-solutions/guides/redi-barrel/

The plan, with all that is known about the puzzle and where the method comes from: [`tools/redi-barrel/PLAN.md`](../../tools/redi-barrel/PLAN.md).

| File | What it is |
| --- | --- |
| `index.html` | the page, written by hand |
| `model.py` | the barrel as a model; `CHECKS` has the seven sequences. `python3 model.py` (a second) |
| `barrel.py` | the shape of the barrel: from a state to the outlines of what the eye sees. Used by `figures.py`, never run alone |
| `figures.py` | all pictures: `pip install numpy; python3 figures.py [NAME ...]` (a minute). For a phone `NAME.svg`, for a computer and paper `NAME-wide.svg`; the sheets have `cheat-NAME.svg` and, with letters, `bw/NAME.svg` |
| `cheat-sheet.html` | the colour sheet, by hand. `cheat-sheet-bw.html` is made from it: `python3 tools/redi-barrel/bw_sheet.py` |
| `img/photo.webp` | from Boaz's photo IMG_5016, background removed (`tools/photo-cutout.py`), without the data of the file. The photos themselves stay in his Drive |

Tools in `tools/redi-barrel/`:

- `solve_by_page.py`: solves 5,000 scrambles by the rules of the page alone, with only what a reader sees; fails when a case is never met, or when the recipes on the page are not those of the program.
- `qa_engine.py`, `qa_model.py`, `qa_solve.py`, `qa_page.py`: the QA's own model and its tests.
- `beside_photos.py`: the drawing beside the six photos (they must be in a folder outside the repository).
- `real3d.py`: the realistic barrel in Blender, from the same lines as `barrel.py`; `--beside PHOTOS` puts it under the photos.
- `real3d_guide.py`: **makes the pictures of the guide and the colour sheet** with the realistic barrel. Run it INSTEAD of `figures.py`, which alone puts the flat ones back; it uses `figures.py` for all that lies on the barrel, for the black-and-white pictures and the icon.

## Words of the page

- **Flat side, lies flat:** a corner and an end edge have one flat side, the part of them that is on the flat end of a solved barrel. In the pictures it is lighter, on the black-and-white sheet striped where it matters.
- **Launch position:** the long place at the front left in Step 1b (#316).

### English and Hebrew

The app and the videos take their words from here (#322). Edge, corner, recipe and the directions are as in the other apps; the launch position is Boaz's word (#316). The others are new, and nobody has heard them in a voice yet.

| English | Hebrew |
| --- | --- |
| Redi Barrel | חבית רדי (Redi Barrel) |
| corner | פינה |
| edge | צלע |
| long edge | צלע ארוכה |
| end edge | צלע קצה |
| an end of the barrel | קצה |
| the first end, the last end | הקצה הראשון, הקצה האחרון |
| flat side | הצד השטוח |
| it lies flat | היא שוכבת שטוח |
| it sticks out | היא בולטת |
| a twisted corner | פינה מסובבת |
| the small hole | החור הקטן |
| launch position | עמדת זינוק |
| recipe | מתכון |
| turn the barrel over | הפכו את החבית |
| done (an end, a step) | מוכן |
| home, in its place | במקום שלה; "brings it home": מביא אותה למקום שלה |
| bumps and gaps | בליטות ושקעים |
| on the side | בצד החבית |
| clockwise, anticlockwise | עם כיוון השעון, נגד כיוון השעון |
| `1` | "אחת": פינה אחת, עם כיוון השעון |
| `1i` | "אחת הפוך": אותה פינה, נגד כיוון השעון |
| `4i 2i 4 2` | "ארבע הפוך, שתיים הפוך, ארבע, שתיים" |

In Hebrew text the turns stay in digits and Latin letters, from left to right: `4i 2i 4 2`.

## Assumptions

- **The shape** is measured by eye on the six photos: height as large as the width, and where the lines between the pieces run.
- **A barrel in the middle of a turn, and a mixed one,** follow from that shape: each piece is the part of the cylinder behind its own field, down to the middle. So an end edge in a long place sticks out, and a long edge at an end lies deeper. No photo of it yet.
- **The inside of a piece** (the darker colour) is a guess.
- The maker isn't known, so the page names none.
