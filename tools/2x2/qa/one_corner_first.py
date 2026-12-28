"""Step 2 with one corner first (Boaz, 2026-12-27): is it right in every case and for every choice of the reader?

U until a corner is in its place; that corner to the top front right; count the other three.
3: done. 0: CYCLE once or twice. 1: PARITY, count again.
Written apart from the solver of the guide: it only takes the cube and "in its place" from there.
Run: python3 tools/2x2/qa/one_corner_first.py
"""
import pathlib
import sys
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "guides/2x2"))
import model as m

CYCLE = "U R U' L' U R' U' L"
PARITY = "U R U' L' U R' U' L U2 U R U' L' U R' U' L U'"
OTHERS = ("UBR", "UBL", "UFL")


def others(s):
    return sum(s.in_place(k) for k in OTHERS)


states = m.reach(m.SOLVED, ["U", CYCLE, m.TWIST])
states = [st for st in states if m.same(st, m.BOTTOM)]      # the turn of Step 3 stirs the bottom on its way
ways, seen, turns, bad = 0, Counter(), [], []
for st in states:
    any_turn = 0
    for top in ("", "U", "U2", "U'"):
        for hold in ("", "y", "y2", "y'"):
            s = m.Solver(m.run(f"{top} {hold}", st))
            if not s.in_place("UFR"):
                continue
            ways += 1
            any_turn = 1
            n, moves = others(s), [top] if top else []
            seen[f"count {n}"] += 1
            if n == 1:
                s.play(PARITY)
                moves += PARITY.split()
                assert s.in_place("UFR")
                n = others(s)
                seen[f"after parity {n}"] += 1
            for _ in range(2):
                if n == 0:
                    s.play(CYCLE)
                    moves += CYCLE.split()
                    n = others(s)
            if n != 3 or not s.in_place("UFR"):
                bad.append((top, hold))
                continue
            turns.append(len(moves))
            s.corner_twists()
            if not m.solved(s.st):
                bad.append((top, hold, "end"))
    if not any_turn:
        bad.append("no corner fits")
print(len(states), "states,", ways, "ways to begin;", dict(sorted(seen.items())))
print("turns: most", max(turns), "average", round(sum(turns) / len(turns), 1))
print("WRONG " + str(len(bad)) if bad else "ok  always right, also after Step 3")
sys.exit(bool(bad))
