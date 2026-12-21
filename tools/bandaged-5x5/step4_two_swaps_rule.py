"""Step 4 with only two swaps, both front <-> right face (left of centre, right of centre): does a simple
reader's rule sort every order of the tiles, and in how many swaps? Slot model of one side's 4 tiles
(faces F R B L in a ring), then the real model on all 576 orders. Run from the repository root."""
import sys, os, itertools
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "guides", "bandaged-5x5"))
from model import *

SW = {"L": "F' Uw' Fw' r2 Fw Uw F", "R": "F Uw' F l2 F' Uw F'"}
RING = "FRBL"                  # y turns the cube like U: the right face comes to the front
YT = {0: "", 1: "y", 2: "y2", 3: "y'"}

def rule(now, last=None):
    """now: home place -> place. Returns (y turns k, side) to do next, or None if done.
    1. a tile whose home is the face next to it (left or right): turn so the two faces are front and
       right, swap. If the tile you just moved is one, carry on with it.
    2. else (only opposite faces left): turn so a wrong tile is in front, swap with the right face."""
    at = {v: k for k, v in now.items()}          # place -> the tile's home there
    wrong = [p for p, h in at.items() if h != p]
    if not wrong:
        return None
    order = sorted(wrong, key=lambda p: (p != last, p))
    for p in order:
        h = at[p]
        i, j = RING.index(p[0]), RING.index(h[0])
        if (j - i) % 4 == 1:  return (i, p[1])            # home is to the right: p front, home right
        if (i - j) % 4 == 1:  return (j, p[1])            # home is to the left: home front, p right
    p = sorted(wrong)[0]
    return (RING.index(p[0]), p[1])

def solve(st):
    moves, last = [], None
    for _ in range(40):
        now = tile_places(st)
        r = rule(now, last)
        if r is None:
            return st, moves
        k, side = r
        front, right = (RING[k % 4], side), (RING[(k + 1) % 4], side)
        seq = " ".join(x for x in (YT[k % 4], SW[side], YT[-k % 4]) if x)
        st = run(seq, st, BARS, check=True)
        moves.append(side)
        # the tile just moved that is still not home (if any)
        nw = tile_places(st)
        last = next((pl for pl in (right, front) if {v: k2 for k2, v in nw.items()}[pl] != pl), None)
    raise AssertionError("does not end")

home = {tile_place(p): tile_place(p) for p, q in EDGE_TILES}
for side, seq in SW.items():
    st = run(seq, SOLVED, BARS, check=True)
    assert frame_ok(st) and tile_places(st) == {**home, ("F", side): ("R", side), ("R", side): ("F", side)}
gens = [" ".join(x for x in (YT[k], s, YT[-k % 4]) if x) for k in range(4) for s in SW.values()]
seen, todo = {tuple(sorted(home.items())): SOLVED}, [SOLVED]
while todo:
    st = todo.pop()
    for g in gens:
        n = run(g, st, BARS, check=True)
        key = tuple(sorted(tile_places(n).items()))
        if key not in seen:
            seen[key] = n; todo.append(n)
worst = {"L": 0, "R": 0}
for st in seen.values():
    end, moves = solve(st)
    assert tile_places(end) == home and frame_ok(end)
    for s in "LR":
        worst[s] = max(worst[s], moves.count(s))
print(len(seen), "orders; at most", worst, "swaps per side")

# fewest swaps possible with only front <-> right swaps (one side: 4 tiles on the ring F R B L)
from collections import deque
start = (0, 1, 2, 3)
dist = {start: 0}; q = deque([start])
while q:
    p = q.popleft()
    for i in range(4):
        l = list(p); l[i], l[(i + 1) % 4] = l[(i + 1) % 4], l[i]; t = tuple(l)
        if t not in dist:
            dist[t] = dist[p] + 1; q.append(t)
print("fewest front<->right swaps for one side: at most", max(dist.values()),
      "average", round(sum(dist.values()) / 24, 2))
avg = {"L": 0, "R": 0}
for st in seen.values():
    _, moves = solve(st)
    for s_ in "LR": avg[s_] += moves.count(s_)
print("the rule above: average", {k: round(v / len(seen), 2) for k, v in avg.items()}, "swaps per side")
