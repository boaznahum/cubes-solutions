"""Prints where every corner is, move after move: to write the words and the outlines of a script.

    python3 trace.py "solve_step1 x2" "U" "y'" "U R U' L' U R' U' L"     # a start as in "show", then groups of moves

"in": this top corner is in its place (step 2; yellow on top).
"""
import sys

import make as K

M = K.M


def show(title, st):
    print(title)
    for name in M.TOP + tuple("D" + k[1:] for k in M.TOP):
        p = M.pos(name)
        sides = " ".join(f"{f}:{M.col(st, p, n)}" for f, n in M.NORMAL.items() if n in K.G.faces_of(p))
        print(f"   {name}  {sides}{'  in' if p in K.in_place(st) else ''}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cube = K.start(sys.argv[1])
    show(sys.argv[1], cube)
    for moves in sys.argv[2:]:
        cube = M.run(moves, cube)
        show(moves, cube)
