"""The clip "How we write the moves": every move of the guide's list, one after the other, with its letter. No voice, no subtitles.

    python3 intro.py                                      # checks the clip against the guide's model.py, draws nothing
    python3 intro.py draw FOLDER 1080 64                  # the pictures of the puzzle: folder, height of the video, samples (Blender)
    python3 intro.py draw FOLDER 1080 64 --part 1/3       # only every third picture, to share the work between programs
    python3 intro.py draw FOLDER 540 16 --stills          # only the pictures that --sheet needs
    ... --moves B,F                                       # with --stills or sheet: only of these moves
    python3 intro.py sheet FOLDER 540 OUT.jpg             # stills of the video on one picture, to look at
    python3 intro.py join FOLDER 1080 OUT.mp4 [CRF]       # the whole video (Pillow, ffmpeg)
    CUBE_GPU=1 python3 intro.py draw ...                  # with the NVIDIA card

It speaks the language of the guide's pictures (figures.py, move_pictures): point of view D, the arrow of the move, full colour
moves and pale stays, the hidden faces float beside the puzzle where they matter. As in the 3x3's videos they move with the turn
(Boaz, 2026-12-30): see Joiner.plates. Blender draws only the puzzle and its arrow, on nothing; the floating faces, the letter, the words and the logo are laid on it by `join`. So a change of those draws nothing anew.
A picture that is in FOLDER already is not drawn again: take a new folder after a change of the model.

The moves stand in MOVES. Each begins where the one before ended: R' takes R back, and y, y2, y is once round.
"""
import functools
import math
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, ".."))
import real3d as P  # noqa: E402  (it puts guides/polaris-cube on the path)
import figures as G  # noqa: E402
import moves as M  # noqa: E402
from model import AXIS, LETTERS, START, corner, play  # noqa: E402
from render import camera  # noqa: E402

FPS = 30
MOVES = "R R' L L' B B' F F' r r' f f' y y2 y".split()
SECONDS = {"turn": 1.6, "y": 1.9, "y2": 2.8, "half": 1.6}
ROOM = 6.4                                 # what a picture of Blender shows, which is square, in half edges of the puzzle
NEAR, WIDE = (0.16, 3.9, *G.FRONT), (0.71, 4.85, *G.FRONT)
HIGH, LOW = (0.96, 5.4, *G.FRONT), (-0.46, 5.12, *G.FRONT)      # (the middle of the video over the middle of the puzzle, what it shows from
#                                            top to bottom), in half edges: for most moves; y, with the back above; B, the back further out; with the bottom below.
#                                            As near as what stands still allows. In a turn a floating piece may leave the picture and
#                                            come back (Boaz, 2026-12-30: "dont zoom out too much")
SOFT = 0.15, 0.45                          # a tile whose way to its floating face is done to this share begins to be seen, and is fully there
QUICK = 5                                  # in so many pictures the names of the floating faces go at the begin of a turn, and come at its end
NORMAL = {"right": (1, 0, 0), "bottom": (0, -1, 0), "back": (0, 0, -1)}
MONO = os.path.join(HERE, "..", "..", "fonts", "DejaVuSansMono-Bold.ttf")      # its small l has a tail: not a bar, not a capital I
BACK = (0xF4, 0xF3, 0xF0)
CAM = camera("F", "U", *P.VIEW)             # the floating faces look the same in every view of the guide (figures.shadows)
EYE, SEEN = P.VIEW, CAM                    # how the puzzle itself is seen: clips.py may set another view
smooth = M.smooth
MIDDLE = {f: np.array([math.cos(math.radians(way)), math.sin(math.radians(way))]) @ CAM[:2] for f, (way, _, _) in G.PLACE.items()}      # the way to each floating face


def where_of(m):
    return LOW if m[0] in "Ff" else HIGH if m[0] == "B" else WIDE if m[0] == "y" else NEAR


def name_at(f, out):
    """Where the middle of the name of a floating face is, from its own middle, as the guide has it."""
    return G.NAME_UP if f == "back" and out == G.FAR_B else G.SHADOW[f]


def floats_of(m):
    """The hidden faces that float at the move m: ((name, how far out as the guide has it, share: 0 on the puzzle, 1 at its place), ...)."""
    far = G.far_for([m])
    return tuple((f, far.get(f, G.PLACE[f][1]), 1.0) for f in NORMAL if f in G.HIDDEN_OF[m[0]])


