"""Which faces are free after some moves, and after each turn from there: to choose the moves of a made-up cube or a script.

    python3 free_turns.py             # from the solved cube, white on top
    python3 free_turns.py "c R U'"    # after these moves; c = the new hold, orange on top
"""
import sys

import cube as C


def free(state):
    return [f for f in C.FACES if not C.in_the_way(state, f)]


if __name__ == "__main__":
    start = C.run(sys.argv[1] if len(sys.argv) > 1 else "")
    print("now:", *free(start))
    for face in free(start):
        for move in (face, face + "'", face + "2"):
            print(f"{move:3}", *free(C.run(move, start)))
