"""Step 1 of a scramble, one line per piece (for writing step1.txt): the piece, then its moves.

    python3 pieces.py [scramble number ...]     # yellow on top at the start; scramble full:1:<number>
"""
import os
import sys

NUMS = [int(a) for a in sys.argv[1:]] or [344]
sys.argv = sys.argv[:1]
import solve as V  # noqa: E402
from solve import T, m  # noqa: E402


def pieces(num):
    r = T.Run(T.make("full", 1, num))
    T.hold_by_centres(r)
    bg = T.beginner()
    s = bg.Solver(m.to_3x3(r.st, bg))
    log, orig = [], s.play

    def play(seq):
        log.append(seq)
        orig(seq)
    s.play = play
    lines = []

    def take(name):
        lines.append((name, V.tidy(m.wide(" ".join(log)))))
        log.clear()
    s.bring_up("white")
    take("hold")
    for c in ("blue", "red", "green", "orange"):
        s.cross_edge(frozenset({"white", c}))
        take(f"edge {c}")
    for a, b in (("blue", "red"), ("red", "green"), ("green", "orange"), ("orange", "blue")):
        s.corner(frozenset({"white", a, b}))
        take(f"corner {a} {b}")
    return lines


if __name__ == "__main__":
    for n in NUMS:
        print("==", n)
        for name, seq in pieces(n):
            print(f"  {name:22} {seq}")
