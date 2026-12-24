"""The videos with the realistic cube: make.py's cube replaced by pictures of real3d.py's Blender cube.

    python3 realistic.py part1-story.txt CUBES_DIR --count       # how many pictures it needs, and how many are missing
    python3 realistic.py part1-story.txt CUBES_DIR               # draws the missing ones (a stopped run goes on)
    python3 realistic.py part1-story.txt CUBES_DIR 0/3           # the same, shared by 3 runs: 0/3, 1/3 and 2/3
    ... --half, here and for make.py                             # turns with 15 pictures a second: half the work
    python3 make.py part1-story.txt --real CUBES_DIR             # then the video: part1-story-real.mp4

Same script, same voice, same timing as the drawn video; only the cube looks different. Each picture is one cube on a
clear background, named after what it shows, so the same cube is drawn once for all places and all videos.
"""
import functools
import hashlib
import math
import os
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "guides", "bandaged-5x5"))
import model as M  # noqa: E402

SIZE, SAMPLES = 640, 24                   # pixels and quality of one cube picture
VIEW = 9.6                                # how many cubies wide that picture is (room for a turning corner)
VIEW_SHADOW, SIZE_SHADOW = 17.5, 960      # the same with the hidden faces round the cube


def cube_key(K, state, colour, move=None, part=0.0, new=(), extra=(), shadow=0.0):
    """All that decides how the cube looks: (tiles, turn, how far); a tile is (cells, side, colour or None, outlined)."""
    if move and part >= 1:
        state, move = K.M.apply(state, move), None
    if not move or part <= 0:
        move, part = None, 0.0
    ts = []
    for cells, n, home in K.tiles(state):
        hp, hn = K.M.STICKERS[home]
        ts.append((tuple(cells), tuple(n), K.M.FACE_OF[hn] if hp in K.COLOURS[colour] or hp in extra else None, hp in new))
    key = tuple(sorted(ts, key=lambda t: t[:2])), move, round(part, 4)
    return key + (round(shadow, 3),) if shadow else key


def view(key):
    """How many cubies wide the picture is, and its pixels: more with the hidden faces round the cube."""
    return (VIEW_SHADOW, SIZE_SHADOW) if len(key) > 3 else (VIEW, SIZE)


def on_screen(v, ox, oy, s):
    """Where real3d.py's camera sees the point v (right, up, front) of a cube with its middle at (ox, oy)."""
    p = (v[0], -v[2], v[1])                # as in real3d.turned
    c = (19, -19, 16.5)                    # real3d.py's camera, looking at the middle
    r = math.sqrt(sum(x * x for x in c))
    back = [x / r for x in c]
    right = [math.sqrt(0.5), math.sqrt(0.5), 0]
    up = [back[1] * right[2] - back[2] * right[1], back[2] * right[0] - back[0] * right[2],
          back[0] * right[1] - back[1] * right[0]]
    x, y, z = (sum(a * b for a, b in zip(p, w)) for w in (right, up, back))
    k = r / (r - z) * math.sqrt(1.5) * s
    return ox + x * k, oy - y * k


def file_of(folder, key):
    if key[1] and key[1].endswith("2") and M.move_spec(key[1][:-1])[2] == 3:
        key += ("turns like the quarter turn",)      # until 2026-12-22 these were drawn turning the other way
    return os.path.join(folder, hashlib.sha1(repr((key, SIZE, SAMPLES)).encode()).hexdigest()[:16] + ".png")


@functools.lru_cache(48)
def loaded(path, px):
    im = Image.open(path).convert("RGBA")
    bright = ImageEnhance.Brightness(im.convert("RGB")).enhance(1.12)
    bright.putalpha(im.getchannel("A"))
    return bright.resize((px, px), Image.LANCZOS)


@functools.lru_cache(4)
def background(w, h):
    """A plain grey table, lighter towards the reader."""
    im = Image.new("RGB", (1, h))
    for y in range(h):
        im.putpixel((0, y), tuple(round(a + (b - a) * y / h) for a, b in zip((150, 156, 166), (200, 204, 210))))
    return im.resize((w, h))


