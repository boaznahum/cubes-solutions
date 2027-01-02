"""Prints how a Skewb is, move after move, as the page looks at it: to write the words and the outlines of a script.

    python3 trace.py "solve_step1" "y" "R' L R L'"      # a start as in "show", then groups of moves
"""
import sys

import make as K

M = K.M


def show(title, st):
    c = lambda n: M.COLOUR[n]  # noqa: E731
    want = K.wanted(st) if not M.white_face_done(st) else None
    print(f"{title}: yellow up {M.yellow_up(st)}; match {' '.join(M.FACE_NAME[f] for f in K.matching(st, M.FACES)) or '-'}; wanted now "
          + (f"{'-'.join(map(c, want))} at {M.cname(M.piece_at(st, want))}" if want else "-"))
    print("    centres", " ".join(f"{M.FACE_NAME[f]}:{c(st[(f, f)])}" for f in M.FACES))
    print("    corners", " ".join(M.cname(p) + ":" + ",".join(f"{M.FACE_NAME[n]}={c(st[(p, n)])}" for n in M.faces_of(p)) for p in M.CORNERS
                                  if M.D in M.colours_of(st, p) or M.white_face_done(st)))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cube = K.start(sys.argv[1])
    show(sys.argv[1], cube)
    for moves in sys.argv[2:]:
        cube = M.run(moves, cube)
        show(moves, cube)
