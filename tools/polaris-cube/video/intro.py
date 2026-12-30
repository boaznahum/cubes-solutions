"""The clip "How we write the moves": every move of the guide's list, one after the other, with its letter. No voice, no subtitles.

    python3 intro.py                                      # checks the clip against the guide's model.py, draws nothing
    python3 intro.py draw FOLDER 1080 64                  # the pictures of the puzzle: folder, height of the video, samples (Blender)
    python3 intro.py draw FOLDER 1080 64 --part 1/3       # only every third picture, to share the work between programs
    python3 intro.py draw FOLDER 540 16 --stills          # only the pictures that --sheet needs
    python3 intro.py sheet FOLDER 540 OUT.jpg             # stills of the video on one picture, to look at
    python3 intro.py join FOLDER 1080 OUT.mp4 [CRF]       # the whole video (Pillow, ffmpeg)
    CUBE_GPU=1 python3 intro.py draw ...                  # with the NVIDIA card

It speaks the language of the guide's pictures (figures.py, move_pictures): point of view D, the arrow of the move, full colour
moves and pale stays, the hidden faces float beside the puzzle where they matter. Blender draws only the puzzle and its arrow, on
nothing; the floating faces, the letter, the words and the logo are laid on it by `join`. So a change of those draws nothing anew.
A picture that is in FOLDER already is not drawn again: take a new folder after a change of the model.

The moves stand in MOVES. Each begins where the one before ended: R' takes R back, and y, y2, y is once round.
"""
import functools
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
MOVES = "R R' L L' B B' l l' d d' y y2 y".split()
SECONDS = {"turn": 1.6, "y": 1.9, "y2": 2.8, "half": 1.6}
HIGH = 5.9                                 # what the video shows from top to bottom, in half edges of the puzzle
ROOM = 6.4                                 # the same of a picture of Blender, which is square
UP, DOWN = 0.70, -0.98                     # the middle of the video over the middle of the puzzle: for all moves, and for d, whose
#                                            bottom face floats below the puzzle
MONO = os.path.join(HERE, "..", "..", "fonts", "DejaVuSansMono-Bold.ttf")      # its small l has a tail: not a bar, not a capital I
BACK = (0xF4, 0xF3, 0xF0)
CAM = camera("F", "U", *P.VIEW)
smooth = M.smooth