def between(a, b, t):
    """The floating faces on their way from a to b. Who isn't in one of them is on the puzzle there, behind it."""
    a, b = ({f: v for f, *v in x} for x in (a, b))
    out = []
    for f in NORMAL:
        if f in a or f in b:
            (d0, s0), (d1, s1) = a.get(f, (b.get(f, (0, 0))[0], 0)), b.get(f, (a.get(f, (0, 0))[0], 0))
            out.append((f, round(d0 + (d1 - d0) * t, 3), round(s0 + (s1 - s0) * t, 3)))
    return tuple(out)


def movers(pose, m):
    """The pieces that the move m takes along."""
    if m[0] == "y":
        return list(pose)
    if m[0].isupper():
        return M.movers(pose, LETTERS[m[0]])
    k = corner(LETTERS[m[0]].upper())
    return [q for q in pose if q[0] != "star" and M.cap(pose[q], q) == k]


def part_of(pose, m):
    """(how the pose looks when the share t of the move m is done, number of pictures)"""
    if m[0] == "y":
        deg = -180 if m == "y2" else -90                   # clockwise from above: the front goes to the left
        return lambda t: {q: P.spin((0, 1, 0), deg * t) @ a for q, a in pose.items()}, round(SECONDS[m] * FPS)
    go, k = movers(pose, m), corner(LETTERS[m[0]].upper())
    assert len(go) == (19 if m[0].isupper() else 4), (m, len(go))
    deg = 120 if m.endswith("'") else -120
    return lambda t: {q: P.spin(k, deg * t) @ a if q in go else a for q, a in pose.items()}, round(SECONDS["turn"] * FPS)


def story():
    """({name: (pose, the move whose arrow and pale pieces it has, or None)}, the line of the video).
    One item of the line is one frame: (A, B, share of B, view). A and B are looks: (name of the picture, the letter, the floating
    faces as floats_of(), the move whose still pieces are pale, or None); view: as NEAR."""
    pics, line = {}, []

    def hold(look, seconds, view):
        line.extend([(look, look, 0, view)] * round(seconds * FPS))

    def fade(a, b, seconds, view):
        n = round(seconds * FPS)
        line.extend((a, b, round(smooth(i / n), 4), view) for i in range(1, n + 1))
    n = round(SECONDS["half"] * FPS)
    for i in range(n + 1):
        pics[f"half-{i:03d}"] = P.matrices(60 * smooth(i / n)), None
    opening = [(f"half-{i:03d}", "", (), None) for i in range(n + 1)]
    hold(opening[0], 1.0, NEAR)
    for look in opening[1:]:
        hold(look, 1 / FPS, NEAR)
    pose, now, view = P.matrices(60), opening[-1], NEAR
    hold(now, 0.6, view)

    def glide(now, letter, floats, to):
        """The next letter, while the view and the floating faces go where they must be."""
        n, there = round((0.3 if view == to and now[2] == floats else 0.8) * FPS), (now[0], letter, floats, None)
        for i in range(1, n + 1):
            t = smooth(i / n)
            f = between(now[2], floats, t)
            line.append(((now[0], now[1], f, None), (now[0], letter, f, None), round(min(t * 2, 1), 4), tuple(a + (b - a) * t for a, b in zip(view, to))))
        return there, to
    for number, m in enumerate(MOVES, 1):
        floats = floats_of(m)
        start, view = glide(now, m, floats, where_of(m))
        part, n = part_of(pose, m)
        names = [f"{number:02d}-{m.replace(chr(39), 'i')}-{i:03d}" for i in range(n + 1)]
        for i, name in enumerate(names):
            pics[name] = part(smooth(i / n)), m
        ready = (names[0], m, floats, m)
        fade(start, ready, 0.3, view)
        hold(ready, 0.9, view)
        for name in names[1:]:
            hold((name, m, floats, m), 1 / FPS, view)
        pose, end = part(1), (names[-1], m, floats, m)
        hold(end, 0.35, view)
        same = next((k for k, (p, a) in pics.items() if a is None and all(np.allclose(p[q], pose[q], atol=1e-6) for q in pose)), None)
        if not same:
            same = f"{number:02d}-after"
            pics[same] = pose, None
        now = (same, m, floats, None)
        fade(end, now, 0.3, view)
        hold(now, 0.6, view)
    assert now[0] == opening[-1][0], "the clip doesn't end where it began"
    view = glide(now, "", (), NEAR)[1]
    for look in opening[::-1][1:]:
        hold(look, 1 / FPS, view)
    hold(opening[0], 1.2, view)
    return pics, line


