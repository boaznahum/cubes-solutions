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
SHARP = 3                                                       # picture points for each unit of the drawing: a phone has 3 for each of its 360


def shoot(fill, frame):
    sc = C.scene(SAMPLES); fill(); C.B.guide_view(sc, *frame); return C.B.rim(C.B.render(sc))


def picture(n, seen, hidden, s):
    """The cube and its hidden faces, and half its width and height in units of the drawing, from the cube's middle"""
    far = [[k * n * G.FAR for k in G.HIDDEN[h]] for h in hidden]; e = (-n / 2 - .05, n / 2 + .05); corners = [(a, b, c) for a in e for b in e for c in e]
    for q in far: corners += [tuple(q[k] if q[k] else v[k] for k in range(3)) for v in corners[:8]]
    xy = [G.proj(v, 0, 0, s) for v in corners]; rx, ry = (max(abs(v[k]) for v in xy) + 3 for k in (0, 1))
    w, h = round(2 * rx * SHARP), round(2 * ry * SHARP); frame = max(w, h) / SHARP / (s * math.sqrt(1.5)), w, h
    code = ''.join(open(m.__file__).read() for m in (C, C.T, C.B)); path = STORE and os.path.join(STORE, hashlib.sha1(repr((n, seen, hidden, frame, SAMPLES, C.LOOK, code)).encode()).hexdigest()[:16] + '.png')
    if path and os.path.exists(path): return Image.open(path).convert('RGBA'), rx, ry
    t = time.time(); pieces = {p: {} for p, _ in G.big.stickers(n)[0]}
    for p, (axis, sign) in G.big.stickers(n)[0]: pieces[p][tuple(sign if k == axis else 0 for k in range(3))] = 'grey'        # a side that can't be seen
    for p, way, colour in seen: pieces[p][way] = colour
    img = shoot(lambda: C.cube(n, pieces), frame)
    if hidden:                                                  # drawn without the cube, which would put them in its shadow
        ways = [G.HIDDEN[x] for x in hidden]
        back = shoot(lambda: [C.plate(n, {p: c for p, w, c in seen if w == way}, way, n * G.FAR) for way in ways], frame); back.alpha_composite(img); img = back
    if path: os.makedirs(STORE, exist_ok=True); img.save(path)
    print(f'  drawn {img.size}, {time.time() - t:.0f} s', flush=True); return img, rx, ry


def draw(f, n, seen, hidden, ox, oy, s):
    img, rx, ry = picture(n, seen, hidden, s); buf = io.BytesIO(); box = img.getbbox(); img.crop(box).save(buf, 'WEBP', quality=90, method=6)
    x, y, w, h = ox - rx + box[0] / SHARP, oy - ry + box[1] / SHARP, (box[2] - box[0]) / SHARP, (box[3] - box[1]) / SHARP
    f.p.append(f'<image x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" href="data:image/webp;base64,{base64.b64encode(buf.getvalue()).decode()}"/>')


G.draw = draw
if __name__ == '__main__': G.main(args)
