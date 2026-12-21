"""The check lists of conditions.py for the step 2 cases, computed from the model's states
(the tile's two cells and the places that must be empty), then tested: each check holds on its
case's example state and the case's moves put the tile up there.
Usage: python3 tools/bandaged-5x5/step2_conditions.py <guides/bandaged-5x5 folder>
"""
import os
import sys

DIR = os.path.abspath(sys.argv[1])
sys.path.insert(0, DIR)
import model as m  # noqa: E402

CELLS = {m.grid_sticker(f, r, c): f"{f}{r}{c}" for f in "UDFBLR" for r in range(1, 6) for c in range(1, 6)}


def tile_cells(st, p, q):
    loc = m.where(st)
    n = [k for k in range(3) if abs(loc[q][k]) == 2][0]
    normal = tuple((1 if loc[q][n] > 0 else -1) if k == n else 0 for k in range(3))
    return sorted(CELLS[(loc[x], normal)] for x in (p, q))


def down_tile(st):
    tp = m.tile_places(st)
    return [(p, q) for p, q in m.EDGE_TILES if tp[m.tile_place(p)] is None]


def cases():
    """(id, example state as the reader holds it, moves, the place the tile goes to, phase 1?)"""
    out = []
    for (kind, side), (target, seq) in m.STEP2.items():
        # one-tile case: the tile at target, every other tile up; its place is F side
        st = None
        for make in [f"{a} {seq}".strip() for a in ("",)]:
            st = m.run(m.invert(seq))
        out.append((f"s2-{kind}-{side}", st, seq, ("F", side), False))
    for name, (make, seq, place) in list(m.STEP2_FIG_MAKE.items()) + list(m.STEP2_FIG_MIRROR.items()):
        out.append((f"s2-p1-{name}-{place[1]}", m.run(make), seq, place, True))
    return out


def main():
    for cid, st, seq, place, p1 in cases():
        d = [t for t in down_tile(st) if m.tile_place(t[0]) == place]   # the tile whose place it is
        assert len(d) == 1, cid
        p, q = d[0]
        a, b = tile_cells(st, p, q)
        check = [f"empty {place[0]} {place[1]}"]
        if p1:
            check.append("empty %s %s" % m.STEP2_PAIR[place])
        check.append(f"tile {a} {b}")
        assert m.legal(seq, st, m.BARS) and m.tile_places(m.run(seq, st))[place] is not None, cid
        print(f'    "{cid}": {check},')


if __name__ == "__main__":
    main()
