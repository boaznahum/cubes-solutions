"""Step 5 of the story's solve, turn by turn: what is home after each part (for writing part6-step5.txt).

    python3 stages.py            # prints, for each turn of solve.txt's step 5, the big 3x3 pieces at home
"""
import sys

sys.argv = sys.argv[:1]
import solve as V  # noqa: E402
from solve import m  # noqa: E402

COLOUR = {"U": "yellow", "D": "white", "F": "blue", "B": "green", "R": "red", "L": "orange"}


def name(p):
    return "-".join(COLOUR[m.FACE_OF[m.STICKERS[i][1]]] for i in m.PIECE_ST[p])


def home(st):
    """Edges and corners of the big 3x3 that sit right against the centres, in this hold; "~" = in place, twisted."""
    cen = {n: m.STICKERS[st[m.SIDX[(tuple(2 * x for x in n), n)]]][1] for n in m.FACE_OF}
    out = []
    for p in m.POSITIONS:
        if m.kind(p) in ("corner", "midge") and p[1] <= 0:                       # by home: not the yellow layer
            at = next(q for q in m.POSITIONS if m.kind(q) == m.kind(p) and st[m.PIECE_ST[q][0]] in m.PIECE_ST[p])
            seen = {m.STICKERS[i][1]: m.STICKERS[st[i]][1] for i in m.PIECE_ST[at]}
            if all(cen[n] == c for n, c in seen.items()):
                out.append(name(p))
            elif {cen[n] for n in seen} == set(seen.values()):
                out.append("~" + name(p))
    return out


if __name__ == "__main__":
    L = dict(ln.split(" ", 1) for ln in open(V.os.path.join(V.HERE, "solve.txt")).read().splitlines())
    st = m.run(L["start"].split(" ", 1)[1] if " " in L["start"] else "", V.T.make("full", 1, 344))
    for k in ("1", "2", "3", "4", "over"):
        st = m.run(L[k], st)
    print("start:", home(st))
    old = home(st)
    for i, t in enumerate(L["5"].split()):
        st = m.run(t, st)
        now = home(st)
        print(i, t, len([x for x in now if x[0] != "~"]), now if now != old else "=")
        old = now
