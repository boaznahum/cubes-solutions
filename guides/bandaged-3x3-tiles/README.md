# Bandaged 3x3 2x1 Tiles: the guide

Under construction (issue #238). The plan and who does what: [`tools/bandaged-3x3-tiles/PLAN.md`](../../tools/bandaged-3x3-tiles/PLAN.md).

- **The puzzle:** a 3x3 on which 20 long tiles join the 26 pieces into 13 blocks, read from Boaz's photos (`tools/bandaged-3x3-tiles/photos/`): 7 pairs (corner + edge), 4 arms (centre + edge), the fixed block (red centre, yellow centre, the edge between them), the single corner white-blue-orange.
- **The hold:** white on top, blue in front, orange on the right. Red and yellow never turn. The cube is never turned as a whole.
- **An arm turns round its centre and points at one of the sides next to it; that side can't turn.** So white, blue, orange and green can only turn when no arm points at them and no pair lies across their edge.
- 440 shapes x 2,520 exchanges of the pairs = 1,108,800 positions.

| File | What |
|---|---|
| `model.py` | blocks, blocked turns, names, count, the table `CHECKS`; `python3 model.py` must pass |
| `words.json` | the names of pieces, moves and steps, English and Hebrew; guide, app and videos read it |
| `cube.json` | the solved cube for the app: colour of each square, the two squares of each long tile; written by `python3 model.py --write` |
| `look.json` | how the real cube looks, measured on the photos |

`tools/bandaged-3x3-tiles/model_check.py` compares `model.py` with the QA's own `explore.py`, turn by turn.
