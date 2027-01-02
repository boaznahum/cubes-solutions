"""The Redi Barrel guide's pictures with the realistic barrel (real3d.py), #325. Run this INSTEAD of figures.py, which alone would put
the flat pictures back.

guides/redi-barrel/figures.py draws every picture; this only swaps how a barrel is drawn. Where Fig.barrel() would draw flat fields, a
Blender picture of the same barrel goes in, from the same side and at the same scale, so all that lies on top (arrows, pink and cyan
outlines, numbers) stays where it was. The flat side of each piece, also of a grey one, is a little lighter than the rest: the words of
the page need it. "Bottom, seen through" is the bottom as in a mirror, cut out along the outline that figures.py would draw. The
black-and-white pictures and the icon stay as figures.py draws them.

    pip install bpy numpy scipy scikit-image pillow
    python3 -B tools/redi-barrel/real3d_guide.py                     # everything, into guides/redi-barrel/img/
    python3 -B tools/redi-barrel/real3d_guide.py --out DIR [lift ...]   # into DIR; only these functions of figures.py
    --count: only says how many Blender pictures it needs. Finished ones are kept in the temp folder (redi-barrel-real) and never drawn
    twice; --seconds 50 stops drawing after that time: run it again until nothing is missing.
"""
import base64, concurrent.futures, functools, hashlib, io, os, pickle, subprocess, sys, tempfile, time

ARGS = sys.argv[1:]


def option(name, default=None):
    if name not in ARGS: return default
    i = ARGS.index(name); ARGS.pop(i); return ARGS.pop(i)


OUT, JOB, SHARE, SECONDS = option("--out"), option("--job"), option("--share"), float(option("--seconds", 9999))
COUNT = "--count" in ARGS; NAMES = [a for a in ARGS if a != "--count"]
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "guides", "redi-barrel")]
import figures as G  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

B, M = G.B, G.M
STORE = os.path.join(tempfile.gettempdir(), "redi-barrel-real")
LOOK, SAMPLES, WORKERS = 2, 12, 2                        # raise LOOK when the look changes: everything is drawn again
HALF = 1.5                                               # a render is 2 * HALF radii wide
PLASTIC = {"red": "#a91028", "blue": "#2876ab", "yellow": "#dfd000", "green": "#4f9f18", "grey": "#9d9b95"}
LIGHT = {"red": "#dc4a5c", "blue": "#7cc2ea", "yellow": "#fdf67c", "green": "#90da58", "grey": "#d6d4ce"}
SS = lambda r: 3.7 if r == G.R else 3.3                  # pixels for a point of the picture; the two large pictures are shown larger
ORIG_BARREL, ORIG_SAVE = G.Fig.barrel, G.Fig.save
DONE = []                                                # in a worker: the (name, picture) of one function of figures.py


def barrel(self, cx, cy, st, colour=None, r=G.R, rings={}, far=False, part=None, view=G.VIEW, roll=0):
    if G.INK or r < 30: return ORIG_BARREL(self, cx, cy, st, colour, r, rings, far, part, view, roll)
    assert not roll
    n = len(self.p); seen = ORIG_BARREL(self, cx, cy, st, colour, r, rings, far, part, view)
    outlines = [e for e in self.p[n:] if any(f'stroke="{c}"' in e for c in rings.values())]
    key = (tuple((tuple(tuple(round(float(v), 5) + 0. for v in row) for row in st[p]), (colour and colour(p)) or G.name_of(p)) for p in M.PIECES),
           tuple(tuple(a.round(6).tolist()) for a in (view.right, view.up, view.eye)), far, r)
    cut = None
    if part:
        scene = B.picture(st, view, far, part); cut = tuple(tuple((round(float(x), 3), round(float(y), 3)) for x, y in g) for l in scene.labels for g in scene.rings(l))
    self.p[n:] = [(key, cut, cx, cy, r)] + outlines
    return seen


def save(self, name):
    if all(isinstance(e, str) for e in self.p): return ORIG_SAVE(self, name)
    DONE.append((name, self))


def collect(k):
    G.Fig.barrel, G.Fig.save = barrel, save
    G.OUT = OUT or G.OUT; DONE.clear(); G.one(k)
    return list(DONE)


def file_of(key):
    look = repr((key, LOOK, SAMPLES, SS(key[3]), HALF, PLASTIC, LIGHT, open(os.path.join(HERE, "real3d.py")).read().split("def beside")[0], open(B.__file__).read()))
    return os.path.join(STORE, hashlib.sha1(look.encode()).hexdigest()[:16] + ".png")