@functools.lru_cache(16)
def shade(px):
    m = Image.new("L", (px, px // 3), 0)
    ImageDraw.Draw(m).ellipse((px * 0.14, px * 0.07, px * 0.86, px * 0.26), fill=95)
    return m.filter(ImageFilter.GaussianBlur(px * 0.03))


def paste(K, folder, im, ox, oy, s, key):
    """The cube with its middle at (ox, oy), as big as make.py draws it at size s."""
    px = round(VIEW * math.sqrt(1.5) * s)
    if len(key) < 4:                       # no table under it when the bottom face floats there
        m = shade(px)
        im.paste((70, 68, 64), (round(ox - px / 2), round(oy + 0.40 * px - m.height / 2)), m)
    px = round(view(key)[0] * math.sqrt(1.5) * s)
    c = loaded(file_of(folder, key), px)
    im.paste(c, (round(ox - px / 2), round(oy - px / 2)), c)


def cubes(pic, K):
    """Every cube a frame shows (a frame is a make.render or a make.mix of two)."""
    if pic.func is K.mix:
        for p in pic.args[:2]:
            yield from cubes(p, K)
        return
    sc, move, part = pic.args
    if not sc["big"] and not sc["row"]:
        yield cube_key(K, sc["state"], sc["colour"], move, part, sc["new"], sc["extra"], sc["shadow"])
    for c in (sc["goal"], sc["inset"], *sc["row"]):
        if c:
            yield cube_key(K, c["state"], c["colour"], new=c.get("new", ()), extra=c.get("extra", ()),
                           shadow=c.get("shadow", 0.0))


def draw_missing(R, folder, missing):
    """R: the module real3d."""
    by_turn = {}
    for key in missing:
        by_turn.setdefault(key[:2] + (len(key) > 3,), []).append(key)
    done = 0
    for (ts, move, shadow), keys in by_turn.items():
        turning, axis, full = R.scene(ts, move or "-", 0, True)
        R.close_up(*view(keys[0]))
        ghosts = R.hidden_faces(ts, move or "-") if shadow else None
        for key in keys:
            if shadow:
                ghosts(full * key[2], key[3])
            turning.rotation_euler[axis] = full * key[2]
            path = file_of(folder, key)
            R.draw(path[:-4] + ".part.png")
            os.replace(path[:-4] + ".part.png", path)
            done += 1
            print(f"cube {done} of {len(missing)}", flush=True)


def main():
    script, folder = os.path.abspath(sys.argv[1]), sys.argv[2]
    options, sys_args = [a for a in sys.argv if a[:2] == "--"], [a for a in sys.argv[1:] if a[:2] != "--"]
    count = "--count" in options
    os.makedirs(folder, exist_ok=True)
    sys.argv = ["real3d.py", os.devnull, "solved", "-", "0", str(SIZE), str(SAMPLES)]
    if count:
        sys.argv = ["make.py", os.devnull]
        import make as K
    else:
        import real3d as R
        K = R.K
    K.SCRIPT, K.HALF = script, "--half" in options
    need, frames = {}, [0]

    def look(pic, n):
        frames[0] += n
        for key in cubes(pic, K):
            need[key] = None
    K.HOLD = K.VOICE_OFF = True                     # the turns are the same with and without the voice
    K.play(look)
    missing = [k for k in need if not os.path.exists(file_of(folder, k))]
    print(f"{frames[0]} frames; {len(need)} cube pictures, {len(missing)} missing", flush=True)
    if count:
        return
    if len(sys_args) > 2:                  # this run's share, whole turns together
        i, n = map(int, sys_args[2].split("/"))
        turns = list(dict.fromkeys(k[:2] for k in need))      # a turn and its hidden faces together
        mine = set(turns[i::n])
        missing = [k for k in missing if k[:2] in mine]
    draw_missing(R, folder, missing)

if __name__ == "__main__":
    main()
