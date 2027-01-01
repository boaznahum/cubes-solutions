"""The clips "corner", "stars" and "elevator" (clips-script.md), in the look of the guide's pictures and of intro.py. Silent.

    python3 clips.py                                      # checks the three clips against model.py, draws nothing
    python3 clips.py CLIP draw FOLDER 1080 64 [--part 1/3] [--stills]     # the pictures of the puzzle (Blender); every clip its own folder
    python3 clips.py CLIP sheet FOLDER 540 OUT.jpg        # stills on one picture, to look at
    python3 clips.py CLIP join FOLDER 1080 OUT.mp4 [CRF]  # the whole clip
    CUBE_GPU=1 python3 clips.py ...                       # with the NVIDIA card

As in the guide, what doesn't matter is grey in "stars" and "elevator"; the piece that travels has a pink outline, its place a cyan one.
Beside each picture NAME.png stands NAME.id.png, which says what piece is where: from it `join` lays on the outlines.
"""
import os
import sys

import numpy as np

import intro as I  # noqa: E402  (it sets the paths)
from intro import AXIS, FPS, G, LETTERS, M, NEAR, P, SECONDS, START, WIDE, corner, play, smooth  # noqa: E402
import real3d_guide as GUIDE  # noqa: E402
from model import ELEVATOR  # noqa: E402

GREY = (158, 156, 150)
OPEN_REST, REST, LAST = 0.6, 0.6, 1.6     # seconds that it stands still: after the corners' half twist, after a move, at the end
ALL = (0.1, 5.6, *G.FRONT)                # the view with all three hidden faces
CLIPS = {                                  # before: moves that lead to the first picture, from the solved puzzle. own: the piece with the
    "corner": dict(moves="R", view=NEAR),                      # pink outline. cube: how it ends
    "stars": dict(moves="R' L R L' y2 R' L R L' y2", view=WIDE, own=("star", (0, 0, -1)), goal=("star", (0, 1, 0)), cube=True, ends=ALL),
    "elevator": dict(before="B' r' B", moves=ELEVATOR, view=I.HIGH, own=("leaf", (-1, -1, 1), (-1, 0, 0)), cube=True, eye=(G.VIEW3["yaw"], G.VIEW3["pitch"])),
}


def keep(clip):
    """The pieces in colour where the others are grey; None: all. What a step has finished keeps its colours (#228), as in the guide."""
    if clip == "corner":
        return None
    out = {q for q in P.OUTLINES if q[0] in ("star", "corner")} | {CLIPS[clip]["own"]}
    return out | leaves_home(after(P.matrices(60), CLIPS[clip]["before"])) if clip == "elevator" else out


def leaves_home(pose):
    """The leaves that lie at their own corner in their right place."""
    out, half = set(), P.matrices(60)
    for q in (q for q in P.OUTLINES if q[0] == "leaf"):
        c = ("corner", q[1])
        a = np.linalg.inv(half[c]) @ half[q]
        if np.allclose(np.linalg.inv(pose[c]) @ pose[q], a, atol=1e-4):
            out.add(q)
    return out


def look_from(clip):
    """How the puzzle is seen in this clip. The elevator: as Step 3 of the guide."""
    I.EYE = CLIPS[clip].get("eye", P.VIEW)
    I.SEEN = I.camera("F", "U", *I.EYE)


def after(pose, letters):
    for m in letters.split():
        pose = I.part_of(pose, m)[0](1)
    return pose


def there(pose, spot):
    """The piece whose middle is at `spot` in this pose."""
    return min(pose, key=lambda q: np.linalg.norm(pose[q] @ P.MIDDLE[q] - spot))


