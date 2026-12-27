"""A clip of any sequence of moves on the realistic Polaris: a list of turns, twists and whole-cube turns.

    python3 moves.py                                   # checks every clip below against the guide's model.py, draws nothing
    python3 moves.py stars FRAMES_DIR 480 8            # draws the pictures: clip, folder, width, samples
    python3 moves.py stars FRAMES_DIR 480 8 --part 1/3 # only every third picture, to share the work between programs
    python3 moves.py corner FOLDER 960 32 --stills     # only a few pictures: the start, middle and end of each step, a turn in thirds
    python3 moves.py corner FOLDER --sheet OUT.jpg     # the drawn stills on one picture, with the texts
    python3 moves.py stars FRAMES_DIR --join OUT.mp4   # puts the drawn pictures together, with the texts (Pillow, ffmpeg)
    CUBE_GPU=1 python3 moves.py ...                    # with the NVIDIA card

The puzzle, its colours and light are ../real3d.py's, the camera is clip.py's. A clip is a list in CLIPS. Its steps:
    ("rest", seconds)
    ("all", degrees, text)           all 8 corners twist, anticlockwise seen from outside
    ("turn", "URF'", text)           a turn as in model.py; the letters count in the hold at that moment
    ("twist", "ulb'", text)          one corner alone, one click, as in model.py
    ("cube", degrees, text)          the whole cube round its upright axis, anticlockwise seen from above
    ("tour",)                        the whole cube once round, tilted on the way, so that all 6 faces are seen
Every piece keeps its own matrix. What moves is found from where the pieces are at that moment, not from model.py; at
every rest check() reads the place and colour of all 78 coloured surfaces from the matrices and compares them with
model.py's run() of the moves so far. A picture that is in FRAMES_DIR already is not drawn again.
"""
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import real3d as P  # noqa: E402
from model import AXIS, CORNERS, FACE, MOVES, START, corner, run  # noqa: E402
from render import camera  # noqa: E402

FPS = 30
SECONDS = {"all": 1.6, "turn": 1.6, "twist": 1.4, "cube": 2.5, "tour": 8.5}
PAUSE = 0.6                                # the rest after a step

FOUR = [("turn", m, MOVES[m][0]) for m in ("URF'", "ULF", "URF", "ULF'")]
OPEN = [("rest", 1.0), ("all", 60, "Twist all 8 corners half a click, anticlockwise")]
CLOSE = [("all", -60, "Twist the corners back, clockwise"), ("rest", 0.4)]
CLIPS = {                                  # name: (the camera's yaw and pitch, steps)
    "corner": ((20, 22), [("rest", 0.8), ("all", 60, ""), ("turn", "URF'", ""), ("all", -60, ""), ("rest", 0.6)]),
    "stars": ((20, 22), OPEN + FOUR + [("cube", 180, "Turn the whole cube half way round")] + FOUR + CLOSE + [("tour",), ("rest", 1.0)]),
    # the guide's hold, as in its s3-elevator.webp: the star L in front, 35 degrees from the right. Yaw counts from F, so 35 - 90
    "elevator": ((-55, 28), OPEN + [("turn", "URF", "Up"), ("twist", "ulb'", "Twist the source corner, one click anticlockwise"),
                                    ("turn", "URF'", "Down")] + CLOSE + [("tour",), ("rest", 1.0)]),
}


def smooth(t):
    return t * t * t * (t * (6 * t - 15) + 10)


def cap(m, q):
    """The corner in whose cap this corner piece or leaf now is."""
    return max(CORNERS, key=lambda p: float(np.dot(m @ P.MIDDLE[q], p)))


def movers(pose, name):
    """The pieces on corner `name`'s side of its cut; stops if a piece stands in the cut."""
    out = []
    for q, m in pose.items():
        d = [float(np.dot(m @ v, corner(name))) for _, pts in P.OUTLINES[q] for v in pts]
        assert min(d) > -1e-6 or max(d) < 1e-6, f"{q} stands in the cut of {name}"
        if max(d) > 1e-6:
            out.append(q)
    return out


def tour(t, right):
    """The whole cube's matrix in the tour, t from 0 to 1. right: the direction to the right in the picture."""
    s = smooth(min(max((t - 0.42) / 0.26, 0), 1)) - smooth(min(max((t - 0.74) / 0.26, 0), 1))
    ease = t * t * (3 - 2 * t)
    return P.spin(right, -58 * s) @ P.spin((0, 1, 0), -360 * ease)


