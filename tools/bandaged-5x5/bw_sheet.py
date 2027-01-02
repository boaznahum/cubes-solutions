"""Make the bandaged 5x5's black-and-white cheat sheet: its pictures (img/bw/) and the page (cheat-sheet-bw.html).

Boaz, 2026-12-24: "work on bw too, give me the smallest that still looks good"; "No need for 3x3 steps": so steps 2, 3,
4 and 6 only. He prints in black and white: no colours, a colour is a letter, light grey is what doesn't matter
(how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md, section 5). A picture for each case, before the moves, and one for its mirror ("I think there
missing cases in step 2 b&w"; "add the mirror pictures, two pages is ok"; "add the mirrors for steps 3 and 6 too",
2026-12-25). Step 2 is page 1, the other steps are page 2. Step 2's marks: black = the tile, thick frame = where it goes, ring = must be free too, black ring
filled = a tile stands there, cross = no tile exactly there.

Moves and checks come from model.py's tables and algs.json, so the sheet can't drift from the guide.

    python3 tools/bandaged-5x5/bw_sheet.py [OUTDIR]     # then: node tools/cheat-sheet-fit.js bandaged-5x5

OUTDIR: another folder than guides/bandaged-5x5, for a preview.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.abspath(os.path.join(HERE, "..", "..", "guides", "bandaged-5x5"))
sys.path.insert(0, GUIDE)
sys.path.append(os.path.join(HERE, ".."))
import contact  # noqa: E402
import figures as F  # noqa: E402
import model as M  # noqa: E402

OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else GUIDE
VERSION = "1225bw5"                 # in the page's picture links: a new one when the pictures change
S = 20                              # one sticker, in the pictures' own units
D = 4.75                            # how far out a hidden face floats
SHADE = {(0, 1, 0): "#f3f3f3", (0, 0, 1): "#e6e6e6", (1, 0, 0): "#d9d9d9"}
LETTER = {"U": "Y", "D": "W", "F": "B", "B": "G", "R": "R", "L": "O"}
HIDDEN = {"left": (-1, 0, 0), "back": (0, 0, -1), "bottom": (0, -1, 0)}
LABEL_AT = {"front": (-3.5, 5.0), "left": (-6.3, 1.3), "back": (6.4, 1.3), "bottom": (4.2, 9.2)}   # in stickers


class Pic:
    """One cube, front = left half, with marks. Everything is drawn round (0, 0); save() cuts the paper to fit."""

    def __init__(self, only=()):
        self.p, self.over, self.box = [], [], []
        self.faces = [(HIDDEN[n], tuple(D * k for k in HIDDEN[n])) for n in ("left", "back", "bottom") if n in only]
        self.faces += [(n, (0, 0, 0)) for n in F.VIEW]
        for n, off in self.faces:
            u, v = F.axes(n)
            for a in range(-2, 3):
                for b in range(-2, 3):
                    c = tuple(2.5 * n[i] + a * u[i] + b * v[i] + off[i] for i in range(3))
                    self.poly(F.quad(c, u, v, 0.5, 0.5), SHADE.get(n, "#eeeeee"), "#8a8a8a", 1)
            big = F.quad(tuple(2.5 * n[i] + off[i] for i in range(3)), u, v, 2.5, 2.5)
            self.poly(big, "none", "#000", 1.8)
        self.word("front")
        for n in only:
            self.word(n)

    def xy(self, v):
        x, y = F.proj(v, 0, 0, S)
        self.box.append((x, y))
        return x, y

    def poly(self, vs, fill, stroke, width):
        q = " ".join(f"{x:.1f},{y:.1f}" for x, y in map(self.xy, vs))
        self.p.append(f'<polygon points="{q}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round"/>')

    def word(self, name):
        x, y = (k * S for k in LABEL_AT[name])
        self.box += [(x - 1.5 * S, y - 0.6 * S), (x + 1.5 * S, y + 0.5 * S)]
        self.over.append(f'<text x="{x:.0f}" y="{y + 0.35 * S:.0f}" font-size="{1.05 * S:.0f}" class="w">{name}</text>')

    def on(self, cells):
        """The faces that show all these cells (one or two next to each other): centre, half sizes, axes."""
        for n, off in self.faces:
            ax = next(i for i in range(3) if n[i])
            if any(p[ax] != 2 * n[ax] for p in cells):
                continue
            u, v = F.axes(n)
            c = tuple(sum(p[i] for p in cells) / len(cells) + 0.5 * n[i] + off[i] for i in range(3))
            long = [i for i in range(3) if cells[0][i] != cells[-1][i]]
            yield n, c, u, v, (1.0 if long and u[long[0]] else 0.5), (1.0 if long and v[long[0]] else 0.5)

    # -- marks
    def tile(self, cells):                                   # the tile to move: black, its end round the corner too
        for part in (cells, cells[:1], cells[1:]):
            for _, c, u, v, a, b in self.on(part):
                self.poly(F.quad(c, u, v, a - 0.07, b - 0.07), "#000", "#000", 1)

    def goal(self, cells):
        for _, c, u, v, a, b in self.on(cells):
            self.poly(F.quad(c, u, v, a - 0.02, b - 0.02), "#fff", "#000", 5)

    def lands(self, cells):                                  # the tile only turns: it lies here after the moves
        for _, c, u, v, a, b in self.on(cells):
            self.poly(F.quad(c, u, v, a - 0.04, b - 0.04), "#fff", "#000", 3)
            self.p[-1] = self.p[-1].replace("/>", ' stroke-dasharray="6 4"/>')

    def ring(self, cells, full=False):                       # a round spot lying on the face
        for _, c, u, v, a, b in self.on(cells):
            self.poly(F.quad(c, u, v, a - 0.02, b - 0.02), "#fff", "#000", 1.8)
            dot = [tuple(c[i] + 0.36 * (math.cos(t) * u[i] + math.sin(t) * v[i]) for i in range(3))
                   for t in (k * math.pi / 12 for k in range(24))]
            self.poly(dot, "#000" if full else "#fff", "#000", 3)

    def cross(self, cells):
        for _, c, u, v, a, b in self.on(cells):
            q = F.quad(c, u, v, a - 0.04, b - 0.04)
            self.poly(q, "#fff", "#000", 1.4)
            q = F.quad(c, u, v, a - 0.2, b - 0.2)
            for k in (0, 1):
                (x0, y0), (x1, y1) = self.xy(q[k]), self.xy(q[k + 2])
                self.p.append(f'<path d="M{x0:.1f},{y0:.1f} L{x1:.1f},{y1:.1f}" stroke="#000" stroke-width="2.6" stroke-linecap="round"/>')

    def letters(self, st, places, bold=(), high=()):
        """The colours' letters of what stands at these places (a place, or a long tile = two places; its letter in the
        lower half, or in the upper half if it is in `high`: the arrow needs the other half)."""
        for cells in places:
            cells = cells if isinstance(cells[0], tuple) else (cells,)
            for n, c, u, v, a, b in self.on(cells):
                self.poly(F.quad(c, u, v, a - 0.02, b - 0.02), "#fff", "#000", 4.5 if cells in bold else 1.4)
                x, y = self.xy(c if len(cells) == 1 else tuple(c[i] + (0.45 if cells in high else -0.45) * (i == 1) for i in range(3)))
                face = M.FACE_OF[M.STICKERS[st[M.SIDX[(cells[0], n)]]][1]]
                self.over.append(f'<text x="{x:.1f}" y="{y + 0.34 * S:.1f}" font-size="{(0.95 if len(cells) == 1 else 1.1) * S:.0f}" class="l">{LETTER[face]}</text>')

    def arrow(self, a, b, bend, dotted=False, both=False, cut=(0.9, 0.4)):
        """From drawing point a to b, bowed by `bend` stickers to the left of a -> b; it starts and ends `cut` stickers off."""
        (x0, y0), (x1, y1) = a, b
        dx, dy = x1 - x0, y1 - y0
        ln = math.hypot(dx, dy)
        qx, qy = (x0 + x1) / 2 + dy / ln * bend * S, (y0 + y1) / 2 - dx / ln * bend * S
        ends = []
        for x, y, k in ((x0, y0, cut[0]), (x1, y1, cut[1])):
            dl = math.hypot(qx - x, qy - y)
            ends.append((x + (qx - x) * k * S / dl, y + (qy - y) * k * S / dl))
        (x0, y0), (x1, y1) = ends
        w, h = (3.0, 13) if dotted else (4.2, 17)

        def tip(x, y):
            t = math.atan2(y - qy, x - qx)
            q = " ".join(f"{x - h * math.cos(t + k):.1f},{y - h * math.sin(t + k):.1f}" for k in (-0.45, 0.45))
            return (x - 0.75 * h * math.cos(t), y - 0.75 * h * math.sin(t)), f'<polygon points="{x:.1f},{y:.1f} {q}" fill="#000" stroke="#fff" stroke-width="1.5"/>'
        (ex, ey), heads = tip(x1, y1)
        if both:
            (x0, y0), more = tip(x0, y0)
            heads += more
        path = f'<path d="M{x0:.1f},{y0:.1f} Q{qx:.1f},{qy:.1f} {ex:.1f},{ey:.1f}" fill="none" stroke-linecap="%s" %s/>'
        dash = 'stroke="#000" stroke-width="4" stroke-dasharray="0.1 7.5"' if dotted else f'stroke="#000" stroke-width="{w}" stroke-dasharray="10 5"'
        self.over.append(path % ("butt", f'stroke="#fff" stroke-width="{w + 5}"') + path % ("round" if dotted else "butt", dash) + heads)
        for k in range(11):                                  # the bow, for the paper's size
            t = k / 10
            self.box.append(tuple((1 - t) ** 2 * p + 2 * t * (1 - t) * q + t * t * r for p, q, r in ((x0, qx, x1), (y0, qy, y1))))

    def save(self, name, alt):
        xs, ys = [x for x, _ in self.box], [y for _, y in self.box]
        x0, y0, w, h = min(xs) - 4, min(ys) - 4, max(xs) - min(xs) + 8, max(ys) - min(ys) + 8
        style = ("<style>text{font-family:system-ui,-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif;text-anchor:middle;fill:#000}"
                 ".l{font-weight:700}.w{fill:#333}</style>")
        with open(os.path.join(OUT, "img", "bw", name), "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} {y0:.0f} {w:.0f} {h:.0f}" role="img" aria-label="{alt}">'
                    f'{style}<rect x="{x0:.0f}" y="{y0:.0f}" width="{w:.0f}" height="{h:.0f}" fill="#fff"/>' + "\n".join(self.p + self.over) + "</svg>\n")
        return f'<img src="img/bw/{name}?v={VERSION}" style="--w:{w / S:.2f}" alt="{alt}">'


def lines(moves, longest=19):
    """Up to 7 moves on one line; more on two, as equal as they go."""
    mv = moves.split()
    k = len(mv) if len(mv) < 8 and len(moves) <= longest else (len(mv) + 1) // 2
    return "<br>".join(f"<code>{' '.join(part)}</code>" for part in (mv[:k], mv[k:]) if part)


def figure(num, title, *shown):
    """Number and name, then the moves over their picture; for a case with its mirror: both, side by side."""
    return (f'<figure class="both"><p class="t">{f"<b>{num}</b> " if num else ""}{title}</p>'
            + "".join(f'<div><p class="mv">{lines(mv, 17)}</p>{img}</div>' for mv, img in shown) + "</figure>")


def flip(p):
    return -p[0], p[1], p[2]


# ---- step 2
def cases():
    with open(os.path.join(GUIDE, "algs.json"), encoding="utf-8") as fh:
        return {c["id"]: c for c in json.load(fh)["cases"]}


def spot(words):
    return tuple(M.grid_sticker(c[0], int(c[1]), int(c[2]))[0] for c in words.split()[-2:])


def short_way(cells):                       # a standing tile is one sticker wide
    return cells[0][0] == cells[1][0]


def marks(check, slot, flip=1):
    """What a picture shows, as (kind, places); flip=-1: seen in a mirror, left for right."""
    out = set()
    for w in check:
        kind = w.split()[:-2]
        cells = spot(w) if "tile" in kind else slot[tuple(w.split()[1:])]
        out.add((" ".join(kind) or w.split()[0], frozenset((flip * x, y, z) for x, y, z in cells)))
    return out


def step2_picture(name, cid, moves, title, case, slot, bow):
    chk = case["conditions"]["check"]
    assert case["moves"] == moves, cid
    src = next(w for w in chk if w.startswith("tile"))
    over = src.split()[-1][0] == "U"                         # flat on yellow: the tile goes to the opposite slot
    free = [tuple(w.split()[1:]) for w in chk if w.startswith("empty")]
    full = [tuple(w.split()[1:]) for w in chk if w.startswith("full")]
    goal = [w for w in free if over or w[0] != "B"]          # the other free one is emptied by the moves
    red = [w for w in chk if w.startswith("not tile")]
    used = {w[0] for w in free + full} | {w.split()[-1][0] for w in red + [src]}
    turns = not free and not full                            # 9 and 11: nothing to check, the tile only turns
    if turns:                                                # (Boaz, 2026-12-24: "nothing in them, only cubes with a front tile")
        to = M.where(M.run(moves))
        land = tuple(to[x] for x in spot(src))
        assert not red and all(x[1] == -2 for x in land), cid          # it ends flat on white
        used.add("D")
    p = Pic([n for n, c in (("left", "L"), ("back", "B"), ("bottom", "D")) if c in used])
    if turns:
        p.lands(land)
    for w in red:
        p.cross(spot(w))
    for w in free:
        (p.goal if w in goal else p.ring)(slot[w])
    for w in full:
        p.ring(slot[w], full=True)
    p.tile(spot(src))
    if turns:
        a, b = ([sum(x[i] for x in cells) / 2 for i in range(3)] for cells in (spot(src), land))
        p.arrow(pt(a, (0, 0, 1)), pt(b, (0, -1, 0)), bow, cut=(0.75 if short_way(spot(src)) else 1.2, 0.35))
    return p.save(name, f"{title}. {moves}.")


def step2():
    """A case and its mirror, side by side, each with its own moves."""
    algs, slot = cases(), {M.tile_place(t[0]): tuple(t) for t in M.EDGE_TILES}
    out = []
    for num, _, title, ((cid, moves, _), (mid, mirror, _)) in M.STEP2_LIST:
        both = [(moves, step2_picture(f"s2-{num}.svg", cid, moves, f"Case {num}: {title.lower()}", algs[cid], slot, 1.3)),
                (mirror, step2_picture(f"s2-{num}-m.svg", mid, mirror, f"Case {num}, the mirror", algs[mid], slot, -1.3))]
        checks = algs[cid]["conditions"]["check"]
        assert marks(checks, slot, -1) == marks(algs[mid]["conditions"]["check"], slot), f"{mid} is not the mirror of {cid}"
        short = title.split(",")[0] + (", nothing to check" if len(checks) == 1 else "")
        out.append(figure(num, short, *both))
    return out


# ---- step 3
def tile_end(w, low=False):
    n = F.FACE_POS[M.tile_place(w)[0]]
    off = tuple(D * k for k in n) if n in HIDDEN.values() else (0, 0, 0)
    return F.proj(tuple((F.PARTNER[w] if low else w)[i] + 0.5 * n[i] + off[i] for i in range(3)), 0, 0, S)


CENTRES = [(0, 2, 0), (0, 0, 2), (2, 0, 0), (-2, 0, 0), (0, 0, -2)]


def swap(name, title, seq, pairs, bends, low=()):
    before, _ = F.swap_states(seq)
    wings = [F.place_wing(*pl) for pr in pairs for pl in pr]
    p = Pic([n for n, c in (("left", "L"), ("back", "B")) if any(pl[0] == c for pr in pairs for pl in pr)])
    tiles = [(w, F.PARTNER[w]) for w in wings]
    p.letters(before, CENTRES + tiles, bold=tiles, high=[(w, q) for w, q in tiles if M.tile_place(w) in low])
    for (a, b), bend in zip(pairs, bends):
        p.arrow(tile_end(F.place_wing(*a), a in low), tile_end(F.place_wing(*b), b in low), bend, both=True, cut=(0.3, 0.3))
    return seq, p.save(name, f"{title}. {seq}. The two long tiles swap.")


def step3():
    k2, double = next(iter(M.STEP4_DOUBLE.items()))

    def one(name, key, title, bend, low=()):
        return swap(name, title, M.STEP4[key], [M.STEP4_SWAP[key]], (bend,), low)
    for a, b in (("left: front and back", "right: front and back"), ("left: front and left face", "right: front and right face")):
        assert {flip(F.place_wing(*pl)) for pl in M.STEP4_SWAP[a]} == {F.place_wing(*pl) for pl in M.STEP4_SWAP[b]}, b
    fb, fs = "Front ↔ back", "Front ↔ side"
    return [figure("", "Two swaps at once", swap("s3-double.svg", "Two swaps at once", double, list(M.STEP4_DOUBLE_SWAP[k2]), (3.2, 3.2))),
            figure("", fb, one("s3-fb.svg", "left: front and back", fb, 4.5), one("s3-fb-m.svg", "right: front and back", fb, 4.5)),
            figure("", fs, one("s3-fl.svg", "left: front and left face", fs, 1.5, [("L", "L")]),
                   one("s3-fl-m.svg", "right: front and right face", fs, 1.5))]


# ---- steps 4 and 6
def pt(p, n):
    off = tuple(D * k for k in n) if n in HIDDEN.values() else (0, 0, 0)
    return F.proj(tuple(p[i] + 0.5 * n[i] + off[i] for i in range(3)), 0, 0, S)


def step4():
    say = {"x-row4-R": "X in front", "t-row4": "T in front: <b><code>M</code> = middle column, like <code>L</code></b>", "x-white": "X on white", "t-white": "T on white"}
    out = []
    for name, _, src, tgt, seq in M.STEP5A:
        if name not in say:
            continue
        white = src[1] == -2
        before = M.run(M.invert(seq))
        p = Pic(["bottom"] if white else [])
        p.letters(before, CENTRES[:1] + [src], bold=[(src,)])     # the side centres don't matter here
        p.goal((tgt,))
        a = pt(src, (0, -1, 0) if white else (0, 0, 1))
        p.arrow(a, pt(tgt, (0, 1, 0)), {"x-row4-R": 0.8, "t-row4": 1.0}.get(name, -0.9))
        out.append(figure("", say[name], (seq, p.save(f"s4-{name}.svg", f"{say[name].split(': <')[0]}: the yellow centre goes to the framed top spot. {seq}."))))
    return out


def step6a():
    (_, src, tgt, _), (_, msrc, mtgt, _) = M.STEP5B
    assert (flip(src), flip(tgt)) == (msrc, mtgt)
    shown = []
    for name, (way, a, b, seq), bend in zip(("s6a.svg", "s6a-m.svg"), M.STEP5B, (-1.1, 1.1)):
        p = Pic()
        p.letters(M.run(M.invert(seq), F.S5B), CENTRES[1:3] + [a], bold=[(a,)])
        p.goal((b,))
        p.arrow(pt(a, (0, 0, 1)), pt(b, (0, 0, 1)), bend)
        shown.append((seq, p.save(name, f"An edge half on top goes to the {way}. {seq}.")))
    return [figure("", "To the right, to the left", *shown)]


def circle(p, cyc, norm, src, bows=None):
    """A 3-cycle: the piece you want dashed, the other two dotted, all bowed outward. bows: how far each arrow bows, from
    src on, for three spots that are nearly on one line in the drawing."""
    at = {k: pt(q, norm(q)) for k, q in ((k, k) for k in cyc)}
    cx, cy = (sum(v[i] for v in at.values()) / 3 for i in (0, 1))
    for a, b in sorted(cyc.items(), key=lambda kv: kv[0] == src):
        (x0, y0), (x1, y1) = at[a], at[b]
        ln = math.hypot(x1 - x0, y1 - y0)
        side = ((x0 + x1) / 2 - cx) * (y1 - y0) - ((y0 + y1) / 2 - cy) * (x1 - x0)
        k = 1.7 if ln < 2.6 * S else 0.9
        corner = a == src and ln < 1.9 * S                       # to the next edge, round the corner: a wider bow
        bend = bows[0 if a == src else 1 if a == cyc[src] else 2] if bows else math.copysign(3.0 if corner else k, side)
        p.arrow(at[a], at[b], bend, dotted=a != src, cut=(0.7 if corner else 0.5 if a != src else 0.85, 0.5))


def white_half(fname, title, setup, seq, times, src, tgt, base):
    """(moves, picture) and where each half goes."""
    moves = M.step5c_moves(seq, times, setup)
    before = M.run(M.invert(moves), base)
    ps, pt_ = M.SLOT5C[src], M.SLOT5C[tgt]
    cyc = {M.SLOT5C[a]: M.SLOT5C[b] for a, b in M._slot_cycle(moves, before).items()}
    p = Pic()
    p.letters(before, CENTRES[1:3] + [ps], bold=[(ps,)])
    p.goal((pt_,))
    circle(p, cyc, lambda q: (0, 1, 0), ps)
    return (moves, p.save(fname, f"{title}. {moves}.")), (ps, pt_, cyc)


def reflected(way):
    ps, pg, cyc = way
    return flip(ps), flip(pg), {flip(a): flip(b) for a, b in cyc.items()}


def step6b():
    first = {r[0]: ("",) + r[1:] for r in M.STEP5C}
    last = {r[0]: r[1:] for r in M.STEP5C_LAST}
    out = []
    for table, base, keys in ((first, F.S5B, ("A", "A2", "B", "B2")), (last, M.run("y", F.S5B), ("S", "S2"))):
        out.append([])
        for k in keys:
            title = "White on the side" if k.endswith("2") else "White up"
            alt = ("Left and right edges. " if table is last else "Front and back edges. ") + title
            a, way = white_half(f"s6b-{k}.svg", alt, *table[k], base)
            b, back = white_half(f"s6b-{k}-m.svg", alt, *table[k[0] + "'" + k[1:]], base)
            assert reflected(way) == back, k
            if table is first:
                title += ", near" if way[0][2] > 0 else ", far"
            out[-1].append(figure("", title, a, b))
    return out


def step6c():
    by, done, out = {r[0]: r for r in M.STEP5D}, M.where(F.S5B), []
    for k, title in (("x", "X, row 2"), ("t row 3", "T, row 3: <b><code>E</code> = middle row, like <code>D</code></b>"), ("t row 2", "T, row 2: <b><code>S</code> = middle layer behind <code>f</code>, like <code>F</code></b>")):
        shown, ways = [], []
        for key, end in ((k, ""), (k + " mirror", "-m")):
            if key not in by:
                continue
            _, tgt, src, seq = by[key]
            before = M.run(M.invert(seq), F.S5B)
            ps, pg = M.SPOT5D[src], M.SPOT5D[tgt]
            diff = {q for q in M.POSITIONS if any(before[i] != F.S5B[i] for i in M.PIECE_ST[q])}
            home = {v: h for h, v in M.where(before).items()}
            cyc = {q: done[home[q]] for q in diff}
            p = Pic()
            p.letters(before, CENTRES[1:3] + [ps], bold=[(ps,)])
            p.goal((pg,))
            circle(p, cyc, lambda q: (0, 0, 1) if q[2] == 2 else (0, 1, 0), ps, (-0.5, -3.6, -2.2) if key == "t row 3 mirror" else None)
            shown.append((seq, p.save(f"s6c-{k.replace(' ', '-')}{end}.svg", f"{title.split(': <')[0]}. {seq}.")))
            ways.append((ps, pg, cyc))
        assert len(ways) == 1 or reflected(ways[0]) == ways[1], k
        out.append(figure("", title, *shown))
    return out


PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bandaged 5x5 Cheat Sheet (black and white)</title>
<meta name="description" content="The bandaged 5x5's own steps on two pages, for a black-and-white printer (letters for colours): the long tiles up and home, the yellow centres and the small pieces.">
<meta name="print-pages" content="2">
<link rel="canonical" href="https://boaznahum.github.io/cubes-solutions/guides/bandaged-5x5/cheat-sheet-bw.html">
<link rel="icon" href="img/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../assets/style.css">
<!-- Made by tools/bandaged-5x5/bw_sheet.py: change that, not this page. -->
<style>
  .bw { --u: 11px; }
  .bw h1 small { font-size: .6em; font-weight: 600; }
  .bw section { border-top: 2px solid currentColor; margin-top: 10px; padding-top: 4px; }
  .bw h2 { display: inline; margin: 0 5px 0 0; padding: 0; border: 0; font-size: 1.05rem; }
  .bw section { line-height: 1.4; }
  .bw .say { display: inline; font-size: .9rem; }
  .bw .row { display: flex; flex-wrap: wrap; justify-content: space-around; align-items: flex-start; gap: 10px 14px; margin-top: 6px; }
  .bw .sub { border-top: 1px dashed currentColor; margin-top: 8px; padding-top: 5px; }
  .bw .s6 p { margin: 0; font-size: .9rem; } .bw .s6 p > b:first-child { font-size: 1.1em; }
  .bw .beside { display: flex; flex-wrap: wrap; align-items: flex-start; gap: 0 16px; } .bw .beside > div:first-child { flex: 1 1 16rem; } .bw .beside p + p { margin-top: 6px; }
  .bw figure { margin: 0; text-align: center; }
  .bw figure p { margin: 0; font-size: .85rem; line-height: 1.3; }
  .bw figure .t b { font-size: 1.15em; }
  .bw figure .mv code { font-weight: 700; font-size: .95rem; }
  .bw code { background: none; padding: 0; white-space: nowrap; color: inherit; }
  .bw img { display: block; width: calc(var(--w) * var(--u)); height: auto; margin: 3px auto 0; background: #fff; }
  .bw .both { display: grid; grid-template-columns: auto auto; justify-content: center; align-content: start; gap: 0 14px; }
  .bw .both .t { grid-column: 1 / -1; }
  .bw .s2 { --u: min(11px, 2.5vw); }
  .bw .key { display: inline-block; box-sizing: border-box; width: .5em; height: .95em; border: 2px solid currentColor; vertical-align: -.12em; }
  .bw .key.t { border-width: .5em .3em; }   /* no background: phones don't print it */
  .bw .title .logo { margin: 4px 0 0; background: none; }
  @media print {
    .bw { color: #000; }
    body.cheat .bw h1 { font-size: 11pt; margin: 0; } body.cheat .bw .title { margin: 0 0 .8mm; } body.cheat .bw .title .logo { margin: 0; }
    .bw section { margin-top: 1.2mm; padding-top: .4mm; border-top-width: 1pt; font-size: 7.6pt; line-height: 1.22; }
    .bw .sub { margin-top: .8mm; padding-top: .5mm; border-top-width: .7pt; break-inside: avoid; } .bw .s6 p { font-size: 7.6pt; } .bw .s6 figure p { font-size: 7pt; }
    .bw .beside { flex-wrap: nowrap; gap: 0 6mm; break-inside: avoid; } .bw .beside > div:first-child { flex: 1 1 0; }
    .bw h2 { font-size: 9.5pt; }
    .bw .say { font-size: 7.6pt; }
    .bw .row { gap: 1mm 1.5mm; margin-top: .8mm; flex-wrap: nowrap; }
    .bw .two section, .bw .row { break-inside: avoid; }   /* no forced page break: an iPhone then loses the last page */
    .bw .s2 { --u: 1.85mm; } .bw .s2 .row { margin-top: 1.4mm; }
    .bw .both { gap: 0 3mm; }
    .bw .s34 { --u: 1.68mm; }
    .bw .s6 { --u: 1.68mm; }
    .bw .key { width: .55em; } .bw .key:not(.t) { border-width: 1px; }
    .bw figure { break-inside: avoid; }
    .bw figure p { font-size: 7pt; line-height: 1.2; }
    .bw figure .mv code { font-size: 8pt; }
    .bw img { margin-top: .4mm; }
  }
</style>
</head>
<body class="cheat">
<main class="bw">
  <div class="crumb"><a href="./">← Bandaged 5x5 guide</a><button type="button" class="print-btn" onclick="window.print()">Print</button><a class="print-btn" href="cheat-sheet.html">In colour</a></div>
  <div class="title"><img class="logo" src="../assets/logo/logo-round-gray-96.png" width="30" height="30" alt=""><h1>Bandaged 5x5 <small>Letters are colours. Grey doesn't matter.</small></h1></div>
  <section>
    <h2>1. First layer, the yellow one</h2><p class="say"><b>Goal: yellow on top, its sides match the centres.</b> Like a 3x3's cross and corners, with <code>w</code>.</p>
  </section>
  <section class="s2">
    <h2>2. Long tiles up</h2><p class="say">Yellow on top. Loops, outside to inside: green (1 to 8), blue (9), grey (10, 11); side in front (<code>y</code>: like <code>U</code>); <code>Dw</code>; a tile in front, not in place yet. All marks fit: do the moves, start again with green.
    <span class="key t"></span> the tile. <span class="key"></span> it goes here: free. <b>○</b> free too. <b>●</b> a tile stands here. <b>✕</b> no tile exactly here.</p>
    @S2@
  </section>
  <div class="two s34">
  <section>
    <h2>3. Long tiles home</h2><p class="say">Yellow on top. Two swaps at once first. Else <code>y</code>: a wrong tile or its place (same side of centre) in front.</p>
    <div class="row">@S3@</div>
  </section>
  <section>
    <h2>4. Yellow centres</h2><p class="say"><code>Uw</code> until the framed spot isn't yellow. X row 4 left: <code>F'</code> … <code>F</code>. T row 3 left: <code>F'</code> … <code>F</code>, right: <code>F</code> … <code>F'</code>. End: line up.</p>
    <div class="row">@S4@</div>
  </section>
  <section>
    <h2>5. Finish the 3x3</h2><p class="say"><b>Goal: every face like a solved 3x3.</b> Yellow at the bottom. Like a 3x3, with <code>w</code>: the second layer, then the last layer, the white one.</p>
  </section>
  </div>
  <section class="s6">
    <div class="beside"><div><h2>6. Small pieces</h2><p class="say">Yellow at the bottom, white on top.</p>
    <p><b>6a. Side edges.</b> A half without white on top: <code>U</code> until its side matches the centre, that face in front. Its top colour says right or left. None on top: a wrong side half front right, the moves once.</p></div>
    <div class="row">@S6A@</div></div>
    <div class="sub"><p><b>6b, part 1. White edges, front and back.</b> A half of the front edge, now in the left or right edge. Back edge: <code>y2</code> first.</p>
    <div class="row">@S6B1@</div></div>
    <div class="sub"><p><b>6b, part 2. White edges, left and right.</b> <b><code>y</code>: they were left and right, now they are front and back.</b> A half that is home goes to the back (<code>y2</code>). None is home: any picture once, look again. Two left swapped: <code>u</code>, then 6a and 6b again.</p>
    <div class="row">@S6B2@</div></div>
    <div class="sub"><p><b>6c. Centres.</b> A top piece of the front's colour, <code>U</code> to the spot shown, the moves. Next face: <code>y</code>. End: <code>U</code> to line up.</p>
    <div class="row">@S6C@</div></div>
  </section>
</main>
<script src="../assets/zoom.js"></script>
<script src="../assets/logo.js" defer></script>
</body>
</html>
"""


def main():
    os.makedirs(os.path.join(OUT, "img", "bw"), exist_ok=True)
    s2, s3, s4, s6a, (b1, b2), s6c = step2(), step3(), step4(), step6a(), step6b(), step6c()
    page = PAGE
    rows = (s2[:2], s2[2:4], s2[4:6], s2[6:8], s2[8:])
    s2 = ['<div class="row">' + "\n".join(x) + "</div>" for x in rows]
    for key, figs in (("S2", s2), ("S3", s3), ("S4", s4), ("S6A", s6a), ("S6B1", b1), ("S6B2", b2), ("S6C", s6c)):
        page = page.replace(f"@{key}@", "\n".join(figs))
    with open(os.path.join(OUT, "cheat-sheet-bw.html"), "w") as f:
        f.write(contact.placed(page, f.name))
    print("wrote cheat-sheet-bw.html and", len(os.listdir(os.path.join(OUT, "img", "bw"))), "pictures")


if __name__ == "__main__":
    main()