def story(clip):
    """({name: (pose, move or None, True if the pieces that don't matter are grey)}, the line, {cue: its frame}). One item of the line is one
    frame: (look A, look B, share of B, view); a look: (picture, letter, floating faces, move under way, ((what, piece, stays), ...))."""
    c = CLIPS[clip]
    moves, view, grey = c["moves"].split(), c["view"], keep(clip) is not None
    far = G.far_for(moves)
    names = {f for m in moves for f in G.HIDDEN_OF[m[0]]}
    floats = tuple((f, far.get(f, G.PLACE[f][1]), 1.0) for f in I.NORMAL if f in names)
    pics, line, cues = {}, [], {}
    wide, turning = view, floats
    if "ends" in c:                                          # the first and last pictures show all three hidden faces
        view, floats = c["ends"], tuple((f, G.PLACE[f][1], 1.0) for f in I.NORMAL)

    def hold(look, seconds):
        line.extend([(look, look, 0, view)] * round(seconds * FPS))

    def fade(a, b, seconds):
        n = round(seconds * FPS)
        line.extend((a, b, round(smooth(i / n), 4), view) for i in range(1, n + 1))

    def glide(a, b, to):
        """From look a to look b, while the view and the floating faces go where they must be."""
        n = round(0.8 * FPS)
        for i in range(1, n + 1):
            t = smooth(i / n)
            f = I.between(a[2], b[2], t)
            line.append((a[:2] + (f,) + a[3:], b[:2] + (f,) + b[3:], round(t, 4), tuple(x + (y - x) * t for x, y in zip(view, to))))
        return b, to
    half = P.matrices(60)
    pose = after(half, c.get("before", ""))
    own = c.get("own")
    if own:                                                  # where it must go, as a point of the puzzle
        goal = half[own] @ P.MIDDLE[own] if own[0] == "leaf" else np.array(c["goal"][1], float)
    marks = (("pink", own, True),) if own else ()
    n = round(SECONDS["half"] * FPS)
    cues["start"] = 0
    if "before" not in c:
        for i in range(n + 1):
            pics[f"open-{i:03d}"] = P.matrices(60 * smooth(i / n)), None, False
        hold(("open-000", "", floats, None, ()), 1.6)
        cues["half"] = len(line)
        for i in range(1, n + 1):
            hold((f"open-{i:03d}", "", floats, None, ()), 1 / FPS)
        now = (f"open-{n:03d}", "", floats, None, ())
        hold(now, OPEN_REST)
    if grey:
        pics["00-after"] = pose, None, True
        first = ("00-after", "", floats, None, marks)
        if "before" not in c:
            now, view = glide(now, first[:2] + (turning,) + first[3:], wide)
            first, floats = now, turning
        now = first
        hold(now, 0.6)
    if clip == "elevator":
        cues["source"] = len(line)
        now, last = first[:4] + (marks + (("cyan", there(pose, goal), True), ("badges", None, True)),), first
        fade(last, now, 0.4)
        hold(now, 1.6)
    for number, m in enumerate(moves, 1):
        part, n = I.part_of(pose, m)
        go = I.movers(pose, m)
        names = [f"{number:02d}-{m.replace(chr(39), 'i')}-{i:03d}" for i in range(n + 1)]
        for i, name in enumerate(names):
            pics[name] = part(smooth(i / n)), m, grey
        mark = marks
        if own:
            q = there(pose, goal)
            if clip == "elevator":                           # the place rides in the gap of its star: the leaf that sits in it now
                q = there(pose, after(half, "B'" if m == "r" else "")[own] @ P.MIDDLE[own])
            if q != own and (clip != "elevator" or number < 3):
                mark += (("cyan", q, q not in go or m == "B'" or m == "y2"),)
        cues[f"{number}"] = len(line)
        letter = (now[0], m, floats, None, mark)
        fade(now, letter, 0.3)
        ready = (names[0], m, floats, m, mark)
        fade(letter, ready, 0.3)
        hold(ready, 0.7)
        for name in names[1:]:
            hold((name, m, floats, m, mark), 1 / FPS)
        end, pose = (names[-1], m, floats, m, tuple(x for x in mark if x[2])), part(1)
        hold(end, 0.3)
        pics[f"{number:02d}-after"] = pose, None, grey and not (clip == "elevator" and number == len(moves))      # all leaves are home then
        now = (f"{number:02d}-after", m, floats, None, marks)
        fade(end, now, 0.3)
        hold(now, REST)
    cues["end"] = len(line)
    last = now[:1] + ("",) + now[2:]
    fade(now, last, 0.3)
    hold(last, LAST)
    now = last
    if c.get("cube"):
        n = round(SECONDS["half"] * FPS)
        axis = {q: M.cap(m, q) for q, m in pose.items() if q[0] != "star"}
        for i in range(n + 1):
            pics[f"close-{i:03d}"] = {q: P.spin(axis[q], -60 * smooth(i / n)) @ m if q in axis else m for q, m in pose.items()}, None, False
        cues["close"] = len(line)
        if "ends" in c:
            floats = tuple((f, G.PLACE[f][1], 1.0) for f in I.NORMAL)
            now, view = glide(now, ("close-000", "", floats, None, marks), c["ends"])
        else:
            fade(now, ("close-000", "", floats, None, marks), 0.5)
        hold(("close-000", "", floats, None, marks), 0.3)
        for i in range(1, n + 1):
            hold((f"close-{i:03d}", "", floats, None, marks), 1 / FPS)
        cues["closed"] = len(line)
        hold((f"close-{n:03d}", "", floats, None, marks), LAST)
    return pics, line, cues