def play(clip):
    """Yields (what, value) for a clip: ("frame", (pose, text)) for each picture of the video, and at each rest
    ("rest", (the moves so far in the letters of the first hold, the whole cube's matrix, True if the corners are half
    twisted, pose)). pose = {piece: 3 x 3 matrix}."""
    view, steps = CLIPS[clip]
    right = camera(yaw=view[0], pitch=view[1])[0]
    pose = {q: np.eye(3) for q in P.OUTLINES}
    whole, open_, done = np.eye(3), False, []
    yield "rest", ("", whole, open_, pose)
    for step in steps:
        kind = step[0]
        if kind == "rest":
            for _ in range(round(step[1] * FPS)):
                yield "frame", (pose, "")
            continue
        text = step[2] if len(step) > 2 else ""
        if kind == "all":
            axis = {q: cap(m, q) for q, m in pose.items() if q[0] != "star"}
            part = lambda t: {q: P.spin(axis[q], step[1] * t) if q in axis else np.eye(3) for q in pose}  # noqa: E731
        elif kind in ("turn", "twist"):
            assert open_, "nothing turns in the cube shape"
            k = corner(step[1].rstrip("'"))
            moving = movers(pose, step[1].rstrip("'")) if kind == "turn" else [q for q, m in pose.items() if q[0] != "star" and cap(m, q) == k]
            assert len(moving) == (19 if kind == "turn" else 4), len(moving)
            deg = 120 if step[1].endswith("'") else -120
            part = lambda t: {q: P.spin(k, deg * t) if q in moving else np.eye(3) for q in pose}  # noqa: E731
        elif kind == "cube":
            part = lambda t: dict.fromkeys(pose, P.spin((0, 1, 0), step[1] * t))  # noqa: E731
        else:
            part = lambda t: dict.fromkeys(pose, tour(t, right))  # noqa: E731
        n = round(SECONDS[kind] * FPS)
        for i in range(1, n + 1):
            now = part(i / n if kind == "tour" else smooth(i / n))
            frame = {q: now[q] @ m for q, m in pose.items()}
            yield "frame", (frame, text)
        pose = frame
        if kind == "all":
            open_ = step[1] > 0
        if kind == "cube":
            whole = part(1)[("star", (0, 1, 0))] @ whole
        if kind in ("turn", "twist"):      # its name in the first hold
            k = tuple(int(round(x)) for x in whole.T @ np.array(k, float))
            name = P.cname(k)
            done.append((name if kind == "turn" else name.lower()) + "'" * step[1].endswith("'"))
        yield "rest", (" ".join(done), whole, open_, pose)
        for _ in range(round(PAUSE * FPS) if kind != "tour" else 0):
            yield "frame", (pose, text)


def rests(clip):
    """[(moves so far, the whole cube's matrix, half twisted?, {piece: matrix})] at each rest. `moves` is a string for
    model.py's run(), in the letters of the first hold. A matrix takes a point of the solved cube shape (right, up,
    front; half edge 1) to where it is now."""
    return [value for what, value in play(clip) if what == "rest"]


def surfaces(pose, back=np.eye(3)):
    """{(middle of a coloured surface, the way it looks), rounded: (piece, number of its surface)}"""
    out = {}
    for q, faces in P.OUTLINES.items():
        for i, (letter, pts) in enumerate(faces):
            m = back @ pose[q]
            out[tuple(np.round(np.r_[m @ np.mean(pts, axis=0), m @ AXIS[letter]], 4) + 0.0)] = q, i
    return out


def check(clip):
    """At every rest all 78 surfaces must be where model.py has them, with the right colour. Returns the number of rests."""
    places = {o: surfaces(P.matrices(60 if o else 0)) for o in (False, True)}
    letter = lambda piece, i: {"star": lambda n: n, "corner": lambda n: n.split(".")[1],  # noqa: E731
                               "leaf": lambda n: (n.split(".")[1], next_face(n))[i]}[piece.split()[0]](piece.split()[1])
    next_face = lambda n: FACE[P.rot(corner(n.split(".")[0]), AXIS[n.split(".")[1]])]  # noqa: E731
    all_rests = rests(clip)
    for moves, whole, open_, pose in all_rests:
        state, now = run(moves), surfaces(pose, whole.T)
        assert len(now) == 78 and set(now) == set(places[open_]), f"{clip}, after {moves!r}: a surface is in no place"
        for where, (q, i) in now.items():
            p, j = places[open_][where]                        # the place, named by the piece that is there in the solved cube
            place = (p[1], p[1]) if p[0] == "star" else (p[1], AXIS[P.OUTLINES[p][j][0]]) if p[0] == "corner" else p
            home = (q[1], q[1]) if q[0] == "star" else (q[1], AXIS[P.OUTLINES[q][i][0]]) if q[0] == "corner" else q
            assert state[place] == START[home], (clip, moves, place)
            assert letter(state[place], j) == P.OUTLINES[q][i][0], (clip, moves, place, "colour")
    return len(all_rests)


def frames(clip):
    """([(number of the picture, text)] for each frame of the video, [pose] for each different picture)"""
    line, poses = [], []
    for what, value in play(clip):
        if what == "frame":
            if not poses or value[0] is not poses[-1]:
                poses.append(value[0])
            line.append((len(poses) - 1, value[1]))
    return line, poses


