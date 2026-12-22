"""Makes test photos for the tap page: scrambled cubes after step 1, drawn from the model as two photos, with the
real cube's colours, a perspective, a colour cast, shadow, blur and noise. For tap_page_check.js.

    python3 tap_page_photos.py OUTDIR 40        # <n>-1.png, <n>-2.png and cubes.json (corners and right answers)
"""
import json
import multiprocessing
import os
import random
import sys

OUT, COUNT = os.path.abspath(sys.argv[1]), int(sys.argv[2])
sys.argv = [sys.argv[0], os.devnull]
import make  # noqa: E402
import numpy as np  # noqa: E402
import solve as V  # noqa: E402
from make import M  # noqa: E402
from PIL import Image, ImageDraw, ImageFilter  # noqa: E402
from tap_page import CELL, CORNERS, data  # noqa: E402

T = V.T
make.HEX.update({"U": "#e4df35", "D": "#dcdad8", "F": "#5aa4d8", "B": "#2f9f50", "R": "#bd2f45", "L": "#ee7a2c"})
NAME = {"F": "B", "R": "R", "B": "G", "L": "O"}


def shot(state, rnd, path):
    ox, oy, s = 640, 370, 62
    im = Image.new("RGB", (1280 * make.SS, 760 * make.SS), "#d9d4ca")
    ImageDraw.Draw(im).ellipse([330 * make.SS, 440 * make.SS, 860 * make.SS, 700 * make.SS], fill="#b8b3aa")   # its shadow
    make.draw_cube(ImageDraw.Draw(im), state, "all", place=(ox, oy, s))
    im = im.resize((1280, 760), Image.LANCZOS)
    pts = [(ox + 2.5 * (x - z) * make.C30 * s, oy + 2.5 * ((x + z) / 2 - y) * s) for x, y, z in CORNERS]
    src = [(300, 0), (980, 0), (980, 760), (300, 760)]        # a perspective: these four go to the corners
    dst = [(x + rnd.uniform(-60, 60) + 60, y + rnd.uniform(-60, 60) + 60) for x, y in
           [(0, 0), (680, 0), (680, 760), (0, 760)]]

    def solve(a, b):
        A = [r for (x, y), (u, v) in zip(a, b) for r in ([x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y])]
        return np.linalg.solve(np.array(A), np.array([k for p in b for k in p]))
    back, there = solve(dst, src), solve(src, dst)
    im = im.transform((800, 880), Image.PERSPECTIVE, list(back), Image.BICUBIC, fillcolor="#d9d4ca")
    a = np.asarray(im.filter(ImageFilter.GaussianBlur(1.5)), float)
    warm = rnd.uniform(-0.12, 0.12)
    a *= np.array([1 + warm, 1, 1 - warm]) * rnd.uniform(0.7, 1.1)
    a *= np.linspace(rnd.uniform(0.75, 1), rnd.uniform(0.75, 1), a.shape[1])[None, :, None]      # one side in shadow
    a += np.random.default_rng(rnd.randrange(9 ** 9)).normal(0, 7, a.shape)
    Image.fromarray(a.clip(0, 255).astype("uint8")).save(path)
    w = [there[6] * x + there[7] * y + 1 for x, y in pts]
    return [[(there[0] * x + there[1] * y + there[2]) / k + rnd.uniform(-5, 5),       # the finger is not exact
             (there[3] * x + there[4] * y + there[5]) / k + rnd.uniform(-5, 5)] for (x, y), k in zip(pts, w)]


def one(i):
    r = V.Rec(T.make("full", 5, i))
    T.hold_by_centres(r)
    V.beginner(r, ["cross", "corners"], T.yellow_ok)
    loc, spots, answer = M.where(r.st), data()["spots"], []
    at = {home: M.STICKERS[k] for k, home in enumerate(r.st)}        # home sticker -> where it is now
    for p, q in M.EDGE_TILES:
        for s in M.PIECE_ST[p]:
            c = M.FACE_OF[M.STICKERS[s][1]]
            if c != "U":
                cell = CELL[at[s]]
                assert spots[cell][0][0] == cell[0]
                answer.append([cell, NAME[c]])
    assert len(loc) and len(answer) == 8
    rnd = random.Random(i)

    def see(t):
        st = M.run(t, r.st) if t else r.st
        return {M.STICKERS[st[M.SIDX[n, tuple(v // 2 for v in n)]]] for n in ((0, 2, 0), (0, 0, 2), (2, 0, 0))}
    ways = [T.join(a, b) for a in ("", "x", "x2", "x'", "z", "z'") for b in ("", "y", "y2", "y'")]
    turns = [rnd.choice(ways)]            # held any way; every tenth cube: photo 2 shows a face twice
    turns.append(rnd.choice([t for t in ways if bool(see(t) & see(turns[0])) == (i % 10 == 9)]))
    pts = [shot(M.run(t, r.st) if t else r.st, rnd, os.path.join(OUT, f"{i}-{k}.png")) for k, t in ((1, turns[0]), (2, turns[1]))]
    return {"wrong": bool(i % 10 == 9), "points": pts, "answer": sorted(answer)}


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with multiprocessing.Pool() as pool:
        cubes = pool.map(one, range(COUNT), chunksize=2)
    json.dump(cubes, open(os.path.join(OUT, "cubes.json"), "w"))
    print(f"wrote {COUNT} cubes")
