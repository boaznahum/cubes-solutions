"""Step 1 of the 2x2 guide begins with "any corner with white". Which one should the app take? For the app's plan (#166).

Three rules on the same random cubes, each played by the guide's own Solver to the end of Step 1:
any: a corner by chance; row: the one that begins the longest row of white corners that fit together already; best: the fewest turns, found by trying all four (no reader can see that; only to compare).

Run:  python3 tools/2x2/app/first_corner.py [N]        (N random cubes; 400 take a few seconds)
"""
import importlib.util
import pathlib
import random
import sys

spec = importlib.util.spec_from_file_location("model_2x2", pathlib.Path(__file__).resolve().parents[3] / "guides" / "2x2" / "model.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def play(st, first):
    """(how many corners fit already, from this one on; turns of Step 1)"""
    s = m.Solver(st)
    s.first_corner(first)
    done, row, still = {first}, 1, True
    for i in range(3):
        before = m.turns(s.moves)
        s.next_corner(done)
        still = still and m.turns(s.moves) == before
        row += still
        if i < 2:
            s.play("y")
    return row, m.turns(s.moves)


size = int(sys.argv[1]) if len(sys.argv) > 1 else 400
random.seed(3)
turns, rows = {"any": [], "row": [], "best": []}, []
for _ in range(size):
    st = m.run(" ".join(random.choice("RLUDFB") + random.choice(("", "'", "2")) for _ in range(20)))
    ways = [play(st, m.colours(st, p)) for p in st if "white" in m.colours(st, p)]
    long = max(r for r, _ in ways)
    rows.append(long)
    turns["any"].append(random.choice(ways)[1])
    turns["row"].append(next(t for r, t in ways if r == long))
    turns["best"].append(min(t for _, t in ways))
print(f"{size} cubes. The longest row at the start: " + ", ".join(f"{n}: {rows.count(n) / size:.0%}" for n in (1, 2, 3, 4)))
for k, v in turns.items():
    print(f"{k:5} {m.average(v)}")
