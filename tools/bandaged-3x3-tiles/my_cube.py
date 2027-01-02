"""One picture of a cube in the ready shape, with the pairs of a real one, all colours, one pair outlined with its place number.
python3 -B tools/bandaged-3x3-tiles/my_cube.py OUT.svg white-green-red 6274351  (the seven digits: which pair, by the number of its home, lies at place 1, 2 ... 7)"""
import pathlib
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "guides/bandaged-3x3-tiles"))
out, pair, digits = sys.argv[1:]
sys.argv = sys.argv[:1]
import figures as F
NAME = {n: b for b, n in F.NUMBER.items()}
want = {NAME[int(d)]: NAME[k] for k, d in enumerate(digits, 1)}
F.OUT = str(pathlib.Path(out).parent)
F.strip(pathlib.Path(out).stem, "A real cube", [F.P(F.lying(want), "Your cube", f"the {pair} pair", pink=[pair], places=[want[pair]], shadows=("back", "left", "bottom"))], 1)