def where_of(m):
    return DOWN if m and m[0] == "d" else UP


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
    One item of the line is one frame: (A, B, share of B, middle). A and B are looks: (name of the picture, the letter, the state of
    the floating faces as letters, or None for no faces, are they pale?)."""
    pics, line = {}, []

    def hold(look, seconds, mid):
        line.extend([(look, look, 0, mid)] * round(seconds * FPS))

    def fade(a, b, seconds, mid):
        n = round(seconds * FPS)
        line.extend((a, b, smooth(i / n), mid) for i in range(1, n + 1))
    n = round(SECONDS["half"] * FPS)
    for i in range(n + 1):
        pics[f"half-{i:03d}"] = P.matrices(60 * smooth(i / n)), None
    opening = [(f"half-{i:03d}", "", None, False) for i in range(n + 1)]
    hold(opening[0], 1.0, UP)
    for look in opening[1:]:
        hold(look, 1 / FPS, UP)
    pose, now, mid, done = P.matrices(60), opening[-1], UP, []
    hold(now, 0.6, mid)
    for number, m in enumerate(MOVES, 1):
        full = now[0]
        before, after = " ".join(done), " ".join(done + [m])
        start = (full, m, before, False)
        if where_of(m) != mid:                               # the picture glides to where the next move has room, without floating faces
            bare, k = (full, m, None, False), round(0.7 * FPS)
            fade(now, bare, 0.3, mid)
            line.extend((bare, bare, 0, mid + (where_of(m) - mid) * smooth(i / k)) for i in range(1, k + 1))
            now, mid = bare, where_of(m)
        fade(now, start, 0.3, mid)
        part, n = part_of(pose, m)
        names = [f"{number:02d}-{m.replace(chr(39), 'i')}-{i:03d}" for i in range(n + 1)]
        for i, name in enumerate(names):
            pics[name] = part(smooth(i / n)), m
        ready = (names[0], m, before, True)
        fade(start, ready, 0.3, mid)
        hold(ready, 0.9, mid)
        for i in range(1, n + 1):                            # the floating faces go while it moves, and come back with the new colours
            t = i / n
            state, share = (before, 1 - t / 0.22) if t < 0.5 else (after, (t - 0.78) / 0.22)
            share = min(max(share, 0), 1)
            line.append(((names[i], m, None, True), (names[i], m, state, True), share, mid))
        pose = part(1)
        end = (names[-1], m, after, True)
        hold(end, 0.35, mid)
        same = next((k for k, (p, a) in pics.items() if a is None and all(np.allclose(p[q], pose[q], atol=1e-6) for q in pose)), None)
        if not same:
            same = f"{number:02d}-after"
            pics[same] = pose, None
        now = (same, m, after, False)
        fade(end, now, 0.3, mid)
        hold(now, 0.6, mid)
        done.append(m)
    # the solved puzzle again, also as whole(play()) sees it: back to the cube
    last = opening[-1]
    assert now[0] == last[0], "the clip doesn't end where it began"
    fade(now, last, 0.3, mid)
    for look in opening[::-1][1:]:
        hold(look, 1 / FPS, mid)
    hold(opening[0], 1.2, mid)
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
    px = round(height * ROOM / HIGH / 2) * 2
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


class Joiner:
    """Puts one frame of the video together. The drawings of Blender are read from `folder`; the video is `height` high."""
    def __init__(self, folder, height):
        self.folder, self.h, self.w = folder, height, round(height * 16 / 9 / 2) * 2
        self.unit = height / HIGH
        self.layer = functools.lru_cache(64)(self.layer)
        self.look = functools.lru_cache(8)(self.look)
        self.foot = functools.lru_cache(4)(self.foot)

    def xy(self, v, mid, q=1):
        x, y, _ = CAM @ np.asarray(v, float)
        return (self.w / 2 + x * self.unit) * q, (self.h / 2 - (y - mid) * self.unit) * q

    def puzzle(self, name):
        from PIL import Image
        return Image.open(os.path.join(self.folder, name + ".png")).convert("RGBA")

    def foot(self, mid):
        """Where the word "front" stands: under the puzzle at rest, the same place in the whole video (as figures.under_front)."""
        im = self.puzzle("half-048")
        x = (CAM @ np.array([0, -1, 1.0]))[0] + 0.2
        k = im.width / ROOM
        col = im.getchannel("A").point(lambda v: 255 * (v > 128)).crop((int(im.width / 2 + x * k) - 20, 0, int(im.width / 2 + x * k) + 20, im.height))
        low = col.getbbox()[3] / k - ROOM / 2
        return self.w / 2 + x * self.unit, self.h / 2 + (low + mid + 0.27) * self.unit

    def layer(self, m, state, pale, mid):
        """The floating faces of the move m, their names, and "front", on nothing."""
        from PIL import Image, ImageDraw
        q = 2
        big = Image.new("RGBA", (self.w * q, self.h * q), (0, 0, 0, 0))
        d, spots = ImageDraw.Draw(big), {}
        normal = {"back": (0, 0, -1), "right": (1, 0, 0), "bottom": (0, -1, 0)}
        for name in G.HIDDEN_OF[m[0]] if state is not None else ():
            n, far = normal[name], G.far_for([m]).get(name, G.FAR[name])
            G.flat_face(d, lambda p: self.xy(p, mid, q), play(state), n, far, self.unit * q, **(G.what_moves(m) if pale else {}))
            spots[name] = self.xy([far * v for v in n], mid, q)
        for name, (x, y) in spots.items():
            (dx, dy), anchor = G.SHADOW[name][1:]
            d.text((x + dx * self.unit * q, y + (0.12 - dy) * self.unit * q), name, fill=(140, 139, 134, 255), font=G.bold(0.19 * self.unit * q), anchor=anchor)
        return big.resize((self.w, self.h), Image.LANCZOS)

    def look(self, look, mid):
        from PIL import Image, ImageDraw, ImageFont
        name, m, state, pale = look
        im = Image.new("RGBA", (self.w, self.h), BACK + (255,))
        if m and state is not None:
            im.alpha_composite(self.layer(m, state, pale, mid))
        p, size = self.puzzle(name), round(ROOM * self.unit)
        if p.width != size:
            p = p.resize((size, size), Image.LANCZOS)
        x, y = self.xy((0, 0, 0), mid)
        over = Image.new("RGBA", im.size, (0, 0, 0, 0))
        over.paste(p, (round(x - size / 2), round(y - size / 2)))
        im.alpha_composite(over)
        d = ImageDraw.Draw(im)
        d.text(self.foot(mid), "front", fill=(140, 139, 134), font=G.bold(0.19 * self.unit), anchor="mm")
        if m:                                                # the letter: always at the same place, in the purple of the arrow
            d.text((self.w * 0.13, self.h * 0.60), m, fill=G.INK, font=ImageFont.truetype(MONO, round(self.h * 0.21)), anchor="mm")
        return im.convert("RGB")

    def frame(self, item):
        import contact
        import logo_on
        from PIL import Image, ImageDraw
        a, b, share, mid = item
        mid = round(mid * self.unit) / self.unit
        im = self.look(b, mid) if share >= 1 else self.look(a, mid)
        im = im.copy() if a == b or share in (0, 1) else Image.blend(im, self.look(b, mid), share)
        k = self.h / 720
        logo_on.put(im, *(round(v * k) for v in logo_on.ON_VIDEO))
        contact.on_video(ImageDraw.Draw(im), 1280, 720, k, lambda s: G.bold(s * k))
        return im


def still_frames(line):
    """The frames to look at: the cube, and of every move the start, the ready arrow, the turn in thirds and the end."""
    out, seen = [0], None
    at = {}
    for i, (a, b, share, mid) in enumerate(line):
        if a[3] and a == b:
            at.setdefault(a[0], i)
        if a[3] and a[0] not in at and a != b and a[0].split("-")[-1] in ("016", "032"):
            at[a[0]] = i
        if not a[3] and a[2] is not None and a == b and a[1] and a != seen:
            at.setdefault((a[0], a[1], i), i)
            seen = a
    return sorted({*out, *at.values(), len(line) - 1})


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
    print(f"ok, all 78 surfaces as in model.py after each of {check()} moves; {len(line) / FPS:.1f} s, {len(pics)} pictures", flush=True)
    if args and args[0] == "draw":
        k = tuple(map(int, args[args.index("--part") + 1].split("/"))) if "--part" in args else (1, 1)
        draw(args[1], int(args[2]), int(args[3]), k, "--stills" in args)
    elif args and args[0] == "sheet":
        sheet(args[1], int(args[2]), args[3])
    elif args and args[0] == "join":
        join(args[1], int(args[2]), args[3], *args[4:5])
