"""Makes a video of the bandaged 3x3 with 2x1 tiles from a small script file (commands: README.md).

    python3 make.py part1-story.txt --check       # checks the moves and guesses the length; nothing is spoken
    python3 make.py part1-story.txt               # the drawn cube, quick, to judge the story: part1-story.mp4
    ... --silent                                  # no voice, but each sentence stays as long as it will need: to judge the story
    python3 make.py part1-story.txt --old-sound --real CUBES_DIR [--half]      # the realistic cube (first realistic.py): part1-story-real.mp4
    python3 make.py part1-story.txt --sound       # only the voice, into sound/
    ... --old-sound                               # the voice as saved in sound/ (a computer without the voice)

Needs Pillow and ffmpeg, and for the voice what ../../beginner-3x3/video/voice.py needs. The puzzle is all in cube.py.
The commands, the timing and the way to write the film are those of tools/2x2/video/make.py.
"""
import collections
import functools
import json
import math
import multiprocessing
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SHARED = os.path.join(HERE, "..", "..", "beginner-3x3", "video")       # the voice and the letters are the 3x3's
sys.path.insert(0, HERE)
sys.path += [SHARED, os.path.join(HERE, "..", "..")]
import contact  # noqa: E402
import cube as C  # noqa: E402
import logo_on  # noqa: E402

W, H, FPS, SS = 1280, 720, 30, 2          # SS: drawn this much bigger, then shrunk (smooth edges)
OW, OH = 1920, 1080                       # the size of the video
MUTED, HOT = "#4a4944", "#1f62c8"
ONE = (W / 2, 325, 70)                    # one cube alone: its middle and size
LEFT, RIGHT = (345, 325, 66), (935, 325, 66)      # split in two: the cube, and its copy that becomes the goal
BESIDE, SMALL = (545, 325, 70), (1080, 250, 37)   # the goal shrunk, the cube beside it
WORDS = ("title", "card", "text", "moves", "at")


@functools.lru_cache(None)
def font(size, bold=False):
    return ImageFont.truetype(os.path.join(SHARED, "fonts", "Inter-Bold.otf" if bold else "Inter-Regular.otf"), size * SS)


@functools.lru_cache(2)
def background(w, h):
    """A plain blue-grey, lighter towards the reader, dark enough for the white tiles to show (as in the 3x3's and 2x2's videos)."""
    im = Image.new("RGB", (1, h))
    for y in range(h):
        im.putpixel((0, y), tuple(round(a + (b - a) * y / h) for a, b in zip((150, 156, 166), (200, 204, 210))))
    return im.resize((w, h))


