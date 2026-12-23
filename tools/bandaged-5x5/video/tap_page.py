"""Writes tap-page.html: it finds the 8 long tiles in six photos of your cube (or you tap them) and writes them as one line for
my_cube.py --tiles (or for the "Cube video" button on GitHub, .github/workflows/cube-video.yml).

    python3 tap_page.py

Which squares a tile can cover, and which of the two tiles of a colour fits there, comes from the guide's model.py.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "guides", "bandaged-5x5"))
import figures as G  # noqa: E402
import model as M  # noqa: E402

LETTER = {"U": "Y", "D": "W", "F": "B", "B": "G", "R": "R", "L": "O"}
CELL = {M.grid_sticker(f, r, c): f"{f}{r}{c}" for f in "FRBLUD" for r in range(1, 6) for c in range(1, 6)}


def turned(R, v):
    return tuple(sum(R[i][k] * v[k] for k in range(3)) for i in range(3))

def pieces():
    """The squares of each corner and edge piece, always listed the same way round (so the two edge pieces of the
    same colours differ), and their colours on the solved cube."""
    out = []
    for start in ((2, 2, 2), (0, 2, 2), (1, 2, 2)):
        first, done = [M.STICKERS[i][1] for i in M.PIECE_ST[start]], set()
        if len(first) == 3 and sum(first[0][i] * (first[1][(i + 1) % 3] * first[2][(i + 2) % 3]
                                                  - first[1][(i + 2) % 3] * first[2][(i + 1) % 3]) for i in range(3)) < 0:
            first.reverse()
        for R in M.ROTATIONS:
            p = turned(R, start)
            if p not in done:
                done.add(p)
                cs = [CELL[p, turned(R, n)] for n in first]
                out.append([cs, "".join(LETTER[c[0]] for c in cs)])
    assert len(out) == 8 + 12 + 24
    return out


def data():
    fixed = {CELL[p, n]: LETTER[M.FACE_OF[n]] for p, n in M.STICKERS if p in G.YELLOW_LAYER}
    spots = {}
    for (p, n), cell in CELL.items():
        if M.kind(p) != "wing":
            continue
        for q, m in M.STICKERS:
            if m == n and M.kind(q) == "x" and sum(abs(a - b) for a, b in zip(p, q)) == 1:
                kinds = {M.tile_place(a)[1] for a, b in M.EDGE_TILES for R in M.ROTATIONS
                         if turned(R, a) == p and turned(R, b) == q}
                assert len(kinds) == 1
                other = next(CELL[a, k] for a, k in M.STICKERS if a == p and k != n)
                spots[cell] = [CELL[q, n], other, kinds.pop()]
    assert len(spots) == 48
    return {"fixed": fixed, "spots": spots, "pieces": pieces()}


if __name__ == "__main__":
    page = open(os.path.join(HERE, "tap-page.template.html"), encoding="utf-8").read()
    with open(os.path.join(HERE, "tap-page.html"), "w", encoding="utf-8") as f:
        f.write(page.replace("/*DATA*/null", json.dumps(data(), separators=(",", ":"))))
    print("wrote tap-page.html")
