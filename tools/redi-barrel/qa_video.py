"""Line 15 (#331): the one solve of the videos (video/solve.txt), played on the QA's own engine; and after each recipe, how many are home.

    python3 tools/redi-barrel/qa_video.py
"""
import pathlib
import numpy as np
import qa_engine as qa, solve_by_page as sp
M = sp.M; H = {"y": np.array(M.Y), "flip": np.array(M.FLIP)}
steps = dict(l.split(" ", 1) for l in (pathlib.Path(__file__).parent / "video/solve.txt").read_text().splitlines())
b = qa.Barrel(); first_end = None; seen = {}
at_end = lambda top: [p for p in b.m if b.at(p)[1] == top]

def flat(p): return b.at(p)[1] == (b.m[p] @ (0, p[1], 0))[1] and abs((b.m[p] @ (0, p[1], 0))[1]) == 1     # its flat side looks out of its end
def home(kind):
    """How many are where the corners say: an edge turned exactly as both corners' colours want it."""
    n = 0
    for p in b.m:
        q, m = b.at(p), b.m[p]
        if kind == "top" and p[1] and 0 in p and q[1] == 1 and flat(p):
            n += qa.home_colour(p) == next(qa.home_colour(c) for c in b.m if 0 not in c and b.at(c)[1] == 1 and abs(b.at(c)[0]-q[0]) + abs(b.at(c)[2]-q[2]) == 1
                                           and np.cross((b.at(c)[0], 0, b.at(c)[2]), (q[0], 0, q[2]))[1] < 0)
    return n
def long_home():
    """A long edge between the two corners of its colour, wherever the whole barrel is turned to."""
    n = 0
    for p in b.m:
        q = b.at(p)
        if p[1] == 0 and q[1] == 0:
            n += all(qa.home_colour(c) == qa.home_colour(p) for c in b.m if 0 not in c and (b.at(c)[0], b.at(c)[2]) == (q[0], q[2]))
    return n
def corners(): return sum(flat(p) for p in b.m if 0 not in p and b.at(p)[1] == 1)

for name, line in steps.items():
    n = 0; row = []
    for w in line.split():
        if w in H: b.m = {p: H[w] @ r for p, r in b.m.items()}
        else: b.do(w); n += 1
        row.append((corners(), home("top"), long_home()))
    seen[name] = row[-1]
    print(f"{name:6} {n:2} turns   flat corners at the top {row[-1][0]}, end edges home at the top {row[-1][1]}, long edges home {row[-1][2]}", end="")
    if name == "2b":
        rises = [r[2] for r, w, nx in zip(row, line.split(), line.split()[1:] + ["y"]) if nx == "y" and w != "y"]; print("   after each recipe:", rises, end="")
    print()
assert seen["start"][0] == 2 and seen["1a"][:2] == (4, 2) and seen["1b"][:2] == (4, 4) and seen["over"][0] == 3 and seen["2a"][0] == 4 and seen["2a"][2] == 0
assert seen["2b"] == (4, 1, 4) and seen["3"] == (4, 4, 4)
one = next(iter(b.m.values())); assert all((r == one).all() for r in b.m.values())
print("ok  solved on the QA's engine, and what the story says about it is so")

# video/cases.txt: name | the turns that make the barrel | the way the video solves it
for line in (pathlib.Path(__file__).parent / "video/cases.txt").read_text().splitlines():
    if not line.strip() or line.startswith("#"): continue
    name, make, way = (x.strip() for x in line.split("|")); b = qa.Barrel()
    def play(seq):
        for w in seq.split():
            if w in H: b.m = {p: H[w] @ r for p, r in b.m.items()}
            else: b.do(w)
    play(make); was = (corners(), home("top"), long_home()); play(way); now = (corners(), home("top"), long_home())
    one = next(iter(b.m.values())); whole = all((r == one).all() for r in b.m.values())
    print(f"{name:11} flat corners, end edges home at the top, long edges home: {was} -> {now}", "solved" if whole else "")
    assert name != "two-wrong" or was[1] == 1                       # two of other colours and the blue one that isn't flat
    goal = {"twice": now[0] == 4, "from-right": now[:2] == (4, 4), "from-back": now[:2] == (4, 4), "out": now[:2] == (4, 4), "no-long": was[2] < 4 and now[2] == 4 and now[0] == 4}
    assert goal.get(name, whole), name                              # a case of step 1 ends with the first end done, one of step 2 with the long edges
print("ok  every case reaches its goal on the QA's engine")