def check(clip):
    """After every move all 78 surfaces are where model.py has them; the outlined piece ends at its place."""
    c = CLIPS[clip]
    places, pose, done = M.surfaces(P.matrices(60)), P.matrices(60), ""
    home = lambda q, i: (q[1], q[1]) if q[0] == "star" else (q[1], AXIS[P.OUTLINES[q][i][0]]) if q[0] == "corner" else q      # noqa: E731
    for m in (c.get("before", "") + " " + c["moves"]).split():
        pose, done = I.part_of(pose, m)[0](1), (done + " " + m).strip()
        state, now = play(done), M.surfaces(pose)
        assert len(now) == 78 and set(now) == set(places), (clip, done)
        for spot, (q, i) in now.items():
            p, j = places[spot]
            assert state[home(p, j)] == START[home(q, i)], (clip, done)
    if clip == "elevator":                                   # the last picture is the solved cube, the leaf began at the Right corner
        assert play(done) == START and all(np.allclose(pose[q], a, atol=1e-6) for q, a in P.matrices(60).items())
        own = c["own"]
        assert M.cap(after(P.matrices(60), c["before"])[own], own) == corner("URF") and M.cap(pose[own], own) == corner("DLF")
    if clip == "stars":
        stars = {f: next(q for q in pose if q[0] == "star" and np.allclose(pose[q] @ q[1], AXIS[f])) for f in "UDFBLR"}
        assert {f: next(k for k in AXIS if AXIS[k] == q[1]) for f, q in stars.items()} == {"U": "B", "F": "U", "B": "F", "L": "L", "R": "R", "D": "D"}
    if clip == "corner":
        stars = {f: next(k for q in pose if q[0] == "star" for k in AXIS if np.allclose(pose[q] @ q[1], AXIS[f]) and AXIS[k] == q[1]) for f in "UFR"}
        assert stars == {"U": "F", "R": "U", "F": "R"}


class Joiner(I.Joiner):
    def __init__(self, clip, folder, height):
        self.clip, self.keep = clip, keep(clip)
        self.lines = story(clip)
        pics = self.lines[0]                                 # while the corners twist half a click, the floating faces stay as they are: flat
        flat = {"open": P.matrices(60), "clos": pics["close-000"][0] if "close-000" in pics else None}
        super().__init__(folder, height, {k: (flat.get(k[:4], v[0]), v[1]) for k, v in pics.items()})
        self.marks = ()

    def colour(self, name, q, colour, goes):
        if self.lines[0][name][2]:
            return colour if q in self.keep else GREY
        return colour if self.keep is not None else super().colour(name, q, colour, goes)

    def seen(self, name, marks):
        """[(ink, rim, piece, how much of it is seen)]: a place that doesn't go with the move loses its outline when the turn begins."""
        i = int(name.rsplit("-", 1)[1]) if name[:2].isdigit() and name[-1].isdigit() else 0
        return [(G.CYAN if what == "cyan" else G.PINK, G.RIM_DARK if what == "cyan" else (255, 255, 255), q, 1 if stays else max(0, 1 - i / I.QUICK))
                for what, q, stays in sorted(marks, key=lambda m: m[0]) if q]

    def rims(self, d, parts, line):
        for ink, rim, q, share in self.marks:
            for colour, shape, _, piece in parts:
                if piece == q and share > 0.5:
                    for w, c in ((4, rim), (2, ink)):
                        d.line(shape + shape[:2], fill=c, width=line * w, joint="curve")

    def puzzle(self, name):
        from PIL import Image
        im = super().puzzle(name)
        if not self.marks:
            return im
        ident = np.array(Image.open(os.path.join(self.folder, name + ".id.png")).convert("RGBA"))
        ident = np.where(ident[..., 3] > 127, ident[..., 0], 0).astype(int)
        clear, k = (ident != GUIDE.BODY) & (ident != GUIDE.EDGE), im.width / I.ROOM
        for ink, rim, q, share in self.marks:
            sides = [i + 1 for i, (p, _) in enumerate(GUIDE.SIDES) if p == q]
            mask = GUIDE.biggest_part(np.isin(ident, sides) if q[0] == "star" else ident == max(sides, key=lambda i: int((ident == i).sum())))
            if share <= 0 or mask.sum() < (0.05 if q[0] == "star" else 0.004) * k * k:      # not the slivers that are seen through a gap
                continue
            for w, c in ((0.056, rim), (0.040, ink)):
                line = GUIDE.grown(mask, max(1, round(w * k))) & ~mask & clear
                im.paste(Image.new("RGBA", im.size, c + (255,)), (0, 0), Image.fromarray((line * round(255 * share)).astype("uint8")))
        return im

    @staticmethod
    def word(d, x, y, text, unit, shown=255):
        """The name of a face, larger than in the long films: a clip is looked at on a phone."""
        d.text((x, y), text, fill=(110, 109, 104, shown), font=G.bold(0.27 * unit), anchor="mm")

    def look(self, look, view):
        from PIL import ImageDraw, ImageFont
        name, m, floats, move, marks = look
        self.marks = self.seen(name, marks)
        im = super().look((name, m, floats, move), view)
        if any(what == "badges" for what, *_ in marks):      # which corner is which
            d, r = ImageDraw.Draw(im), 0.2 * self.h / view[1]
            for c, text in G.STEP3:
                x, y = self.xy(0.98 * np.array(corner(c)), view, cam=I.SEEN)
                d.ellipse((x - r, y - r, x + r, y + r), fill="white", outline=G.MARK, width=max(2, round(r / 8)))
                d.text((x, y), text, fill=(22, 22, 20), font=ImageFont.truetype(I.MONO, round(r * 1.35)), anchor="mm")
        return im