def check():
    """After every move each of the 78 surfaces is where model.py has it, with its colour, in the reader's hold."""
    places = M.surfaces(P.matrices(60))
    pose, done = P.matrices(60), []
    home = lambda q, i: (q[1], q[1]) if q[0] == "star" else (q[1], AXIS[P.OUTLINES[q][i][0]]) if q[0] == "corner" else q      # noqa: E731
    for m in MOVES:
        pose = part_of(pose, m)[0](1)
        done.append(m)
        state, now = play(" ".join(done)), M.surfaces(pose)
        assert len(now) == 78 and set(now) == set(places), f"after {m}: a surface is in no place"
        for spot, (q, i) in now.items():
            p, j = places[spot]
            assert state[home(p, j)] == START[home(q, i)], (done, home(p, j))
    assert play(" ".join(done)) == START
    return len(MOVES)


def draw(folder, height, samples, part=(1, 1), stills=False):
    import bpy
    import tempfile
    import arrows3d as A
    P.build()
    px = round(height * ROOM / NEAR[1] / 2) * 2
    with tempfile.TemporaryDirectory() as d:                 # real3d's own render() sets the camera and the light
        P.render(os.path.join(d, "x.png"), yaw=P.VIEW[0], pitch=P.VIEW[1], px=16, samples=1, scale=ROOM)
    sc = bpy.context.scene
    sc.cycles.samples = samples
    if os.environ.get("CUBE_GPU") == "1" and not P.graphics_card(sc):
        sys.exit("no NVIDIA card that Blender can use")
    sc.render.resolution_x = sc.render.resolution_y = px
    sc.render.use_persistent_data = True
    os.makedirs(folder, exist_ok=True)
    pics, line = story()
    names = sorted({look[0] for i in still_frames(line) for look in line[i][:2]}) if stills else sorted(pics)
    last = "nothing yet"
    for i, name in enumerate(names):
        path = os.path.abspath(os.path.join(folder, name + ".png"))
        if i % part[1] != part[0] - 1 or os.path.exists(path):
            continue
        pose, m = pics[name]
        key = name.rsplit("-", 1)[0] if m else None
        if key != last:                                      # another move: its arrow, and pale what stays
            A.clear()
            go = movers(pose, m) if m else pose
            if m:                                            # who moves is asked at the start of the move
                go = movers(pics[key + "-000"][0], m)
                c, way, wide = G.arrow_of(m)
                size = A.TWIST if wide == "twist" else A.WHOLE if c == "y" else A.TURN
                A.put((0, 1.3, 0) if c == "y" else corner(c), way, size, CAM[2], G.INK)
            P.paint(START, pale=[q for q in pose if q not in go])
            last = key
        M.show(pose)
        sc.render.filepath = path
        bpy.ops.render.render(write_still=True)
        print(f"{name}, {i + 1} of {len(names)}", flush=True)


@functools.lru_cache(None)
def tiles():
    """[(piece, normal, colour, its shape, the dark ground round it)]: the coloured surfaces of the closed cube as flat tiles, in the
    shapes of the guide's floating faces (figures.flat_face), as points of the solved puzzle."""
    from shapely.geometry import Polygon, box
    flat = [("leaf" if kind == "tri" else kind, np.array(pts) * 0.98) for kind, pts in G.face_parts(-1, -1, 0.02)]
    out = []
    for q, faces in P.OUTLINES.items():
        for (letter, pts), colour in zip(faces, P.piece_colours(START, q)):
            n = np.array(AXIS[letter], float)
            a = np.array(next(v for v in AXIS.values() if np.dot(v, n) == 0), float)
            b = np.cross(n, a)
            mid = np.mean([(np.dot(v, a), np.dot(v, b)) for v in pts], axis=0) if q[0] != "star" else np.zeros(2)
            shape = min((f for kind, f in flat if kind == q[0]), key=lambda f: np.linalg.norm(f.mean(axis=0) - mid))
            ground = Polygon(shape).buffer(0.09, join_style=2, mitre_limit=1.5).intersection(box(-1, -1, 1, 1))
            up = lambda uv: n + np.outer(np.asarray(uv)[:, 0], a) + np.outer(np.asarray(uv)[:, 1], b)      # noqa: E731
            out.append((q, n, tuple(colour), up(shape), up(ground.exterior.coords[:-1])))
    return out


