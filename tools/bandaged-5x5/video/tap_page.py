"""Writes tap-page.html: tap the 8 long tiles of your cube on its six faces; the page writes them as one line for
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

# The 7 corners of a cube in a photo: near, back, left up, right up, left down, right down, below near.
CORNERS = [(1, 1, 1), (-1, 1, -1), (-1, 1, 1), (1, 1, -1), (-1, -1, 1), (1, -1, -1), (1, -1, 1)]


def holds():
    """The 24 ways to hold the cube for a photo: the colours up, left and right, and for each of these faces
    which of the 7 corners its squares row 1 column 1, 1-5, 5-5 and 5-1 are at."""
    out = []
    for R in M.ROTATIONS:
        at = {turned(R, n): f for f, n in M.NORMAL.items()}
        see = [at[n] for n in ((0, 1, 0), (0, 0, 1), (1, 0, 0))]
        faces = {}
        for f in see:
            faces[f] = []
            for r, c in ((1, 1), (1, 5), (5, 5), (5, 1)):
                p, _ = M.grid_sticker(f, r, c)
                faces[f].append(CORNERS.index(tuple(v // 2 for v in turned(R, p))))
        out.append({"see": "".join(LETTER[f] for f in see), "faces": faces})
    assert len({h["see"] for h in out}) == 24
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
    return {"fixed": fixed, "spots": spots, "holds": holds()}


if __name__ == "__main__":
    page = open(os.path.join(HERE, "tap-page.template.html"), encoding="utf-8").read()
    with open(os.path.join(HERE, "tap-page.html"), "w", encoding="utf-8") as f:
        f.write(page.replace("/*DATA*/null", json.dumps(data(), separators=(",", ":"))))
    print("wrote tap-page.html")