def draw(clip, folder, height, samples, part=(1, 1), stills=False):
    import arrows3d as A
    P.build()
    px = round(height * I.ROOM / NEAR[1] / 2) * 2
    gpu = os.environ.get("CUBE_GPU") == "1"
    GUIDE.GPU = gpu
    os.makedirs(folder, exist_ok=True)
    pics, line, _ = story(clip)
    names = sorted({look[0] for i in still_frames(line) for look in line[i][:2]}) if stills else sorted(pics)
    grey = [q for q in P.OUTLINES if q not in (keep(clip) or P.OUTLINES)]
    last = None
    for i, name in enumerate(names):
        path = os.path.abspath(os.path.join(folder, name))
        if i % part[1] != part[0] - 1 or os.path.exists(path + ".png") and os.path.exists(path + ".id.png"):
            continue
        pose, m, plain = pics[name]
        key = (name.rsplit("-", 1)[0] if m else None, plain)
        if key != last:
            A.clear()
            go = I.movers(pics[key[0] + "-000"][0], m) if m else pose
            if m:
                c, way, wide = G.arrow_of(m)
                A.put((0, 1.3, 0) if c == "y" else corner(c), way, A.TWIST if wide == "twist" else A.WHOLE if c == "y" else A.TURN, I.SEEN[2], G.INK)
            P.paint(START, grey if plain else (), [q for q in pose if q not in go] if clip == "corner" else ())
            last = key
        M.show(pose)
        view = dict(yaw=I.EYE[0], pitch=I.EYE[1], px=px, scale=I.ROOM)
        P.render(path + ".png", samples=samples, gpu=gpu, **view)
        GUIDE.numbers(path + ".id.png", **view)
        print(f"{name}, {i + 1} of {len(names)}", flush=True)


def still_frames(line):
    """The frames to look at: every rest, and of each move the turn in quarters."""
    out, seen = [0], set()
    for i, (a, b, share, view) in enumerate(line):
        number = a[0].split("-")[-1]
        if a == b and a not in seen and (number in ("012", "024", "036") and a[3] or i and line[i - 1][1] == a and line[i - 1][0] != a or i + 1 == len(line)):
            out.append(i)
            seen.add(a)
    return sorted(set(out) | {len(line) - 1})


if __name__ == "__main__":
    args = sys.argv[1:]
    P.check()
    for name in CLIPS:
        check(name)
        pics, line, cues = story(name)
        print(f"{name}: ok, all 78 surfaces as in model.py after each move; {len(line) / FPS:.1f} s, {len(pics)} pictures; " +
              ", ".join(f"{k} {f / FPS:.1f}" for k, f in cues.items()), flush=True)
    if args:
        clip, what, folder, height = args[0], args[1], args[2], int(args[3])
        look_from(clip)
        I.story, I.still_frames = (lambda: story(clip)[:2]), still_frames      # sheet() and join() of intro.py, with this clip
        I.Joiner, base = (lambda folder, height: Joiner(clip, folder, height)), I.Joiner
        if what == "draw":
            k = tuple(map(int, args[args.index("--part") + 1].split("/"))) if "--part" in args else (1, 1)
            draw(clip, folder, height, int(args[4]), k, "--stills" in args)
        elif what == "sheet":
            I.sheet(folder, height, args[4])
        elif what == "join":
            I.join(folder, height, args[4], *args[5:6])
