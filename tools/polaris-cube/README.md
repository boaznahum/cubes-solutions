# Polaris Cube tools

Working scripts from the Polaris Cube sessions. They are not part of the website. They all use the model in `guides/polaris-cube/model.py`. Run them from this folder.

State of the work: `guides/polaris-cube/README.md`, "Where we are".

| Script | What it does |
| --- | --- |
| `solve_stars.py` | Library: shortest turn sequences for a wanted star arrangement with the corners staying solved (`table_to`, `pure`, `with_twists`) |
| `tofront.py` | Shortest sequences using the 4 front corners only, for a given star effect |
| `swap.py` | Finds the front ↔ top + left ↔ right sequence (`URF DLF URF ULF DLF' ULF' URF' DLF'`) |
| `front.py` | Example: solve one given star arrangement with front corners only |
| `indep.py` | A second, separate Skewb program that re-checks `TR BL TR TL BL' TL' TR' BL'` without using `model.py` |
| `sledge.py`, `mitm.py`, `stars.py` | Earlier searches (the Skewb centre-swap text, meet-in-the-middle, star arrangements) |
| `draw_card.py`, `draw_bl.py` | Draw the algorithm card and the BL-corner picture as SVG into `out/` |

`photos/` holds Boaz's photos from the sessions, resized to 800 px:

| Photos | What they show |
| --- | --- |
| `start-cube-*.jpg` | The solved puzzle in cube shape |
| `start-turning-*.jpg` | The solved puzzle in the turning position, one photo per star (no green) |
| `result-*.jpg` | The result of Boaz's own two-corner algorithm, back in cube shape |
| `failed-alg-*.jpg` | Before and after 8 turns of `TR BL TR TL BL' TL' TR' BL'`, which did not work |

`out/` is not kept in git. To turn an SVG into a PNG, screenshot it with Playwright from Node.
