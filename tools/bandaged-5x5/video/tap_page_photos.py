"""Makes test photos for the tap page: scrambled cubes after step 1, six photos each (one per face, any order, any
way round), with the real cube's colours, a slanted camera, a colour cast, shadow, blur and noise. For
tap_page_check.js.

    python3 tap_page_photos.py OUTDIR 40             # <n>-<0..5>.jpg and cubes.json (the right answers)
    python3 tap_page_photos.py OUTDIR 40 scrambled   # as they come from the scramble, step 1 not done either: for the app
"""
import json
import math
import multiprocessing
import os
import random
import sys

OUT, COUNT, FULL = os.path.abspath(sys.argv[1]), int(sys.argv[2]), sys.argv[3:] == ["scrambled"]
sys.argv = [sys.argv[0], os.devnull]
import make  # noqa: E402
import numpy as np  # noqa: E402
import solve as V  # noqa: E402
from make import M  # noqa: E402
from PIL import Image, ImageDraw, ImageFilter  # noqa: E402
from tap_page import CELL  # noqa: E402

T = V.T
HEX = {"U": "#e4df35", "D": "#dcdad8", "F": "#5aa4d8", "B": "#2f9f50", "R": "#bd2f45", "L": "#ee7a2c"}
NAME = {"F": "B", "R": "R", "B": "G", "L": "O"}


def shot(state, face, rnd, path):
    c, m = 100, 200                       # one square, the paper round the cube
    im = Image.new("RGB", (5 * c + 2 * m,) * 2, "#d9d4ca")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([m + 25, m + 30, m + 5 * c + 45, m + 5 * c + 50], 20, fill="#aaa59b")      # its shadow
    d.rounded_rectangle([m, m, m + 5 * c, m + 5 * c], 14, fill="#1d1d20")
    for cells, n, home in make.tiles(state):
        ids = [CELL[p, n] for p in cells]
        if ids[0][0] == face:
            rs, cs = [int(i[1]) for i in ids], [int(i[2]) for i in ids]
            d.rounded_rectangle([m + (min(cs) - 1) * c + 11, m + (min(rs) - 1) * c + 11, m + max(cs) * c - 11, m + max(rs) * c - 11],
                                8, fill=HEX[M.FACE_OF[M.STICKERS[home][1]]])
    im = im.rotate(90 * rnd.randrange(4) + rnd.uniform(-12, 12), Image.BICUBIC, fillcolor="#d9d4ca")
    size, k = im.size[0], rnd.uniform(0.75, 1.15)
    src = [(0, 0), (size, 0), (size, size), (0, size)]
    dst = [((x - size / 2) * k + 450 + rnd.uniform(-45, 45), (y - size / 2) * k + 560 + rnd.uniform(-45, 45)) for x, y in src]
    A = [r for (x, y), (u, v) in zip(dst, src) for r in ([x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y])]
    im = im.transform((900, 1120), Image.PERSPECTIVE, list(np.linalg.solve(np.array(A), np.array([q for p in src for q in p]))),
                      Image.BICUBIC, fillcolor="#d9d4ca")
    a = np.asarray(im.filter(ImageFilter.GaussianBlur(rnd.uniform(0.5, 2.5))), float)
    warm = rnd.uniform(-0.12, 0.12)
    a *= np.array([1 + warm, 1, 1 - warm]) * rnd.uniform(0.7, 1.1)
    g, t = rnd.uniform(0, 0.25), rnd.uniform(0, 2 * math.pi)          # one side in shadow
    y, x = np.mgrid[-1:1:a.shape[0] * 1j, -1:1:a.shape[1] * 1j]
    a *= (1 - g / 2 + g / 2 * (x * math.cos(t) + y * math.sin(t)))[:, :, None]
    a += np.random.default_rng(rnd.randrange(9 ** 9)).normal(0, 7, a.shape)
    Image.fromarray(a.clip(0, 255).astype("uint8")).save(path, quality=88)


def one(i):
    r = V.Rec(T.make("full", 5, i))
    T.hold_by_centres(r)
    if not FULL:
        V.beginner(r, ["cross", "corners"], T.yellow_ok)
    at = {home: M.STICKERS[k] for k, home in enumerate(r.st)}        # home sticker -> where it is now
    answer = [[CELL[at[s]], NAME[c]] for p, _ in M.EDGE_TILES for s in M.PIECE_ST[p]
              for c in [M.FACE_OF[M.STICKERS[s][1]]] if c != "U"]
    assert len(answer) == 8
    rnd, twice = random.Random(i), i % 10 == 9        # every tenth cube: one face twice, one not at all
    faces = rnd.sample("FRBLUD", 6)
    if twice:
        faces[5] = faces[0]
    for k, f in enumerate(faces):
        shot(r.st, f, rnd, os.path.join(OUT, f"{i}-{k}.jpg"))
    colours = {CELL[at[s]]: {**NAME, "U": "Y", "D": "W"}[M.FACE_OF[M.STICKERS[s][1]]] for s in at}
    return {"wrong": twice, "answer": sorted(answer), **({"colours": colours} if FULL else {})}


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with multiprocessing.Pool() as pool:
        cubes = pool.map(one, range(COUNT), chunksize=2)
    json.dump(cubes, open(os.path.join(OUT, "cubes.json"), "w"))
    print(f"wrote {COUNT} cubes")