def place(n, floats):
    """Where a tile that looks to n goes: (share of the way done, size, middle of its side): a point p of the closed cube -> size * (p - n) +
    middle. As the 3x3's float_out: nothing on the sides that we see, all of it on a hidden side, and between them on the way, so that
    nothing jumps. From one floating face to the next it goes round the puzzle, not through its middle."""
    away = min(1.0, float(n[0] - n[1] - n[2]))               # we see the left, the top and the front
    hidden = {f: max(0.0, float(np.dot(n, k))) ** 2 for f, k in NORMAL.items()}
    if away < 1e-6:
        return 0.0, 1.0, n
    part = [(f, out, away * share * hidden[f] / sum(hidden.values())) for f, out, share in floats]
    done = sum(p for *_, p in part)
    if done < 1e-6:
        return 0.0, 1.0, n
    mid = sum(p * MIDDLE[f] for f, _, p in part)
    mid = mid / np.linalg.norm(mid) * sum(p * out for _, out, p in part)
    return done, 1 + sum(p * (G.PLACE[f][2] - 1) for f, _, p in part), (1 - done) * n + mid


class Joiner:
    """Puts one frame of the video together. The drawings of Blender are read from `folder`; the video is `height` high."""
    def __init__(self, folder, height, pics=None):
        self.folder, self.h, self.w = folder, height, round(height * 16 / 9 / 2) * 2
        self.pics = pics or story()[0]
        self.look = functools.lru_cache(8)(self.look)
        self.closed = {q: np.linalg.inv(m) for q, m in P.matrices(60).items()}

    def xy(self, v, view, q=1, cam=None):
        x, y, _ = (CAM if cam is None else cam) @ np.asarray(v, float)
        unit = self.h / view[1]
        return (self.w / 2 + x * unit) * q, (self.h / 2 - (y - view[0]) * unit) * q

    def puzzle(self, name):
        from PIL import Image
        return Image.open(os.path.join(self.folder, name + ".png")).convert("RGBA")

    def colour(self, name, q, colour, goes):
        """The colour of a tile of the piece q: pale if it stays while others go."""
        if goes:
            return colour
        return (206, 205, 200) if min(colour) > 200 else tuple(round(0.3 * x + 0.7 * y) for x, y in zip(colour, (236, 234, 228)))

    def rims(self, d, parts, line):
        """Outlines of single tiles: none here, see clips.py."""

    def plates(self, name, floats, pale, view):
        """The floating faces, on nothing. Every tile is where its piece is at this moment, moved to where place() says: so in a
        turn it goes with its piece, from one hidden side to the next, or to the puzzle when it comes to a side that we see."""
        from PIL import Image, ImageDraw
        q_, (pose, _) = 2, self.pics[name]
        go = set(movers(self.pics[name.rsplit("-", 1)[0] + "-000"][0], pale)) if pale else set(pose)
        big = Image.new("RGBA", (self.w * q_, self.h * q_), (0, 0, 0, 0))
        groups, line = {}, max(2, round(0.022 * self.h / view[1] * q_))
        for q, n, colour, shape, ground in tiles():
            m = pose[q] @ self.closed[q]
            way = m @ n
            far, k, mid = place(way, floats)
            if far < SOFT[0]:
                continue
            colour = self.colour(name, q, colour, q in go)
            put = lambda pts: [self.xy(k * (m @ v - way) + mid, view, q_, far * CAM + (1 - far) * SEEN) for v in pts]      # noqa: E731
            groups.setdefault(tuple(np.round(way, 5)), (far, way, []))[2].append((colour, put(shape), put(ground), q))
        for far, way, parts in sorted(groups.values(), key=lambda g: float((CAM @ g[1])[2])):      # the far ones first
            one = Image.new("RGBA", big.size, (0, 0, 0, 0)) if far < SOFT[1] else big
            d = ImageDraw.Draw(one)
            for _, _, ground, _ in parts:
                d.polygon(ground, fill=G.BODY)
            for colour, shape, _, _ in parts:
                d.polygon(shape, fill=colour)
                d.line(shape + shape[:2], fill=G.BODY, width=line, joint="curve")
            self.rims(d, parts, line)
            if one is not big:                               # close to the puzzle it comes and goes softly
                one.putalpha(one.getchannel("A").point(lambda v, k=max(0, far - SOFT[0]) / (SOFT[1] - SOFT[0]): round(v * k)))
                big.alpha_composite(one)
        d = ImageDraw.Draw(big)
        i = int(name.rsplit("-", 1)[1]) if pale else 0       # in a turn the faces leave their names
        last = max(int(k.rsplit("-", 1)[1]) for k in self.pics if k.startswith(name.rsplit("-", 1)[0] + "-") and k[-1].isdigit()) if pale else 0
        for f, out, share in floats:
            unit = self.h / view[1] * q_
            x, y = self.xy(out * MIDDLE[f], view, q_)
            shown = round(255 * max(0, 2 * share - 1) * (1 - min(i, last - i, QUICK) / QUICK))
            if shown:
                dx, dy = name_at(f, out)
                self.word(ImageDraw.Draw(big), x + dx * unit, y - dy * unit, f, unit, shown)
        return big.resize((self.w, self.h), Image.LANCZOS)

    @staticmethod
    def word(d, x, y, text, unit, shown=255):
        d.text((x, y), text, fill=(140, 139, 134, shown), font=G.bold(0.19 * unit), anchor="mm")

    def look(self, look, view):
        from PIL import Image, ImageDraw, ImageFont
        name, m, floats, pale = look
        im = Image.new("RGBA", (self.w, self.h), BACK + (255,))
        if floats:
            im.alpha_composite(self.plates(name, floats, pale, view))
        unit = self.h / view[1]
        p, size = self.puzzle(name), round(ROOM * unit)
        if p.width != size:
            p = p.resize((size, size), Image.LANCZOS)
        x, y = self.xy((0, 0, 0), view)
        over = Image.new("RGBA", im.size, (0, 0, 0, 0))
        over.paste(p, (round(x - size / 2), round(y - size / 2)))
        im.alpha_composite(over)
        d = ImageDraw.Draw(im)
        self.word(d, self.w / 2 + view[2] * unit, self.h / 2 + (view[0] - view[3]) * unit, "front", unit)
        if m:                                                # the letter: always at the same place, in the purple of the arrow
            d.text((self.w * 0.10, self.h * 0.60), m, fill=G.INK, font=ImageFont.truetype(MONO, round(self.h * 0.21)), anchor="mm")
        return im.convert("RGB")

    def frame(self, item):
        import contact
        import logo_on
        from PIL import Image, ImageDraw
        a, b, share, view = item
        im = self.look(b, view) if share >= 1 else self.look(a, view)
        im = im.copy() if a == b or share in (0, 1) else Image.blend(im, self.look(b, view), share)
        k = self.h / 720
        logo_on.put(im, *(round(v * k) for v in logo_on.ON_VIDEO))
        contact.on_video(ImageDraw.Draw(im), 1280, 720, k, lambda s: G.bold(s * k))
        return im