def blender(keys):
    """Draws these pictures with one scene: from one to the next only the turns, the colours and the camera change."""
    import numpy as np
    import real3d as R
    R.PLASTIC = PLASTIC; began = time.time(); made = far_now = None
    for key in keys:
        if time.time() - began > SECONDS: break
        pieces, axes, far, r = key; state = {p: m for p, (m, _) in zip(M.PIECES, pieces)}; names = {p: c for p, (_, c) in zip(M.PIECES, pieces)}
        view = B.View(); view.right, view.up, view.eye = map(np.array, axes)
        if far: view.right, view.eye = -view.right, -view.eye              # the other side, as the eye would see it there; then mirrored
        px = round(2 * HALF * r * SS(r))
        if made is None or far != far_now:
            lights = ((-2, 9, 2), (-4, 3, 9), (6, 3, 7))
            R.setup(view, px, HALF, SAMPLES, lights=tuple((-x, -y, -z) for x, y, z in lights) if far else lights)
            sc = R.bpy.context.scene; sc.render.use_persistent_data = True; sc.cycles.max_bounces = 3; made, far_now = R.build(state, names.get, LIGHT), far
        R.place(made, state, names.get); R.aim(view, px, HALF)
        path = file_of(key); R.draw(path + f".{os.getpid()}.png"); os.replace(path + f".{os.getpid()}.png", path)


@functools.lru_cache(None)
def packed(key, cut):
    """(left, top, width, height in radii from the middle, the picture as text)."""
    im = Image.open(file_of(key)).convert("RGBA"); k = im.width / 2 / HALF
    if key[2]: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if cut:
        mask = Image.new("L", (im.width * 2, im.height * 2)); d = ImageDraw.Draw(mask)
        for ring in cut: d.polygon([((HALF + x) * k * 2, (HALF - y) * k * 2) for x, y in ring], fill=255)
        im.putalpha(Image.composite(im.getchannel("A"), Image.new("L", im.size), mask.resize(im.size, Image.LANCZOS)))
    box = im.getchannel("A").point(lambda a: 255 * (a > 8)).getbbox(); im = im.crop(box)
    buf = io.BytesIO(); im.save(buf, "WEBP", quality=78, method=4)
    return box[0] / k - HALF, box[1] / k - HALF, im.width / k, im.height / k, base64.b64encode(buf.getvalue()).decode()


def finish(name, f):
    for i, e in enumerate(f.p):
        if isinstance(e, str): continue
        key, cut, cx, cy, r = e; x, y, w, h, data = packed(key, cut)
        f.p[i] = f'<image x="{cx + x * r:.2f}" y="{cy + y * r:.2f}" width="{w * r:.2f}" height="{h * r:.2f}" href="data:image/webp;base64,{data}"/>'
    G.OUT = OUT or G.OUT; ORIG_SAVE(f, name)


def main():
    if OUT: os.makedirs(os.path.join(OUT, "bw"), exist_ok=True)
    todo = [k for k, a in enumerate(G.ALL) if not NAMES or a.__name__ in NAMES]
    with concurrent.futures.ProcessPoolExecutor() as pool: want = [w for some in pool.map(collect, todo) for w in some]
    need = sorted(dict.fromkeys(e[0] for _, f in want for e in f.p if not isinstance(e, str)), key=lambda k: k[2])
    missing = [k for k in need if not os.path.exists(file_of(k))]
    print(f"{len(want)} pictures of the guide, {len(need)} Blender pictures, {len(missing)} missing", flush=True)
    if COUNT: return
    if missing:
        os.makedirs(STORE, exist_ok=True); job = os.path.join(STORE, f"job{os.getpid()}")
        with open(job, "wb") as f: pickle.dump(missing, f)
        run = [subprocess.Popen([sys.executable, "-B", os.path.abspath(__file__), "--job", job, "--share", str(i), "--seconds", str(SECONDS)], stdout=subprocess.DEVNULL) for i in range(WORKERS)]
        bad = [p.wait() for p in run]; os.remove(job); assert not any(bad), bad
        left = sum(not os.path.exists(file_of(k)) for k in missing)
        if left: sys.exit(f"{left} still missing: run it again")
    for name, f in want: finish(name, f)


if __name__ == "__main__":
    if JOB: blender(pickle.load(open(JOB, "rb"))[int(SHARE)::WORKERS])
    else: main()
