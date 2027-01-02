#!/usr/bin/env python3
"""Boaz's real photos made as bad as a reader's can be, several things at once and each photo differently: its own light, a lamp's shine on the tiles, turned, from the side, blurred, small, a wooden table, a shadow, a finger on the edge.
    python3 test/hard_photos.py [TIMES] [SEED]      TIMES: for each kind and each of the two cubes (5): under a minute. Exit 1: a wrong cube without a word, or fewer than 90 of 100 right in a kind that has to work"""
import json, math, os, random, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFilter
from photos import MIDDLES, TOOLS, grid, light, read, same, side, table, turned
def own_light(im, rnd): k = rnd.uniform(.35, 1.2); return light(k * rnd.uniform(.85, 1.2), k, k * rnd.uniform(.55, 1.15))(im, rnd)
def blob(im, rnd, colour, size, most, soft):
    w, h = im.size; m = Image.new("L", (w // 4, h // 4)); x, y, r = rnd.uniform(.25, .75) * w / 4, rnd.uniform(.25, .75) * h / 4, size * min(w, h) / 4
    ImageDraw.Draw(m).ellipse((x - r, y - r * rnd.uniform(.4, 1), x + r, y + r * rnd.uniform(.4, 1)), fill=round(255 * most)); return Image.composite(Image.new("RGB", im.size, colour), im, m.filter(ImageFilter.GaussianBlur(r * soft)).resize((w, h)))
def shine(im, rnd): return blob(im, rnd, (255, 253, 245), rnd.uniform(.06, .14), rnd.uniform(.4, .85), .4)
def shadow(im, rnd): return blob(im, rnd, (12, 12, 14), rnd.uniform(.25, .45), rnd.uniform(.35, .6), .15)
def blur(im, rnd): return im.filter(ImageFilter.GaussianBlur(min(im.size) * rnd.uniform(.002, .006)))
def small(im, rnd): k = rnd.uniform(420, 700) / min(im.size); return im.resize((round(im.width * k), round(im.height * k)))
def finger(im, rnd):
    w, h = im.size; d = ImageDraw.Draw(im := im.copy()); a = rnd.uniform(0, 2 * math.pi); x, y = w / 2 + math.cos(a) * w * .47, h / 2 + math.sin(a) * h * .47; r = min(w, h) * .07; d.ellipse((x - r, y - r, x + r, y + r), fill=(205, 150, 122)); return im
def chain(*l):
    def go(im, rnd):
        for f in l: im = f(im, rnd)
        return im
    return go
KINDS = {"own light": chain(own_light), "own light, turned, from the side": chain(own_light, side, turned), "shine": chain(shine), "shine and own light": chain(shine, own_light), "shadow": chain(shadow), "blurred and small": chain(blur, small), "a finger, turned": chain(finger, turned), "table, own light, from the side": chain(side, table, own_light), "all at once": chain(shine, shadow, side, turned, own_light, blur)}
if __name__ == "__main__":
    times, seed = int(sys.argv[1]) if len(sys.argv) > 1 else 5, int(sys.argv[2]) if len(sys.argv) > 2 else 1
    truth = json.load(open(os.path.join(TOOLS, "scramble-2026-12-31.json"))); s = json.load(open(os.path.join(TOOLS, "../../guides/bandaged-3x3-tiles/cube.json"))); solved = {f: [" ".join(r) for r in grid(s, f)] for f in "UDLRFB"}
    def one(job):
        k, p, i = job; r = read([os.path.join(TOOLS, "photos", f"{p}-{m}.jpg") for m in MIDDLES], KINDS[k], seed * 1000 + i); right = len(r["cubes"]) == 1 and same(r["cubes"][0], solved if p == "solved" else truth)
        return k, p, i, ("right" if right and r.get("sure") else "right, not sure" if right else "WRONG" if r.get("sure") else "face not found" if sum(r["found"]) < 6 else "noticed"), sum(r["found"])
    n = {k: {} for k in KINDS}
    with ThreadPoolExecutor(4) as pool:
        for k, p, i, is_, found in pool.map(one, [(k, p, i) for k in KINDS for p in ("scrambled", "solved") for i in range(times)]):
            n[k][is_] = n[k].get(is_, 0) + 1
            if is_ != "right": print(f"   {k}, {p} {i}: {is_}, {found} of 6 faces")
    for k, v in n.items(): print(f"{k:34} {v}")
    sys.exit(1 if any(v.get("WRONG") or v.get("right", 0) < .9 * 2 * times for k, v in n.items() if k != "all at once") or n["all at once"].get("WRONG") else 0)