def check_tiles():
    """After every move the floating tiles have the colours that the guide's own drawing of the hidden faces has (figures.flat_face)."""
    from PIL import Image, ImageDraw
    j, view, floats = Joiner(None, 270), (0, 9.0), tuple((f, G.PLACE[f][1], 1.0) for f in NORMAL)
    pose, done = P.matrices(60), []
    for m in MOVES:
        pose = part_of(pose, m)[0](1)
        done.append(m)
        j.pics["now"] = pose, None
        mine = np.asarray(j.plates("now", floats, None, view), int)
        big = Image.new("RGBA", (j.w * 2, j.h * 2), (0, 0, 0, 0))
        for f, out, _ in floats:
            G.flat_face(ImageDraw.Draw(big), lambda v: j.xy(v, view, 2), play(" ".join(done)), NORMAL[f], lambda p, f=f, out=out: G.PLACE[f][2] * (np.asarray(p, float) - NORMAL[f]) + out * MIDDLE[f],
                        j.h / view[1] * 2 * G.PLACE[f][2])
        guide = np.asarray(big.resize((j.w, j.h), Image.LANCZOS), int)
        there = guide[..., 3] > 250
        wrong = (np.abs(mine[..., :3] - guide[..., :3]).max(-1) > 90) & there
        assert wrong.sum() < 0.02 * there.sum(), f"after {m}: {wrong.sum()} of {there.sum()} points of the floating faces differ from the guide"