@functools.lru_cache(16)
def shade(px):
    m = Image.new("L", (px, px // 3), 0)
    ImageDraw.Draw(m).ellipse((px * 0.14, px * 0.07, px * 0.86, px * 0.26), fill=95)
    return m.filter(ImageFilter.GaussianBlur(px * 0.03))


def shadow(im, ox, oy, s, faces, far):
    """The shadow on the table; it fades away while the bottom face comes out, for that face floats where the table would be."""
    dark = max(0.0, 1 - far / 2.4) if "bottom" in faces else 1.0
    if dark:
        px = round(6.6 * s)
        m = shade(px).point(lambda a: round(a * dark))
        im.paste((70, 68, 64), (round(ox - px / 2), round(oy + 0.42 * px - m.height / 2)), m)


def spot(base, faces):
    """Where a cube goes that has these shadow faces: a little smaller, and moved to make room for them."""
    if not faces:
        return base
    left, right, up, down = C.reach(faces, 1)
    small = base == SMALL                  # the goal beside the cube: half as large, in the upper corner
    s = min(base[2], 54, (240 if small else 490) / (up + down))
    return base[0] + (left - right) / 2 * s, (112 if small else 97) + up * s, s


class Real:
    """Where the realistic pictures are (--real), and whether turns have only 15 pictures a second (--half)."""
    folder, half = None, "--half" in sys.argv


def cube_key(state, colour, move=None, part=0.0, pink=(), faces=(), far=0.0):
    """All that the picture of a realistic cube depends on (the hidden tiles too: they stand out a little at its edge)."""
    going = bool(move) and 0 < part < 1
    if move and part >= 1:
        state = C.run(move, state)
    tiles = tuple((t[0] if t[3] in colour else "grey", t[1], t[2], t[3] in pink or t in pink) for t in state)
    return tiles, move if going else None, round(part, 4) if going else 0, None, (tuple(faces), round(far, 3) if faces else 0)


def far_of(faces, far, move, part):
    """How far out the shadow faces float: in a turn of the whole cube they come nearer, or they would cross the title. In steps, so that
    the realistic cube needs fewer pictures."""
    if move and 0 < part < 1 and move[0] in C.WHOLE:
        far *= 1 - 0.55 * math.sin(math.pi * part)
    return round(20 * far / C.FAR) * C.FAR / 20 if faces else far


def case_keys(part):
    return [cube_key(C.run(back(q)), C.blocks("step1"), pink=C.blocks("single corner")) for q in C.M.PARTS[part]]


def draw_cube(im, d, state, colour, move=None, part=0.0, new=frozenset(), place=ONE, label="", faces=(), far=C.FAR, go=None):
    """go: (blocks, the cube after the moves): a cyan outline round their new places, and an arrow to each. Or (the block at the goal,
    the cube, {block: number}): no arrows, but a number on each of these blocks, as in the guide's pictures times-1 to times-5."""
    ox, oy, s = (v * SS for v in place)
    shadow(im, ox, oy, s, faces, far)
    still = not move or part <= 0
    whole = not still and part < 1 and move[0] in C.WHOLE
    named = far == C.FAR and not whole     # the names of the shadow faces wait while these move
    far = far_of(faces, far, move, part)
    cyan = [t for t in go[1] if t[3] in go[0]] if go else ()
    if Real.folder:
        import realistic
        realistic.paste(Real.folder, im, ox, oy, s, cube_key(state, colour, move, part, new, faces, far))
        if still:
            C.cyan_outlines(d, cyan, faces, far, ox, oy, s)
    else:
        C.draw(d, state, colour, move, part, new, cyan, ox, oy, s, faces, far)
    if go and still and len(go) == 2:
        C.arrows(d, [C.way(b, state, go[1], faces, far, ox, oy, s) for b in sorted(go[0])], s)
    elif go and still:
        for b, n in go[2].items():
            x, y = C.spot([t for t in state if t[3] == b], faces, far, ox, oy, s)
            r = 0.36 * s
            d.ellipse((x - r, y - r, x + r, y + r), fill="#ffffff", outline=C.INK, width=round(0.06 * s))
            d.text((x, y), str(n), font=font(round(s / SS * 0.52), True), fill=C.INK, anchor="mm")
    small = font(max(16 if faces else 13, round(s / SS * 0.29)))
    little = bool(faces) and s / SS < 40   # the goal beside the cube: no room for the names of its faces
    if not little and not whole:
        d.text((ox - 2.15 * s, oy + 2.45 * s), "front", font=small, fill=MUTED, anchor="mm")
    for name in faces if named and not little else ():
        x, y = C.on_screen([(1.5 + far) * k for k in C.HIDDEN[name]], ox, oy, s)
        dx, dy = {"left": (0.95, 2.1), "back": (-0.95, 2.1), "bottom": (-1.95, 1.5)}[name]
        d.text((x + dx * s, y + dy * s), name, font=small, fill=MUTED, anchor="mm")
    if label:
        left, right, up, _ = C.reach(faces, s)
        high = oy - up + 2 * SS if little else oy - 3.4 * s
        d.text((ox + (right - left) / 2, high), label, font=font(24), fill=C.INK, anchor="mm")


def frame(sc, move=None, part=0.0):
    """A picture to be drawn later (by any of the processes)."""
    return functools.partial(render, {**sc, "goal": sc["goal"] and dict(sc["goal"])}, move, part)


def render(sc, move, part):
    im = background(W * SS, H * SS).copy()
    d = ImageDraw.Draw(im)

    def centred(y, s, f):
        d.text((W / 2 * SS, y * SS), s, font=f, fill=C.INK, anchor="mm")
    if sc["card"]:                         # the opening: big words beside the cube, in place of the title
        rows = sc["card"].split("|")
        for i, ln in enumerate(rows):
            d.text((640 * SS, (325 + 76 * (i - (len(rows) - 1) / 2)) * SS), ln, font=font(58, True), fill=C.INK, anchor="lm")
    else:
        centred(42, sc["title"], font(38, True))
    if sc["cases"]:
        draw_cases(im, d, *sc["cases"])
    else:
        draw_cube(im, d, sc["state"], sc["colour"], move, part, sc["new"], sc["place"], faces=sc["faces"], far=sc["far"], go=sc["go"])
    if sc["goal"]:
        draw_cube(im, d, **sc["goal"])
    if sc["moves"]:                        # the moves, the one being done in blue
        f, gap = font(34, True), 14 * SS
        ws = [d.textlength(t, font=f) for t in sc["moves"]]
        mid, y = (1000, 470) if "bottom" in sc["faces"] else (W / 2, 578)      # the bottom face needs the room under the cube
        x = mid * SS - (sum(ws) + gap * (len(ws) - 1)) / 2
        for i, (t, w) in enumerate(zip(sc["moves"], ws)):
            d.text((x, y * SS), t, font=f, fill=HOT if i == sc["at"] else C.INK if i > sc["at"] else C.GREY, anchor="lm")
            x += w + gap
    for i, ln in enumerate(sc["text"].split("|")):
        centred(653 + 36 * i, ln, font(29))
    contact.on_video(d, W, H, SS, font)
    logo_on.video(im, SS)
    return im.resize((OW, OH), Image.LANCZOS).tobytes()


SOLVE = ["solve.txt"]                     # one whole solve, a line per sub-step (solve.py); the command "solve FILE" takes another


def solve_lines():
    out = {}
    for ln in open(os.path.join(HERE, SOLVE[0]), encoding="utf-8"):
        name, _, rest = ln.split("#")[0].strip().partition(" ")
        if name:
            out[name] = rest
    return out


def of_step(step):
    """The lines of a step: 2.1 is itself, 2 is all from 2.1 to 2.4."""
    return [x for x in solve_lines() if x == step or x.startswith(step + ".")] or sys.exit(f"{SOLVE[0]} has no line {step!r}")


def solve_line(step):
    return " ".join(solve_lines()[x] for x in of_step(step))


def back(moves):
    """The same moves backwards."""
    return " ".join(m if m.endswith("2") else m[:-1] if m.endswith("'") else m + "'" for m in reversed(moves.split()))


def draw_cases(im, d, part, pink):
    """The guide's cubes of a part of step 1 (blue, orange, last), each with its number and its moves; pink: the one that is ours."""
    seqs = C.M.PARTS[part]
    cols = 2 if len(seqs) == 4 else 3
    rows = -(-len(seqs) // cols)
    wide, high = (540, 275) if cols == 2 else (400, 183)
    s = (43 if cols == 2 else 28.5) * SS
    for i, q in enumerate(seqs):
        x = (640 + (i % cols - (cols - 1) / 2) * wide) * SS
        y = (350 + (i // cols - (rows - 1) / 2) * high) * SS
        ours = i + 1 == pink
        state = C.run(back(q))
        if Real.folder:
            import realistic
            realistic.paste(Real.folder, im, x - 3.2 * s, y, s, case_keys(part)[i])
        else:
            C.draw(d, state, C.blocks("step1"), None, 0, C.blocks("single corner"), (), x - 3.2 * s, y, s)
        d.text((x - 0.3 * s, y - 0.5 * s), str(i + 1), font=font(26, True), fill=HOT if ours else C.INK, anchor="lm")
        d.text((x - 0.3 * s, y + 0.5 * s), q, font=font(19, True), fill=HOT if ours else C.INK, anchor="lm")


def start(what):
    """solved, solve (the scramble of solve.txt), solve_step2.1 or solve_hold (its cube after that), then turns. before MOVES: the cube
    that these moves solve; before orange MOVES: in the hold of steps 2 and 3."""
    name, _, turns = what.partition(" ")
    st = C.START
    if name == "before":
        if turns.split()[:1] == ["orange"]:
            st, turns = C.run("c"), turns.removeprefix("orange")
        return C.run(back(turns), st)
    if name.startswith("solve_"):
        lines = list(solve_lines())
        last = of_step(name[6:].removeprefix("step"))[-1]
        st = C.run(" ".join(solve_lines()[x] for x in lines[:lines.index(last) + 1]))
    elif name == "solve":
        st = C.run(solve_line("start"))
    elif name != "solved":
        sys.exit(f"cannot show {what!r}")
    return C.run(turns, st)


LOOKS = {"top": (0, 1, 0), "front": (0, 0, 1), "right": (1, 0, 0), **C.HIDDEN}


def one_tile(state, words):
    side, _, who = words.strip().partition(" ")
    b = C.blocks(who)
    return next((t for t in state if t[3] in b and t[1] == LOOKS[side]), None) or sys.exit(f"no tile of {who} on the {side}")


def lies_at(state, place):
    """The corner at this place, "top front left" as the page says it."""
    ways = {"top": (1, 1), "bottom": (1, -1), "front": (2, 1), "back": (2, -1), "right": (0, 1), "left": (0, -1)}
    if len({ways[w][0] for w in place.split() if w in ways}) != 3 or len(place.split()) != 3:
        sys.exit(f"no place {place!r}: top or bottom, front or back, left or right")
    p = tuple(v for _, v in sorted(ways[w] for w in place.split()))
    return next(t[3] for t in state if p in t[2])


def soft(t):
    return t * t * (3 - 2 * t)


def between(a, b, t):
    return tuple(x + (y - x) * soft(t) for x, y in zip(a, b))


def film(emit, secs, picture):
    """picture(t) for t from 0 to 1, over this many seconds."""
    n = round(secs * FPS)
    for i in range(n if emit else 0):
        emit(picture((i + 1) / n), 1)
    return n / FPS


_drawn = {}


def drawn(pic):
    """The picture, kept while the next ones need it too (a fade uses the same two all along)."""
    if id(pic) not in _drawn:
        while len(_drawn) > 3:
            _drawn.pop(next(iter(_drawn)))
        _drawn[id(pic)] = pic, pic()       # with the picture itself, or another one could get its id
    return _drawn[id(pic)][1]


def mix(a, b, t):
    a, b = (Image.frombytes("RGB", (OW, OH), drawn(x)) for x in (a, b))
    return Image.blend(a, b, t).tobytes()


def last_of(pic):
    """The picture that a soft change ends with (or this picture itself)."""
    while pic.func is mix:
        pic = pic.args[1]
    return pic


def fade(a, b):
    """From picture a to picture b. Only the cubes change softly: all words are those of b at once, for two texts on each other
    can't be read."""
    (was, *turn), sc = last_of(a).args, last_of(b).args[0]
    was = {**was, **{k: sc[k] for k in WORDS}}
    if was["goal"] and sc["goal"]:
        was["goal"] = {**was["goal"], "label": sc["goal"].get("label", "")}
    a = functools.partial(render, was, *turn)
    return lambda t: functools.partial(mix, a, b, t)


def show_shadows(emit, sc, faces):
    """The named hidden faces (left, back, bottom) float out from behind the cube, seen through it; none: back in."""
    if sc["goal"]:
        sys.exit("shadows before the goal, not while it is there")
    base, t0 = ONE, 0
    sc["go"] = None
    if sc["faces"] and faces != sc["faces"]:
        place = sc["place"]
        t0 = film(emit, 1, lambda t: frame({**sc, "place": between(place, base, t), "far": C.FAR * (1 - soft(t))}))
        sc["faces"], sc["place"] = (), base
    if faces and faces != sc["faces"]:
        sc["faces"], sc["far"] = faces, C.FAR
        place, sc["place"] = sc["place"], spot(base, faces)
        t0 += film(emit, 1.2, lambda t: frame({**sc, "place": between(place, sc["place"], t), "far": C.FAR if t == 1 else C.FAR * soft(t)}))
    return t0


def show_goal(emit, sc, step, secs, colour, keep):
    """The cube splits in two; on the right the step's new blocks fade in at their goal places; the goal shrinks; then the same
    blocks get their colour on the left (Boaz's idea for the bandaged 5x5, 2026-12-21). keep: the left cube's colours stay."""
    if sc["goal"]:
        sys.exit("the goal before this one is still there")
    at = lambda base: spot(base, sc["faces"])  # noqa: E731
    one, left, right, beside, little = (at(x) for x in (ONE, LEFT, RIGHT, BESIDE, SMALL))
    end, old = C.run(solve_line(step), sc["state"]), sc["colour"]
    new = colour - old or frozenset(b for b in C.BLOCKS if [t for t in end if t[3] == b] != [t for t in sc["state"] if t[3] == b])
    sc["new"], sc["go"] = frozenset(), None
    copy = dict(state=sc["state"], colour=old, faces=sc["faces"])
    t0 = film(emit, 1, lambda t: frame({**sc, "place": between(one, left, t), "goal": {**copy, "place": between(one, right, t)}}))
    goal = dict(state=end, colour=colour, new=new, label="the goal", place=right, faces=sc["faces"])
    sc["place"], sc["goal"] = left, {**copy, "place": right}
    bare, full = frame({**sc, "goal": {**goal, "colour": old, "new": frozenset()}}), frame({**sc, "goal": goal})
    t0 += film(emit, 0.6, fade(frame(sc), bare)) + film(emit, secs * 0.55, fade(bare, full)) + hold(emit, full, secs * 0.45)
    t0 += film(emit, 1, lambda t: frame({**sc, "place": between(left, beside, t), "goal": {**goal, "place": between(right, little, t)}}))
    sc["place"], sc["goal"] = beside, {**goal, "place": little}
    before = frame(sc)
    sc["colour"], sc["new"] = old if keep else colour, new
    return t0 + film(emit, 0.8, fade(before, frame(sc))) + hold(emit, frame(sc), 0.6)


def hold(emit, pic, secs):
    n = round(secs * FPS)
    if emit and n:
        emit(pic, n)
    return n / FPS


def merge(emit, sc):
    """The cube has reached the goal: the two become one again."""
    goal = sc["goal"]
    if sc["state"] != goal["state"]:
        sys.exit("the cube did not reach the goal picture")
    one, beside, little = (spot(x, sc["faces"]) for x in (ONE, BESIDE, SMALL))
    t0 = hold(emit, frame(sc), 0.7)
    t0 += film(emit, 1.2, lambda t: frame({**sc, "place": between(beside, one, t), "goal": {**goal, "place": between(little, one, t)}}))
    both = frame({**sc, "place": one, "goal": {**goal, "place": one, "label": ""}})
    sc["place"], sc["goal"], sc["new"] = one, None, frozenset()
    return t0 + film(emit, 0.5, fade(both, frame(sc)))


def the_voice():
    import voice
    if not any("two by one" in b for _, b in voice.SAY):
        voice.SAY.insert(0, (r"\b2x1\b", "two by one"))
    return voice


def hebrew_seconds(sentence):
    """About how long this sentence takes in Hebrew, from the letters of hebrew.txt (English line, then its Hebrew; the 2x2's measure)."""
    lines = [x for x in open(os.path.join(HERE, "hebrew.txt"), encoding="utf-8").read().splitlines() if x and x[0] != "#"]
    he = dict(zip(lines[::2], lines[1::2]))
    if sentence not in he:
        sys.exit(f"hebrew.txt has no line for {sentence!r}")
    return 0.3 + 0.085 * len(he[sentence].replace("3x3", "שלוש על שלוש").replace("2x1", "שתיים על אחת"))


def saved_sound(script):
    """The voice of this script in sound/: the track, and the seconds of every sentence."""
    name = os.path.join(HERE, "sound", os.path.splitext(os.path.basename(script))[0])
    return name + ".m4a", name + ".json"


def play(script, emit=None, voiced=True, lengths=None):
    """Runs the script; emit(picture, frames) gets every picture. Returns (seconds, [(when, wav, text, length)], [(when, kind, words)]).
    voiced False: every sentence is held long (stills.py). "guess": how long each takes is only guessed; nothing is spoken.
    lengths: the seconds of every sentence, when the voice itself is not here."""
    sc = {"title": "", "text": "", "card": "", "colour": C.BLOCKS, "state": C.START, "moves": [], "at": 0, "new": frozenset(),
          "place": ONE, "goal": None, "faces": (), "far": C.FAR, "go": None, "cases": None}
    speed, secs, quiet, speaker, said, log, last, during, room = 1.0, 0.0, 0.0, None, [], [], [None], False, False
    promise = None                         # what "follow" said: these blocks will be there when the next "do" is over
    SOLVE[0] = "solve.txt"
    put = emit
    if put:
        def emit(pic, n):
            last[0] = pic
            put(pic, n)

    def finish():
        """Hold the picture until the voice has finished."""
        n = 0 if during else max(0, math.ceil((quiet - secs) * FPS))
        if n and emit:
            emit(frame(sc), n)
        return secs + n / FPS
    for no, line in enumerate(open(script, encoding="utf-8"), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        stop = lambda why: sys.exit(f"{os.path.basename(script)} line {no}: {why}")  # noqa: E731
        cmd, _, arg = line.partition(" ")
        during = cmd == "during"           # "during shadows back": it comes while the sentence before it is said
        if during:
            cmd, _, arg = arg.partition(" ")
            if cmd != "shadows":
                stop("only shadows can come during a sentence")
        try:
            if cmd == "voice":
                speaker = arg
            elif cmd == "room":            # room hebrew: each sentence has the time that its Hebrew will need, over the same film
                room = arg == "hebrew"
            elif cmd == "solve":
                SOLVE[0] = arg
            elif cmd == "title":
                secs = finish()
                sc["title"] = arg
                log.append((secs, cmd, arg))
            elif cmd == "text":
                if promise:
                    stop("the moves of the follow before it were not done")
                if not arg:                # nothing to say
                    secs = finish()
                elif speaker:
                    secs = finish()
                    if not voiced:
                        length = 60
                    elif voiced == "guess":
                        length = 0.8 + 0.058 * len(arg)
                    elif lengths is not None:
                        length = lengths[arg] if arg in lengths else stop(f"sound/ has no voice for {arg!r}: run make.py where the voice is")
                    else:
                        wav, length = the_voice().speak(arg, speaker)
                        said.append((secs + 0.3, wav, arg, length))
                    if room and voiced:
                        length = max(length, hebrew_seconds(arg))
                    quiet = secs + length + 0.7
                log.append((secs, cmd if arg else "clear", arg))
                sc["text"], sc["moves"] = arg, []
                if not sc["goal"]:
                    sc["new"] = frozenset()
            elif cmd == "card":            # big words, the cube on the left; "card off": the cube alone again
                secs = finish()
                sc["card"], sc["place"] = ("", ONE) if arg == "off" else (arg, LEFT)
            elif cmd == "cases":           # cases last 3 = the guide's cubes of 1.4 with their moves, the third in blue; cases off
                secs = finish()
                part, _, ours = arg.partition(" ")
                if part != "off" and part not in C.M.PARTS:
                    stop("there are: cases " + ", ".join(C.M.PARTS))
                sc["cases"] = None if part == "off" else (part, int(ours or 0))
            elif cmd == "colour":
                sc["colour"] = C.blocks(arg)
            elif cmd == "show":
                secs = finish()            # the old cube stays until its text has been said
                sc["state"], sc["moves"], sc["go"] = start(arg), [], None
            elif cmd == "same":            # stops if the cube isn't this one: our slow turns end where the story's do
                if sc["state"] != start(arg):
                    stop(f"the cube is not {arg!r}")
            elif cmd == "outline":
                sc["go"] = None            # blocks by their colours; "blocks U": those with a tile in the way of U
                if arg.startswith("blocks "):
                    sc["new"] = frozenset(t[3] for t in C.in_the_way(sc["state"], arg.split()[1]))
                    if not sc["new"]:
                        stop(f"nothing is in the way of {arg.split()[1]}")
                elif arg.startswith("place "):     # whatever corner lies there: outline place top front left
                    sc["new"] = frozenset([lies_at(sc["state"], arg[6:])])
                elif arg.startswith("tile "):      # one tile: outline tile front yellow-blue-red, right single corner
                    sc["new"] = frozenset(one_tile(sc["state"], x) for x in arg[5:].split(","))
                else:
                    sc["new"] = C.blocks(arg)
            elif cmd == "lies":            # lies white-blue-red: top back left = stops if the words of the script would be wrong
                who, _, place = arg.partition(": ")
                if C.blocks(who) != {lies_at(sc["state"], place)}:
                    stop(f"{who} is not {place}")
            elif cmd == "times":           # times 2.1 = 1: how many loops from each place, as in the guide; it stops if our corner isn't at the 1
                step, _, ours = arg.partition(" = ")
                key = {"2.1": 1, "2.2": 2, "2.3": 3, "2.4": 4, "3": 5}.get(step) or stop("there are: times 2.1, 2.2, 2.3, 2.4, 3")
                there = {lies_at(sc["state"], C.G.AT[x]): n for x, n in C.G.times(key).items()}
                who = C.G.GO_HOME[key][0]
                if there.get(who) != int(ours):
                    stop(f"{who} is at number {there.get(who)}, not {ours}")
                sc["new"] = frozenset(b for b, n in there.items() if n)
                sc["go"] = (frozenset(b for b, n in there.items() if not n), sc["state"], there)
            elif cmd in ("follow", "way"):          # way: the same picture, but the moves come later, or not at all. follow yellow green red: F R F' ... = what these moves will do with these blocks
                who, _, moves = arg.partition(":")
                who, after = C.blocks(who), C.run(moves, sc["state"])
                for b in who:
                    C.way(b, sc["state"], after, sc["faces"])
                sc["new"], sc["go"], promise = who, (who, after), (who, after) if cmd == "follow" else None
            elif cmd == "goal":            # goal 1 5 all: step 1 of the solve, 5 seconds, what is in colour then; "keep" at the end
                sc["moves"] = []
                step, t, words = arg.split(" ", 2)
                keep = words.endswith(" keep")
                secs += show_goal(emit, sc, step, float(t), C.blocks(words[:-5] if keep else words), keep)
            elif cmd == "merge":
                secs = finish()
                secs += merge(emit, sc)
            elif cmd == "shadows":         # shadows left back = these hidden faces beside the cube; shadows off
                secs = finish()
                sc["moves"] = []
                faces = () if arg == "off" else tuple(arg.split())
                if set(faces) - set(C.HIDDEN):
                    stop(f"no hidden face {arg!r}")
                secs += show_shadows(emit, sc, faces)
            elif cmd == "speed":
                speed = float(arg)
            elif cmd == "wait":
                n = round(float(arg) * FPS)
                secs += n / FPS
                if emit:
                    new, old = frame(sc), last[0]
                    k = min(n // 2, FPS // 2) if old else 0      # a soft change from the last picture
                    step = fade(old, new) if k else None
                    for i in range(k):
                        emit(step((i + 1) / (k + 1)), 1)
                    emit(new, n - k)
            elif cmd in ("do", "move", "hold", "play"):
                if cmd == "play":          # a step of the solve, quickly, the moves not written
                    step, _, total = arg.partition(" ")
                    moves, sc["moves"] = solve_line(step).split(), []
                    ends = [round(float(total) * FPS * (i + 1) / len(moves)) for i in range(len(moves))]
                    each = [b - a for a, b in zip([0] + ends, ends)]
                    if not moves or min(each) < 3:
                        stop(f"{len(moves)} moves in {total} seconds can't be seen")
                else:                      # do: written under the cube, one by one, after we have said it; move: not written; hold: the whole cube
                    moves = {"orange": ["c"], "white": ["c'"]}[arg] if cmd == "hold" else arg.split()
                    for mv in moves:
                        face = {"B": "back", "L": "left"}.get(mv[0])
                        if face and face not in sc["faces"]:
                            stop(f"{mv[0]} turns the {face}: shadows {face} before it")
                        if mv[0] == "c" and cmd != "hold":
                            stop("for the whole cube: hold orange, hold white, x or y")
                    sc["moves"] = moves if cmd == "do" else []
                    sc["at"] = -1
                    log.append((secs, cmd, arg))
                    secs = finish()
                    log.append((secs, "turns", arg))      # when they really begin: after the voice
                    each = [max(2, round(max(speed, {"c": 2.0, "x": 1.4, "y": 1.4}.get(mv[0], 0)) * FPS)) for mv in moves]      # the whole cube: slow enough to see
                sc["go"] = None
                for sc["at"], mv in enumerate(moves):
                    after, n = C.run(mv, sc["state"]), each[sc["at"]]
                    secs += n / FPS
                    for i in range(n if emit else 0):
                        i = min(n - 1, i // 2 * 2 + 1) if Real.half else i
                        emit(frame(sc, mv, soft(min(1, (i + 1) / (n * 0.85)))), 1)      # a short rest after each turn
                    sc["state"] = after
                sc["at"] += 1
                if promise:
                    if [t for t in sc["state"] if t[3] in promise[0]] != [t for t in promise[1] if t[3] in promise[0]]:
                        stop("these moves do not bring the blocks where follow said")
                    promise = None
                if sc["goal"] and cmd == "play" and sc["state"] == sc["goal"]["state"]:
                    secs += merge(emit, sc)
            else:
                stop(f"unknown command {cmd!r}")
        except C.Blocked as why:
            stop(why)
    during = False
    secs = finish()
    if room and voiced:                    # the Hebrew of the last sentence may begin late, when the one before it is long
        secs += hold(emit, frame(sc), 1.5)
    print(f"moves ok, {secs:.1f} s; the cube at the end: {'solved' if sc['state'] in (C.START, C.run('c')) else 'not solved'}", flush=True)
    return secs, said, log


FRAMES = []                               # (picture, how many frames it stays)


def draw_some(first):
    return [pic() for pic, _ in FRAMES[first:first + 8]]


def in_order(pool, ahead):
    """All the pictures, in order. Only a few are drawn ahead: each is 6 MB, and without a limit they fill the memory."""
    waiting = collections.deque()
    for first in range(0, len(FRAMES), 8):
        waiting.append(pool.apply_async(draw_some, (first,)))
        if len(waiting) >= ahead:
            yield from waiting.popleft().get()
    while waiting:
        yield from waiting.popleft().get()


def main():
    script = os.path.abspath(sys.argv[1])
    if "--check" in sys.argv:
        for when, kind, words in play(script, voiced="guess")[2]:
            if kind != "turns":
                print(f"{int(when) // 60}:{int(when) % 60:02d}  {kind:5}  {words}")
        return
    if "--real" in sys.argv:
        Real.folder = os.path.abspath(sys.argv[sys.argv.index("--real") + 1])
    out = os.path.splitext(script)[0] + ("-real.mp4" if Real.folder else ".mp4")
    track, table = saved_sound(script)
    old = json.load(open(table, encoding="utf-8")) if "--old-sound" in sys.argv else None
    length, said, _ = play(script, lambda pic, n: FRAMES.append((pic, n)), lengths=old,
                           voiced="guess" if "--silent" in sys.argv else True)
    total = sum(n for _, n in FRAMES) / FPS
    if abs(total - length) > 0.1:
        sys.exit(f"the pictures last {total:.2f} s, the voice counts on {length:.2f} s")
    ffmpeg = os.environ.get("FFMPEG", "ffmpeg")
    if said:
        voice = the_voice()
        wav = os.path.splitext(script)[0] + ".tmp.wav"
        voice.track([s[:2] for s in said], length, wav)
        os.makedirs(os.path.dirname(track), exist_ok=True)
        subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000",
                        "-c:a", "aac", "-b:a", "96k", track], check=True)       # as loud as the Hebrew one of voice_he.py
        os.remove(wav)
        with open(table, "w", encoding="utf-8") as f:
            json.dump({s[2]: s[3] for s in said}, f, indent=0, ensure_ascii=False)
    if "--sound" in sys.argv:
        return
    sound = ["-i", track, "-map", "0:v", "-map", "1:a", "-c:a", "copy"] if said or old else []
    ff = subprocess.Popen([ffmpeg, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}",
                           "-r", str(FPS), "-i", "-", *sound, "-c:v", "libx264", "-preset", "fast", "-crf", "23", "-pix_fmt",
                           "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    runs = min(12, os.cpu_count())
    with multiprocessing.get_context("fork").Pool(runs) as pool:
        for im, (_, n) in zip(in_order(pool, runs + 4), FRAMES):
            for _ in range(n):
                ff.stdin.write(im)
    ff.stdin.close()
    if ff.wait():
        sys.exit("ffmpeg failed")
    print("wrote", out)


if __name__ == "__main__":
    sys.modules["make"] = sys.modules["__main__"]        # realistic.py uses this same module
    main()
