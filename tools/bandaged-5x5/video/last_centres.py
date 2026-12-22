"""Step 6c on the story's cube as the guide tells it, one face at a time: the lines for part9-step6c.txt.

    python3 last_centres.py          # prints, per case: face, the turn before it, the case, the moves

Tries, face by face, all the orders of filling its spots and keeps the solution with the fewest cases.
"""
import functools
import os
import sys

if __name__ == "__main__":
    sys.argv = [sys.argv[0], os.devnull, "--check"]
import make as K  # noqa: E402
import step6_cubes as S  # noqa: E402

M = K.M
SPOTS = [c for c in S.CASES if c.startswith("6c")]


def right(st, pos):
    return S.face_colour(st, pos) == S.face_colour(S.hold(st)[0], pos)


@functools.lru_cache(None)
def face_done(st):
    return all(right(st, S.CASES[c][1]) for c in SPOTS)


def ways(st, left):
    """The next cases for the front face: from the top, or, if none is there, first one up from a face not done yet."""
    out = []
    for c in SPOTS:
        for u in S.US:
            s = M.run(u, st) if u else st
            if S.fits(s, c):
                out.append(([(u, c)], M.run(S.CASES[c][2], s, M.BARS, check=True)))
    if out:
        return out
    mine = S.face_colour(st, (0, 0, 2))
    for k in range(1, left + 1):
        y = S.YS[k]
        s = M.run(y, st)
        for c in SPOTS:
            src, tgt, seq, _ = S.CASES[c]
            if S.face_colour(s, tgt) == mine and any(not right(st, S.CASES[d][1]) for d in SPOTS
                                                     if M.kind(S.CASES[d][1]) == M.kind(tgt)):
                back = S.YS[-k % 4]
                out.append(([(y, c + " up"), (back, "back")], M.run(back, M.run(seq, s, M.BARS, check=True))))
    return out


def fill(st, left):
    """The fewest cases that finish the front face (breadth first)."""
    level = {st: []}
    for _ in range(9):
        done = [(p, s) for s, p in level.items() if face_done(s)]
        if done:
            return min(done, key=lambda x: len(x[0]))
        new = {}
        for s, p in level.items():
            for steps, nx in ways(s, left):
                new.setdefault(nx, p + steps)
        level = new
    raise SystemExit("this face does not end")


if __name__ == "__main__":
    st = K.start("solve_step6b")
    for left in (3, 2, 1, 0):
        path, st = fill(st, left)
        print("face", M.FACE_OF[S.face_colour(st, (0, 0, 2))])
        for turn, c in path:
            print("  ", turn or "-", c, S.CASES[c.split()[0]][2] if c != "back" else "")
        if left:
            st = M.run("y", st)
    print("last:", next(u for u in S.US if M.solved(M.run(u, st) if u else st)) or "-")
