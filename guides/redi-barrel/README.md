# Redi Barrel: Beginner's Method

Page: https://boaznahum.github.io/cubes-solutions/guides/redi-barrel/

The plan, with all that is known about the puzzle and where the method comes from: [`tools/redi-barrel/PLAN.md`](../../tools/redi-barrel/PLAN.md).

| File | What it is |
| --- | --- |
| `index.html` | the page, written by hand |
| `model.py` | the barrel as a model; `CHECKS` has the nine recipes. `python3 model.py` (a second) |
| `barrel.py` | the shape of the barrel: from a state to the outlines of what the eye sees. Used by `figures.py`, never run alone |
| `figures.py` | all pictures: `pip install numpy; python3 figures.py [NAME ...]` (a minute). For a phone `NAME.svg`, for a computer and paper `NAME-wide.svg`; the sheets have `cheat-NAME.svg` and, with letters, `bw/NAME.svg` |
| `cheat-sheet.html` | the colour sheet, by hand. `cheat-sheet-bw.html` is made from it: `python3 tools/redi-barrel/bw_sheet.py` |
| `img/photo.webp` | from Boaz's photo IMG_5016, background removed (`tools/photo-cutout.py`), turned upright so that it stands (Boaz, 2 January 2027), with the colours as in the pictures, without the data of the file. The photos themselves stay in his Drive |

Tools in `tools/redi-barrel/`:

- `solve_by_page.py`: solves 5,000 scrambles by the rules of the page alone, with only what a reader sees; fails when a case is never met, or when the recipes on the page are not those of the program.
- `qa_engine.py`, `qa_model.py`, `qa_solve.py`, `qa_page.py`: the QA's own model and its tests.
- `look.cjs`: the guide as on a phone and both sheets as printed, or some pictures side by side, to look at before a push.
- `beside_photos.py`: the drawing beside the six photos (they must be in a folder outside the repository).
- `real3d.py`: the realistic barrel in Blender, from the same lines as `barrel.py`; `--beside PHOTOS` puts it under the photos.
- `real3d_guide.py`: **makes the pictures of the guide and the colour sheet** with the realistic barrel. Run it INSTEAD of `figures.py`, which alone puts the flat ones back; it uses `figures.py` for all that lies on the barrel, for the black-and-white pictures and the icon.

## The method

Since 2 January 2027 that of the maker's leaflet (FaXin), worked through with Boaz: first layer, middle layer, last layer. All that was found out, and why: [`tools/redi-barrel/LEAFLET.md`](../../tools/redi-barrel/LEAFLET.md). The old page (first end, long edges, last end, with the numbers 1 to 4) is in git before that date.

- **The two edges of a colour are identical** for the reader: the page never asks which one it is, and never says that one sticks out. So two edges can look swapped at the end, and the page has the recipe for it. Boaz did it on his barrel.
- **The corner on the right** of an edge has its colour, in both layers. The left also works on some barrels; one sentence says so.
- Not in the leaflet, added here: the letter D, an edge in a wrong place of the first layer, a middle edge that fits none of the four pictures, and the two swapped edges.
- The cases are found by `solve_by_page.py`, and each is a marked word, `<code data-case="...">`: the app reads the recipes there. Tell the App before a mark changes.

## Words of the page

- **Edge:** one of the eight at the two ends. **Middle edge:** one of the four of the middle layer, with the shape of an eye.
- **Flat side:** only of a corner: on top when the corner is done. In the pictures it is lighter.
- `R`, `L`: the corners at the top right and top left; `D`: bottom right. `'`: anticlockwise.

### English and Hebrew

The app and the videos take their words from here (#322). Edge, corner, recipe and the directions are as in the other apps. The words of the three layers are new here (2 January 2027).

| English | Hebrew |
| --- | --- |
| Redi Barrel | חבית רדי (Redi Barrel) |
| corner | פינה |
| edge | צלע |
| middle edge | צלע אמצעית |
| two identical edges | שתי צלעות זהות |
| first layer, middle layer, last layer | השכבה הראשונה, השכבה האמצעית, השכבה האחרונה |
| top front, front right, front left | למעלה מלפנים, מלפנים מימין, מלפנים משמאל |
| two are swapped | שתיים מוחלפות |
| neighbours; opposite each other | שכנות; זו מול זו |
| a twisted corner | פינה מסובבת |
| flat side (of a corner) | הצד השטוח |
| the small hole | החור הקטן |
| recipe | מתכון |
| turn the barrel over | הפכו את החבית |
| done (a layer, a step) | מוכן |
| in its place | במקום שלה |
| clockwise, anticlockwise | עם כיוון השעון, נגד כיוון השעון |
| `R`, `L`, `D` | "אר", "אל", "די" |
| `R'` | "אר הפוך": אותה פינה, נגד כיוון השעון |

In Hebrew text the turns stay in Latin letters, from left to right: `R L' R' L`.

## Assumptions

- **The shape** is measured by eye on the six photos: height as large as the width, and where the lines between the pieces run.
- **A barrel in the middle of a turn, and a mixed one,** follow from that shape: each piece is the part of the cylinder behind its own field, down to the middle. So in the pictures an edge in another place can stand out a little or lie deeper. On Boaz's barrel nobody sees a difference, so the page doesn't speak of it.
- **The inside of a piece** (the darker colour) is a guess.
- The maker is FaXin: its product guide, the leaflet in the box, has the method, and the page and both sheets credit it (Boaz, 2 January 2027: "Give credit to the product guide").
