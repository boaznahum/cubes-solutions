"""The pictures of the 4x4 guide with Boaz's real cube: the shape and the colours of guides/big-cubes/look.json, drawn by tools/big-cubes/cube3d.py.

    pip install bpy pillow numpy scikit-image
    python3 -B tools/4x4/real3d_guide.py [NAME ...] [--samples 32] [--store FOLDER]      writes guides/4x4/img/

guides/4x4/figures.py makes every picture; this only puts another drawing in the place of its flat cube. Same place, same size: the camera
looks along (1, 1, 1), so outlines and arrows fit. --store: the drawn cubes are kept there and taken again when nothing has changed."""
import base64, hashlib, io, math, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); GUIDE = os.path.join(HERE, '../../guides/4x4')
args = sys.argv[1:]
def option(name, default):
    if name not in args: return default
    i = args.index(name); value = args[i + 1]; del args[i:i + 2]; return value
SAMPLES, STORE = int(option('--samples', 32)), option('--store', None)
sys.path[:0] = [GUIDE, os.path.join(HERE, '../big-cubes')]
import figures as G
import cube3d as C
from PIL import Image
POINTS = 84                                                     # of a drawn cube for each piece: enough for the largest one; then scaled down
SHARP = {360: 3, 760: 2.5}                                      # picture points for each unit of a drawing this wide: a phone has 3 for each of its 360; the small ones of the cheat sheets too


DRAWN = {}


def shoot(fill, frame):
    sc = C.scene(SAMPLES); fill(); C.B.guide_view(sc, *frame); return C.B.rim(C.B.render(sc))


def picture(n, seen, hidden):
    """The cube and its hidden faces, and half its width and height in pieces, from the cube's middle. Equal cubes are drawn once."""
    far = [[k * n * G.FAR for k in G.HIDDEN[h]] for h in hidden]; e = (-n / 2 - .05, n / 2 + .05); corners = [(a, b, c) for a in e for b in e for c in e]
    for q in far: corners += [tuple(q[k] if q[k] else v[k] for k in range(3)) for v in corners[:8]]
    xy = [G.proj(v, 0, 0, 1) for v in corners]; w, h = (2 * round((max(abs(v[k]) for v in xy) + .12) * POINTS) for k in (0, 1)); rx, ry = w / 2 / POINTS, h / 2 / POINTS
    frame = max(w, h) / POINTS / math.sqrt(1.5), w, h
    code = ''.join(open(m.__file__).read() for m in (C, C.T, C.B)); path = os.path.join(STORE or HERE, hashlib.sha1(repr((n, seen, hidden, frame, SAMPLES, C.LOOK, code)).encode()).hexdigest()[:16] + '.png')
    if path in DRAWN: return DRAWN[path], rx, ry
    if STORE and os.path.exists(path): DRAWN[path] = Image.open(path).convert('RGBA'); return DRAWN[path], rx, ry
    t = time.time(); pieces = {p: {} for p, _ in G.big.stickers(n)[0]}
    for p, (axis, sign) in G.big.stickers(n)[0]: pieces[p][tuple(sign if k == axis else 0 for k in range(3))] = 'grey'        # a side that can't be seen
    for p, way, colour in seen: pieces[p][way] = colour
    img = shoot(lambda: C.cube(n, pieces), frame)
    if hidden:                                                  # drawn without the cube, which would put them in its shadow
        ways = [G.HIDDEN[x] for x in hidden]
        back = shoot(lambda: [C.plate(n, {p: c for p, w, c in seen if w == way}, way, n * G.FAR) for way in ways], frame); back.alpha_composite(img); img = back
    DRAWN[path] = img
    if STORE: os.makedirs(STORE, exist_ok=True); img.save(f'{path}.{os.getpid()}.png'); os.replace(f'{path}.{os.getpid()}.png', path)
    print(f'  drawn {img.size}, {time.time() - t:.0f} s', flush=True); return img, rx, ry


def draw(f, n, seen, hidden, ox, oy, s):
    img, rx, ry = picture(n, seen, hidden); box = img.getbbox(); k = s / POINTS; sharp = SHARP.get(f.w, 3.3); buf = io.BytesIO()
    x, y, w, h = ox - rx * s + box[0] * k, oy - ry * s + box[1] * k, (box[2] - box[0]) * k, (box[3] - box[1]) * k
    img.crop(box).resize((round(w * sharp), round(h * sharp)), Image.LANCZOS).save(buf, 'WEBP', quality=90, method=6)
    f.p.append(f'<image x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" href="data:image/webp;base64,{base64.b64encode(buf.getvalue()).decode()}"/>')


G.draw = draw
if __name__ == '__main__': G.main(args)
