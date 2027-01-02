"""Prints how a cube is, move after move, as the page looks at it: to write the words and the outlines of a script.

    python3 trace.py "solve_step2a z2" "R2 U R2 U' R2 F2 U' F2 U F2" "y"      # a start as in "show", then groups of moves
"""
import sys

import make as K

M = K.M


def show(title, st):
    s, at = M.Solver(st), lambda qs: " ".join(M.name((x, 0, z)) for x, z in sorted(qs)) or "-"
    print(f"{title}: white on top {at(K.ups(st))}; at the bottom {at(K.downs(st))}; pairs {' '.join(s.pairs()) or '-'}; "
          f"top above bottom {s.sides_match()}; fits {at(s.fitting())}")
    for p in M.PLACES:
        print("   ", M.name(p).ljust(4), " ".join(f"{M.LETTER[n]}:{M.col(st, p, n)}" for n in M.faces(p)))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cube = K.start(sys.argv[1])
    show(sys.argv[1], cube)
    for moves in sys.argv[2:]:
        cube = M.run(moves, cube)
        show(moves, cube)