def show(pose):
    from mathutils import Matrix
    to = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)
    for q, m in pose.items():
        P.build.pieces[q].matrix_world = Matrix((to @ m @ to.T).tolist()).to_4x4()
        for ch in P.build.pieces[q].children:                  # as real3d.py's pose(): the dark bands of a hairline
            if ch.get("dark"):                                 # are hidden when the leaf and its corner have parted
                a, b = pose[("corner", q[1])], pose[("leaf", q[1], AXIS[ch["leaf"]])]
                ch.hide_render = bool(np.trace(a.T @ b) < 1 + 2 * np.cos(np.radians(1.5)))


def draw(clip, folder, width, samples, part=(1, 1), stills=False):
    import bpy
    import clip as C
    C.VIEW = CLIPS[clip][0]
    if any(step[0] in ("cube", "tour") for step in CLIPS[clip][1]):
        C.SHIFT = 0                        # the whole cube turns too: the same room on all sides
    C.scene(width, samples)
    os.makedirs(folder, exist_ok=True)
    poses = frames(clip)[1]
    if stills:
        want, at = {0}, 0
        for step in CLIPS[clip][1]:
            if step[0] != "rest":
                n = round(SECONDS[step[0]] * FPS)
                want |= {at + n // 2, at + n} | ({at + n // 3, at + n - n // 3} if step[0] in ("turn", "tour") else set())
                at += n
        assert at + 1 == len(poses)
    for i, pose in enumerate(poses):
        if stills and i not in want:
            continue
        path = os.path.abspath(os.path.join(folder, f"{i:04d}.png"))
        if i % part[1] == part[0] - 1 and not os.path.exists(path):
            show(pose)
            bpy.context.scene.render.filepath = path
            bpy.ops.render.render(write_still=True)
            print(f"picture {i + 1} of {len(poses)}", flush=True)


def picture(folder, number, text):
    """A drawn picture as it is in the video: on the background, with its text."""
    from PIL import Image, ImageDraw, ImageFont
    puzzle = Image.open(os.path.join(folder, f"{number:04d}.png"))
    w, h = puzzle.size
    image = Image.new("RGB", (w, h), "#F4F3F0")
    image.paste(puzzle, (0, 0), puzzle)
    if text:
        ImageDraw.Draw(image).text((h * 0.05, h * 0.95), text, font=ImageFont.load_default(h / 27), fill="#2b2b2b", anchor="ls")
    return image


def sheet(clip, folder, out, columns=5, width=640):
    """All drawn stills of a clip on one picture, with their numbers and the texts of the video."""
    from PIL import Image, ImageDraw
    texts = {}
    for number, text in frames(clip)[0]:
        texts[number] = texts.get(number) or text
    there = [n for n in texts if os.path.exists(os.path.join(folder, f"{n:04d}.png"))]
    height = width * 9 // 16
    whole = Image.new("RGB", (columns * width, -(-len(there) // columns) * height))
    for i, n in enumerate(there):
        small = picture(folder, n, texts[n]).resize((width, height), Image.LANCZOS)
        ImageDraw.Draw(small).text((8, 8), str(n), fill="black", font_size=20)
        ImageDraw.Draw(small).rectangle((0, 0, width - 1, height - 1), outline="#c8c6c0")
        whole.paste(small, (i % columns * width, i // columns * height))
    whole.save(out, quality=88)
    print(out, len(there), "stills")


def join(clip, folder, out):
    from PIL import Image
    line = frames(clip)[0]
    first = Image.open(os.path.join(folder, "0000.png"))
    w, h = first.size
    pipe = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS),
                             "-i", "-", "-pix_fmt", "yuv420p", "-c:v", "libx264", "-crf", "15", "-movflags", "+faststart", out],
                            stdin=subprocess.PIPE)
    last = data = None
    for number, text in line:
        if (number, text) != last:
            last, data = (number, text), picture(folder, number, text).tobytes()
        pipe.stdin.write(data)
    pipe.stdin.close()
    assert pipe.wait() == 0, "ffmpeg"
    print(out, f"{len(line) / FPS:.1f} s")


if __name__ == "__main__":
    args = sys.argv[1:]
    P.check()
    for name in CLIPS if not args else args[:1]:
        line, poses = frames(name)
        print(f"{name}: ok, all 78 surfaces as in model.py at {check(name)} rests; {len(line) / FPS:.1f} s, {len(poses)} pictures", flush=True)
    if "--sheet" in args:
        sheet(args[0], args[1], args[3])
    elif "--join" in args:
        join(args[0], args[1], args[3])
    elif args:
        k = tuple(map(int, args[args.index("--part") + 1].split("/"))) if "--part" in args else (1, 1)
        draw(args[0], args[1], int(args[2]), int(args[3]), k, "--stills" in args)