def still_frames(line):
    """The frames to look at: the cube, and of every move the ready arrow, the turn in thirds, its end, and after it."""
    out, seen = [0, len(line) - 1], set()
    for i, (a, b, share, view) in enumerate(line):
        number = a[0].split("-")[-1]
        if a == b and a not in seen and a[1] and (number in ("000", "016", "024", "032") or not a[3] or line[i - 1][0] == a):
            out.append(i)
            seen.add(a)
    only = sys.argv[sys.argv.index("--moves") + 1].split(",") if "--moves" in sys.argv else None
    return sorted(i for i in out if not only or line[i][0][1] in only)


def room():
    """{move: (left, right, lowest, highest) point of the floating faces and their names where they stand still}, in half edges from the middle of the puzzle."""
    pics, line = story()
    out, closed = {}, {q: np.linalg.inv(m) for q, m in P.matrices(60).items()}
    for (name, m, floats, pale), b, share, view in line:
        if floats and not pale and share == 0 and name in pics:
            for f, far, _ in floats:                         # their names, 0.12 up and down from their middle
                x, y = far * CAM[:2] @ MIDDLE[f] + name_at(f, far)
                old = out.get(m, (9, -9, 9, -9))
                out[m] = min(old[0], x), max(old[1], x), min(old[2], y - 0.12), max(old[3], y + 0.12)
            for q, n, _, _, ground in tiles():
                a = pics[name][0][q] @ closed[q]
                done, k, mid = place(a @ n, floats)
                if done > 0.5:
                    xy = (k * (ground @ a.T - a @ n) + mid) @ CAM[:2].T
                    old = out.get(m, (9, -9, 9, -9))
                    out[m] = min(old[0], xy[:, 0].min()), max(old[1], xy[:, 0].max()), min(old[2], xy[:, 1].min()), max(old[3], xy[:, 1].max())
    return {m: tuple(round(float(x), 2) for x in v) for m, v in out.items()}


def sheet(folder, height, out, columns=5, width=640):
    from PIL import Image, ImageDraw
    line, j = story()[1], Joiner(folder, height)
    there = still_frames(line)
    h = width * 9 // 16
    whole = Image.new("RGB", (columns * width, -(-len(there) // columns) * h))
    for i, n in enumerate(there):
        small = j.frame(line[n]).resize((width, h), Image.LANCZOS)
        d = ImageDraw.Draw(small)
        d.text((width - 8, 8), f"{n / FPS:.1f} s", fill="black", font_size=16, anchor="ra")
        d.rectangle((0, 0, width - 1, h - 1), outline="#c8c6c0")
        whole.paste(small, (i % columns * width, i // columns * h))
    whole.save(out, quality=88)
    print(out, len(there), "stills")


def join(folder, height, out, crf="16"):
    line, j = story()[1], Joiner(folder, height)
    pipe = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{j.w}x{j.h}", "-r", str(FPS),
                             "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-pix_fmt", "yuv420p", "-c:v", "libx264", "-preset", "slow",
                             "-crf", str(crf), "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", out],
                            stdin=subprocess.PIPE)
    last = data = None
    for item in line:
        if item != last:
            last, data = item, j.frame(item).tobytes()
        pipe.stdin.write(data)
    pipe.stdin.close()
    assert pipe.wait() == 0, "ffmpeg"
    print(out, f"{len(line) / FPS:.1f} s, {len(line)} frames, {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    args = sys.argv[1:]
    P.check()
    pics, line = story()
    check_tiles()
    for m, (_, _, low, high) in room().items():
        view = where_of(m)
        assert view[0] - view[1] / 2 < low and high < view[0] + view[1] / 2, f"{m}: a floating face leaves the picture"
    print(f"ok, all 78 surfaces as in model.py after each of {check()} moves; {len(line) / FPS:.1f} s, {len(pics)} pictures", flush=True)
    if args and args[0] == "draw":
        k = tuple(map(int, args[args.index("--part") + 1].split("/"))) if "--part" in args else (1, 1)
        draw(args[1], int(args[2]), int(args[3]), k, "--stills" in args)
    elif args and args[0] == "sheet":
        sheet(args[1], int(args[2]), args[3])
    elif args and args[0] == "join":
        join(args[1], int(args[2]), args[3], *args[4:5])
