"""Draw the pictures for the Meffert's Pocket Cube page into img/*.svg, from model.py.

Run:  python3 figures.py
Every picture is drawn from a model state, seen from the front, right and above:
the front face is lower left ("front" under it), the right face lower right.
In the Step 1 cases the bottom layer of four big blocks is darker.
Pieces that moved get a thick outline; the piece the reader tracks gets an
orange one. M marks Meffert's logo, J Justin's signature.
"""
import math
import os

import model as M

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")

STYLE = """<style>
.ink{fill:#1f1f1c}.muted{fill:#6b6a64}.body{fill:#1d1d21}.seam{stroke:#000;fill:none}
.hot{stroke:#1f1f1c;fill:none}.track{stroke:#f08a24;fill:none}.arrow{stroke:#1f62c8;fill:none}.head{fill:#1f62c8}
.mono{font-family:ui-monospace,SFMono-Regular,Menlo,monospace}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){
.ink{fill:#ecebe6}.muted{fill:#a6a49b}.hot{stroke:#ecebe6}
.arrow{stroke:#8fb6f0}.head{fill:#8fb6f0}}
</style>"""
GREY = "#bdbab2"   # stickers that don't matter yet in a step (as in the Skewb guide)
HEX = {"P": "#6a2bb0", "D": "#3b2a55", "Y": "#f2d21b", "G": "#8fd13a", "B": "#2f6fd0"}
C30, S30 = math.cos(math.radians(30)), 0.5
DIRS = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]   # faces seen: right, top, front


class Fig:
    def __init__(self, w, h, label):
        self.w, self.h, self.label, self.p = w, h, label, []

    def text(self, x, y, s, size=16, bold=False, cls="ink", mono=False):
        b = ' font-weight="600"' if bold else ""
        c = cls + (" mono" if mono else "")
        self.p.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}"{b} class="{c}" '
                      f'text-anchor="middle">{s}</text>')

    def arrow(self, x0, y, x1):
        self.p.append(f'<path d="M{x0:.0f},{y:.0f} L{x1-12:.0f},{y:.0f}" class="arrow" stroke-width="5"/>'
                      f'<path d="M{x1:.0f},{y:.0f} L{x1-16:.0f},{y-10:.0f} L{x1-16:.0f},{y+10:.0f} Z" class="head"/>')

    def save(self, name):
        with open(os.path.join(OUT, name), "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
                    f'aria-label="{self.label}">{STYLE}\n' + "\n".join(self.p) + "\n</svg>\n")
        print("wrote img/" + name)


def proj(v):
    x, y, z = v
    return (x - z) * C30, (x + z) * S30 - y


# ------------------------------------------------------------------ geometry from the model
def pieces(s):
    """[(key, lo corner, size)] for the 7 big blocks and the small cubies (not the core)."""
    out = []
    for k, cubies in M.BLOCKS.items():
        if k[0] == 'big':
            c = M.block_centre([s.pos[h] for h in cubies])
            out.append((k, tuple(x - 1 for x in c), 2))
        elif k[1] != (0, 0, 0):
            p = s.pos[k[1]]
            out.append((k, tuple(x - 0.5 for x in p), 1))
    return out


def voxels(s):
    vox = {}
    for k, lo, n in pieces(s):
        for d in [(i, j, l) for i in range(n) for j in range(n) for l in range(n)]:
            vox[tuple(round(lo[a] + d[a] + 0.5) for a in range(3))] = (k, lo, n)
    return vox


def stickers(s):
    """{(piece key, facing dir): colour or mark} for the pocket colours and the logos."""
    out = {}
    for (slot, d), c in M.colours(s).items():
        key = next(k for k, cs in M.BLOCKS.items() if any(s.pos[h] == slot for h in cs))
        out[(key, d)] = c
    return out


def draw(f, s, ox, oy, sc, hot=(), track=(), dark=False, grey=()):
    vox = voxels(s)
    st = stickers(s)
    low = bottom_layer(s) if dark else set()
    marks = []
    order = sorted(vox, key=lambda v: (v[0] + v[1] + v[2], v[1]))
    for v in order:
        k, lo, n = vox[v]
        for d in DIRS:
            nb = tuple(v[a] + d[a] for a in range(3))
            if nb in vox:
                continue
            a = d.index(1)
            u_ax, w_ax = [i for i in range(3) if i != a]
            fc = [v[i] - 0.5 for i in range(3)]
            fc[a] = v[a] + 0.5

            def P(du, dw, fc=fc, u_ax=u_ax, w_ax=w_ax):
                q = list(fc)
                q[u_ax] += du
                q[w_ax] += dw
                x, y = proj(q)
                return ox + x * sc, oy + y * sc

            def poly(pp, attrs):
                f.p.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pp) + f'" {attrs}/>')

            poly([P(0, 0), P(1, 0), P(1, 1), P(0, 1)], 'class="body"')
            # sticker part inside this cell; the piece's face spans n x n cells
            m = 0.13
            u0, w0 = v[u_ax] - 0.5 - lo[u_ax], v[w_ax] - 0.5 - lo[w_ax]
            e = 0.04   # overlap inside a big face, so no seam shows between cells
            a0, a1 = max(m, u0 - e), min(n - m, u0 + 1 + e)
            b0, b1 = max(m, w0 - e), min(n - m, w0 + 1 + e)
            col = None
            if k[0] == 'big':
                col = HEX['D'] if k in low else HEX['P']
            else:
                c = st.get((k, d))
                col = HEX.get(c) if c else None
                if col and k in grey:
                    col = GREY
            if col and a1 > a0 and b1 > b0:
                poly([P(a0 - u0, b0 - w0), P(a1 - u0, b0 - w0), P(a1 - u0, b1 - w0), P(a0 - u0, b1 - w0)],
                     f'fill="{col}" stroke="{col}" stroke-width="{0.03 * sc:.2f}"')
            mark = st.get((k, d))
            if mark in ('logo', 'sign') and (u0, w0) == (n / 2 - 1, n / 2 - 1):
                x, y = P(1, 1)
                marks.append((x, y, mark))
            cls = 'track' if k in track else 'hot' if k in hot else None
            if cls:
                w = 0.09 * sc if cls == 'track' else 0.07 * sc
                segs = []
                if u0 == 0: segs.append((P(0, 0), P(0, 1)))
                if u0 == n - 1: segs.append((P(1, 0), P(1, 1)))
                if w0 == 0: segs.append((P(0, 0), P(1, 0)))
                if w0 == n - 1: segs.append((P(0, 1), P(1, 1)))
                for (x0, y0), (x1, y1) in segs:
                    f.p.append(f'<path d="M{x0:.1f},{y0:.1f} L{x1:.1f},{y1:.1f}" class="{cls}" '
                               f'stroke-width="{w:.1f}" stroke-linecap="round"/>')
    for x, y, mark in marks:
        txt = 'M' if mark == 'logo' else 'J'
        colr = '#f2d21b' if mark == 'logo' else '#ffffff'
        f.p.append(f'<text x="{x:.1f}" y="{y + 0.33 * sc:.1f}" font-size="{0.95 * sc:.0f}" '
                   f'font-weight="700" fill="{colr}" text-anchor="middle"'
                   f'{" font-style=\"italic\"" if mark == "sign" else ""}>{txt}</text>')


def extent(s):
    pts = [proj(tuple(v[a] + c[a] for a in range(3)))
           for v in voxels(s) for c in [(i, j, l) for i in (-.5, .5) for j in (-.5, .5) for l in (-.5, .5)]]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return min(xs), max(xs), min(ys), max(ys)


def bottom_layer(s):
    """The big blocks in the lowest layer (drawn darker in Step 1)."""
    cs = {k: M.block_centre([s.pos[h] for h in M.BLOCKS[k]]) for k in M.BIG}
    low = min(c[1] for c in cs.values())
    return {k for k, c in cs.items() if c[1] == low}


CLIPS = [0]


def panel(f, s, cx, cy, size, hot=(), track=(), dark=False, labels=True, grey=(), zoom=1, scale=1):
    """Draw s centred in a box of size x size around (cx, cy), with "front" and
    "right" under the faces that point that way (lower left, lower right).
    zoom > 1 (cube shape only): close up on the small cubes at the near corner,
    cut to the box."""
    x0, x1, y0, y1 = extent(s)
    sc = size / 9.0 * zoom * scale   # scale: bigger, whole puzzle still in view
    if zoom != 1:
        CLIPS[0] += 1
        cid = f'clip{CLIPS[0]}'
        f.p.append(f'<clipPath id="{cid}"><rect x="{cx - size / 2:.1f}" y="{cy - size / 2:.1f}" '
                   f'width="{size:.1f}" height="{size:.1f}" rx="12"/></clipPath><g clip-path="url(#{cid})">')
    dy = 0.12 * size if zoom != 1 else 0     # close up: show the top (M and J) whole
    draw(f, s, cx - (x0 + x1) / 2 * sc, cy + dy - (y0 + y1) / 2 * sc, sc, hot, track, dark, grey)
    if zoom != 1:
        f.p.append('</g>')
    if labels:
        yb = cy + (y1 - y0) / 2 * sc + 4 if zoom == 1 else cy + size / 2 + 16
        f.text(cx - 0.27 * size, yb, 'front', size=13, cls='muted')
        f.text(cx + 0.27 * size, yb, 'right', size=13, cls='muted')


def moved(a, b):
    """Pieces whose place or turn differs between a and b."""
    out = set()
    for k, cubies in M.BLOCKS.items():
        if k[0] == 'small' and k[1] == (0, 0, 0):
            continue
        if any(a.pos[h] != b.pos[h] for h in cubies) or \
                (k[0] == 'small' and M.colours(a) != M.colours(b) and
                 any(a.rot[h] != b.rot[h] for h in cubies) and
                 {kk: v for kk, v in M.colours(a).items() if kk[0] == a.pos[cubies[0]]} !=
                 {kk: v for kk, v in M.colours(b).items() if kk[0] == b.pos[cubies[0]]}):
            out.add(k)
    return out


def before_after(name, label, rows, size=230, dark=False):
    """rows: [(before, seq, title)]; after = before + seq. Draws before -> after."""
    w = 2 * size + 90
    h = len(rows) * (size + 76) + 10
    f = Fig(w, h, label)
    for i, row in enumerate(rows):
        b, seq, title = row[:3]
        track = row[3] if len(row) > 3 else ()
        shown = row[4] if len(row) > 4 else seq
        a = M.applied(b, seq)
        hot = moved(b, a) - set(track)
        y = 10 + i * (size + 76)
        if title:
            f.text(w / 2, y + 22, title, size=18, bold=True)
        panel(f, b, size / 2 + 10, y + 40 + size / 2, size, hot, track, dark)
        f.arrow(size + 20, y + 40 + size / 2, size + 70)
        panel(f, a, size * 1.5 + 80, y + 40 + size / 2, size, hot, track, dark)
        f.text(w / 2, y + size + 66, shown, size=15, mono=shown == seq)
    f.save(name)


# ------------------------------------------------------------------ the pictures
def fig_hold():
    s = M.solved()
    r = M.applied(s, 'R')
    f = Fig(520, 312, "The puzzle solved, seen from the front, right and above, with the small cubes "
                      "at the top front right; then the same after R: the right half has turned and sticks out")
    panel(f, s, 130, 150, 240)
    f.text(130, 300, 'solved', size=16)
    hot = moved(s, r)
    panel(f, r, 390, 150, 240, hot)
    f.text(390, 300, 'after R', size=16, mono=True)
    f.arrow(240, 150, 280)
    f.save('hold.svg')


def fig_cases():
    for case, pair in M.CASES.items():
        rows = []
        for hand, alg in zip('LR', pair):
            s = M.case_start(case, hand)
            rows.append((s, alg, ('Left hand' if hand == 'L' else 'Right hand')))
        after = 'Case 1' if case == 3 else 'the cube shape'
        before_after(f'case-{case}.svg',
                     f'Step 1, Case {case}: the shape before, and {after} after, for the left-hand and the right-hand version',
                     rows, dark=True)


def at(s, slot):
    """The small piece sitting in slot."""
    return ('small', next(h for h in M.SLOTS if s.pos[h] == slot))


def matching_edges(s):
    """The small edges that show the corner's colours on their faces (Step 3)."""
    c = M.colours(s)
    return [at(s, e) for e in M.EDGES.values()
            if all(c.get((e, d)) == c.get((M.CORNER, d)) for d in M.faces_of(e))]


ZOOM = 1.6     # Steps 3-5 are about the small cubes: draw them close up
SMALL = [M.CORNER] + list(M.EDGES.values()) + M.CENTRES
# Steps 2-5: what is grey (doesn't matter yet), what is orange (tracked), and the
# words for each case's moves. Every example comes from M.step_examples().
STEP_DRAW = {
    2: dict(grey=SMALL, track=lambda s: [('big', True, False, True)]),
    3: dict(grey=M.CENTRES, track=lambda s: [at(s, M.CORNER)] + matching_edges(s)),
    # Step 4: the edge that matched in Step 3 stays orange with the corner (they
    # move together); the other edges are grey (Step 5). Boaz: "Step 4 start from the goal of 3?"
    4: dict(grey=lambda s: [e for e in M.EDGES.values() if at(s, e) not in matching_edges(s)],
            track=lambda s: [at(s, M.CORNER)] + matching_edges(s)),
    5: dict(grey=[], track=lambda s: [at(s, M.EDGES[n]) for n in M.flipped(s)]),
}
MOVE_WORDS = {
    M.STEP2['F']: ['Algorithm 1'],
    M.STEP2['R']: ["y' x', then Algorithm 1,", "then x y"],
    M.ALG1 + ' ' + M.ALG1: ['Algorithm 1, twice'],
    ' '.join([M.ALG1] * 4): ['Algorithm 1, four times'],
    M.ALG2: ['Algorithm 2'],
    M.ALG2 + ' ' + M.ALG2: ['Algorithm 2, twice'],
    M.STEP5[('FR', 'UF')]: ['Algorithm 3'],
    M.STEP5[('UF', 'UR')]: ["y' x', then Algorithm 3,", "then x y"],
    M.STEP5[('FR', 'UR')]: ["x y, then Algorithm 3,", "then y' x'"],
}


def fig_steps():
    """For each of Steps 2-5: stepN-goal.svg (the goal, pieces that don't matter
    yet grey) and stepN-cases.svg (each case before -> after, with its moves)."""
    ex = M.step_examples()
    size = 220
    for step, rows in ex.items():
        d = STEP_DRAW[step]
        grey = lambda s: {at(s, p) for p in (d['grey'](s) if callable(d['grey']) else d['grey'])}
        goal = [r for r in rows if not r[2]][0]
        cases = [r for r in rows if r[2]]
        # goal: the 'nothing to do' example
        f = Fig(size + 40, size + 80, f"Step {step} goal: {goal[0]}. Grey: pieces that don't matter yet")
        f.text(size / 2 + 20, 24, 'Goal', size=18, bold=True)
        z = 1 if step == 2 else ZOOM
        panel(f, goal[1], size / 2 + 20, 40 + size / 2, size, track=d['track'](goal[1]), grey=grey(goal[1]), zoom=z)
        if step == 5:       # Steps 2-4: their A-B-C pictures show the goal
            f.save(f'step{step}-goal.svg')
        w = 2 * size + 90
        rh = size + 120
        f = Fig(w, len(cases) * rh + 10,
                f"Step {step}, every case: before, the moves, after. Grey: pieces that don't matter yet; "
                "orange: the piece to look at")
        for i, (name, b, m) in enumerate(cases):
            a = M.applied(b, m)
            y = 10 + i * rh
            f.text(w / 2, y + 22, name, size=18, bold=True)
            tr_b = d['track'](b) if step != 5 else d['track'](b)
            tr_a = d['track'](a) if step != 5 else tr_b
            z = 1 if step == 2 else ZOOM
            panel(f, b, size / 2 + 10, y + 40 + size / 2, size, track=tr_b, grey=grey(b), zoom=z)
            f.arrow(size + 20, y + 40 + size / 2, size + 70)
            panel(f, a, size * 1.5 + 80, y + 40 + size / 2, size, track=tr_a, grey=grey(a), zoom=z)
            for n, line in enumerate(MOVE_WORDS[m]):
                f.text(w / 2, y + size + 76 + n * 20, line, size=16, bold=True)
        pass   # Steps 2-5 case pictures: fig_step2_cases ... fig_step5_cases


def top_view(f, s, cx, cy, size):
    """Look straight down: front at the bottom of the picture, right on the right.
    Dark: the bottom layer. Purple: big blocks above it. Light: big blocks that
    stick out past the bottom layer. Small cubes show their top colour."""
    ps = pieces(s)
    low = bottom_layer(s)
    foot = set()
    for k, lo, n in ps:
        if k in low:
            foot |= {(lo[0] + i, lo[2] + j) for i in range(2) for j in range(2)}
    xs = [lo[0] for k, lo, n in ps] + [lo[0] + n for k, lo, n in ps]
    zs = [lo[2] for k, lo, n in ps] + [lo[2] + n for k, lo, n in ps]
    sc = size / 7.0
    ox = cx - (min(xs) + max(xs)) / 2 * sc
    oy = cy - (min(zs) + max(zs)) / 2 * sc
    st = stickers(s)
    for k, lo, n in sorted(ps, key=lambda p: (p[1][1] + p[2], p[2])):
        x, z = ox + lo[0] * sc, oy + lo[2] * sc
        if k[0] == 'big':
            out = any((lo[0] + i, lo[2] + j) not in foot for i in range(2) for j in range(2))
            col = HEX['D'] if k in low else '#c7b3e6' if out else HEX['P']
        else:
            col = '#9a978f'   # small cube: any colour, so grey
        m = 0.06 * sc
        f.p.append(f'<rect x="{x + m:.1f}" y="{z + m:.1f}" width="{n * sc - 2 * m:.1f}" height="{n * sc - 2 * m:.1f}" '
                   f'rx="{0.12 * sc:.1f}" fill="{col}" stroke="#111" stroke-width="{0.08 * sc:.1f}"/>')
    fx = [a for a, b in foot]
    fz = [b for a, b in foot]
    f.p.append(f'<rect x="{ox + min(fx) * sc:.1f}" y="{oy + min(fz) * sc:.1f}" width="{(max(fx) + 1 - min(fx)) * sc:.1f}" '
               f'height="{(max(fz) + 1 - min(fz)) * sc:.1f}" fill="none" stroke="#f08a24" stroke-width="2.5" stroke-dasharray="7 5"/>')
    f.text(cx, cy + (max(zs) - min(zs)) / 2 * sc + 18, 'front', size=13, cls='muted')


def sticking_out(s):
    """Big blocks above the bottom layer that reach past its outline."""
    ps, low, foot = pieces(s), bottom_layer(s), set()
    for k, lo, n in ps:
        if k in low:
            foot |= {(lo[0] + i, lo[2] + j) for i in range(2) for j in range(2)}
    return [k for k, lo, n in ps if k[0] == 'big' and k not in low
            and any((lo[0] + i, lo[2] + j) not in foot for i in range(2) for j in range(2))]


def move_lines(auf, alg):
    """The text under a Step 1 picture: the top turn first, then the case's moves.
    Long moves (Case 1) go on two lines."""
    lines = []
    if alg:
        w = alg.split(' ')
        lines = [alg] if len(alg) <= 24 else [' '.join(w[:len(w) // 2]), ' '.join(w[len(w) // 2:])]
    if auf and alg:
        lines = [f"first {auf}, then"] + lines
    elif auf:
        lines = [auf]
    return lines


def fig_case_overview():
    """Every shape with a flat bottom layer, with what to do: one chart per case
    (cases-1.svg ... cases-5.svg, and cases-0.svg for only the top turned).
    Two columns (left hand, right hand), one row per sub-case. One chart per case
    so that a tapped (zoomed) chart is not too tall to read."""
    for case in M.CASES:
        for hand in 'LR':
            assert len(sticking_out(M.case_start(case, hand))) == (2 if case in (2, 5) else 1)
    size, cw, rh = 200, 250, 305
    for case in [0] + list(M.CASES):
        if case:
            cells = [(r, j, i, hand) for i in range(4) for r, (j, hand) in [(i, (0, 'L'))]] + \
                    [(i, 1, i, 'R') for i in range(4)]
        else:
            cells = [(k // 2, k % 2, k, 'L') for k in range(len(M.sub_cases(0, 'L')))]
        nrows = max(c[0] for c in cells) + 1
        what = (f"Case {case}: sub-cases a to d, left hand and right hand" if case
                else "The cube with only the top turned")
        f = Fig(2 * cw + 20, nrows * rh + 10,
                what + ", each with the moves to do. Front lower left, right lower right, bottom layer dark")
        for r, j, i, hand in cells:
            auf, s = M.sub_cases(case, hand)[i]
            alg = M.CASES[case]['LR'.index(hand)] if case else ''
            x0, y0 = 10 + j * cw, 10 + r * rh
            if case:
                name = f'{case}{"abcd"[i]} · {"left" if hand == "L" else "right"} hand'
            else:
                name = 'only the top turned'
            f.text(x0 + cw / 2, y0 + 18, name, size=16, bold=True)
            panel(f, s, x0 + cw / 2, y0 + 24 + size / 2, size, dark=True)
            for n, line in enumerate(move_lines(auf, alg)):
                f.text(x0 + cw / 2, y0 + size + 50 + n * 17, line, size=13, mono=True)
        f.save(f'cases-{case}.svg')


def fig_sub_cases():
    """Each case with its top half turned: what you may see, and what to do."""
    size, cw = 210, 255
    for case in [0] + list(M.CASES):
        hands = 'LR' if case else 'L'
        cols = [[(a, s) for a, s in M.sub_cases(case, h) if a] for h in hands]
        nrow = max(len(c) for c in cols)
        f = Fig(cw * len(hands) + 20, nrow * (size + 100) + 40,
                f"Case {case} with the top half turned (b, c, d), with the top turn to do first" if case else
                "The cube with only the top half turned: turn the top back")
        for j, h in enumerate(hands):
            x0 = 10 + j * cw
            if case:
                f.text(x0 + cw / 2, 26, 'Left hand' if h == 'L' else 'Right hand', size=17, bold=True)
            alg = M.CASES[case]['LR'.index(h)] if case else ''
            for i, (auf, s) in enumerate(cols[j]):
                y0 = 40 + i * (size + 100)
                f.text(x0 + 18, y0 + 22, f'{case}{"bcd"[i]}' if case else '', size=16, bold=True)
                panel(f, s, x0 + cw / 2, y0 + size / 2 + 6, size, dark=True)
                for n, line in enumerate(move_lines(auf, alg)):
                    f.text(x0 + cw / 2, y0 + size + 46 + n * 18, line, size=14, mono=True)
        f.save(f'case-{case}-sub.svg')


def fig_step3_help():
    """A map of the 7 small cubes: corner, edges, centres (Boaz: "can't you just give a map")."""
    s0 = M.solved()

    def at(s, slot):
        return ('small', next(h for h in M.SLOTS if s.pos[h] == slot))

    corner = at(s0, M.CORNER)
    edges = [at(s0, e) for e in M.EDGES.values()]
    centres = [at(s0, p) for p in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]]
    size, cw = 230, 270
    f = Fig(cw + 20, 3 * (size + 60) + 10, "Map of the small cubes at the top front right: "
                 "1. the small corner, 2. the 3 small edges next to it, 3. the 3 small centres, each in orange")
    for i, (t, tr) in enumerate([("1. the small corner", [corner]),
                                 ("2. the 3 small edges", edges),
                                 ("3. the 3 small centres", centres)]):
        y0 = i * (size + 60)
        f.text(10 + cw / 2, y0 + 26, t, size=17, bold=True)
        panel(f, s0, 10 + cw / 2, y0 + 40 + size / 2, size, track=tuple(tr))
    f.save('small-cubes.svg')



def fig_flow():
    """Steps 2-5 at a glance: one scramble after each step, orange = what the step fixed."""
    ex = M.step_examples()
    s2, s3, s4, s5 = ex[2][0][1], ex[3][0][1], ex[4][0][1], ex[5][0][1]
    s6 = M.solved()
    assert M.applied(s2, ex[2][0][2]) is not None
    cells = [("Start", s2, [], 1, ["logo on the front"]),
             ("After Step 2", s3, [('big', True, False, True)], 1, ["logo on top"]),
             ("After Step 3", s4, [at(s4, M.CORNER)] + matching_edges(s4), ZOOM, ["corner matches an edge"]),
             ("After Step 4", s5, [at(s5, M.CORNER)] + matching_edges(s5), ZOOM, ["corner also matches", "the centres"]),
             ("After Step 5", s6, [], ZOOM, ["solved"])]
    size, cw, rh = 220, 260, 330
    f = Fig(2 * cw + 20, 3 * rh + 10,
            "Steps 2 to 5 at a glance, one puzzle: start with the logo on the front; after Step 2 the logo is on top; "
            "after Step 3 the small corner matches an edge; after Step 4 the corner and that edge also match the centres; "
            "after Step 5 it is solved. Orange: what the step fixed")
    for i, (t, s, tr, z, words) in enumerate(cells):
        x0 = 10 + (i % 2) * cw if i < 4 else 10 + cw / 2
        y0 = 10 + (i // 2) * rh
        f.text(x0 + cw / 2, y0 + 22, t, size=18, bold=True)
        panel(f, s, x0 + cw / 2, y0 + 40 + size / 2, size, track=tuple(tr), zoom=z)
        for n, w in enumerate(words):
            f.text(x0 + cw / 2, y0 + size + 76 + n * 20, w, size=16)
    f.save('flow.svg')


def fig_does():
    """Steps 3-5: what each algorithm does, one before -> after each, nothing grey,
    so the reader sees what moves and what stays (Boaz: "explain what the
    algorithm does, then you don't need to explain all the cases")."""
    ex = M.step_examples()
    rows = {
        3: (ex[3][0][1], M.ALG1 + ' ' + M.ALG1, "What Algorithm 1 twice does",
            lambda s: [at(s, M.CORNER)],
            ["It turns only the corner:", "front → top, right → front, top → right"]),
    }
    size = 220
    w = 2 * size + 90
    for step, (b, alg, title, track, words) in rows.items():
        a = M.applied(b, alg)
        f = Fig(w, size + 140, title + ", close up: before and after. " + " ".join(words))
        f.text(w / 2, 24, title, size=18, bold=True)
        panel(f, b, size / 2 + 10, 40 + size / 2, size, track=track(b), zoom=ZOOM)
        f.arrow(size + 20, 40 + size / 2, size + 70)
        panel(f, a, size * 1.5 + 80, 40 + size / 2, size, track=track(b), zoom=ZOOM)
        for n, line in enumerate(words):
            f.text(w / 2, size + 92 + n * 22, line, size=16, bold=n == 0)
        f.save(f'step{step}-does.svg')


def turn_arrow(f, s, cx, cy, size, axis):
    """A curved arrow drawn on the puzzle in panel(f, s, cx, cy, size), showing
    the whole-puzzle turn x (axis 0, like R: front goes up) or y (axis 1, like U:
    front goes left). Same placement as panel()."""
    x0, x1, y0, y1 = extent(s)
    sc = size / 9.0
    ox, oy = cx - (x0 + x1) / 2 * sc, cy - (y0 + y1) / 2 * sc
    lo, hi, mid, r = -2.5, 1.5, -0.5, 1.6
    pts = []
    for k in range(41):
        if axis == 0:     # on the right face, round the x axis: +z (front) -> +y (top)
            a = math.radians(-50 + 175 * k / 40)
            q = (hi + 0.02, mid + r * math.sin(a), mid + r * math.cos(a))
        else:             # on the top face, round the y axis: +z (front) -> -x (left)
            a = math.radians(55 - 190 * k / 40)
            q = (mid + r * math.sin(a), hi + 0.02, mid + r * math.cos(a))
        X, Y = proj(q)
        pts.append((ox + X * sc, oy + Y * sc))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts[:-3])
    f.p.append(f'<path d="{d}" class="arrow" stroke-width="8" fill="none" stroke-linecap="round"/>')
    (ax, ay), (bx, by) = pts[-6], pts[-1]
    L = math.hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / L, (by - ay) / L
    w = 15
    f.p.append(f'<path d="M{bx + ux * 4:.1f},{by + uy * 4:.1f} L{bx - ux * 18 - uy * w:.1f},{by - uy * 18 + ux * w:.1f} '
               f'L{bx - ux * 18 + uy * w:.1f},{by - uy * 18 - ux * w:.1f} Z" class="head"/>')


def fig_xy():
    """What x and y do (Boaz: "help with x y, no one remembers what it is, draw it").
    Whole-puzzle turns; x y together brings the right face to the front and keeps
    the small cubes at the top front right."""
    s = M.solved()
    rows = [("x: turn the whole puzzle like R", "x", 0, ["The front goes up to the top."]),
            ("y: turn the whole puzzle like U", "y", 1, ["The front goes to the left."]),
            ("x y: first x, then y", "x y", None,
             ["The right face comes to the front.", "Small cubes: back at the top front right."])]
    size = 220
    w = 2 * size + 90
    rh = size + 130
    f = Fig(w, len(rows) * rh + 10,
            "Whole-puzzle turns. x: turn the whole puzzle like R, the front goes up. "
            "y: turn it like U, the front goes to the left. x y: the right face comes to the front, "
            "and the small cubes are back at the top front right. y' x' turns it back")
    for i, (title, mv, axis, words) in enumerate(rows):
        y = 10 + i * rh
        a = M.applied(s, mv)
        f.text(w / 2, y + 22, title, size=18, bold=True)
        panel(f, s, size / 2 + 10, y + 40 + size / 2, size)
        if axis is not None:
            turn_arrow(f, s, size / 2 + 10, y + 40 + size / 2, size, axis)
        f.arrow(size + 20, y + 40 + size / 2, size + 70)
        panel(f, a, size * 1.5 + 80, y + 40 + size / 2, size)
        for n, line in enumerate(words):
            f.text(w / 2, y + size + 76 + n * 20, line, size=16)
    f.save('xy-turns.svg')


def fig_step5_right():
    """Step 5, case C (flipped edges on the right), picture by picture: x, y, Algorithm 3,
    y' x' (Boaz: "x y put the small corner in a different location, draw it").
    The start is Boaz's puzzle from his photo (2026-12-17)."""
    name, b, m = M.step_examples()[5][2]
    assert name == 'Flipped edges on the right' and m == "x y " + M.ALG3 + " y' x'"
    tr = (at(b, M.EDGES['UR']), at(b, M.EDGES['FR']))
    steps = [("Start: case C", b), ("1. after x", M.applied(b, "x")),
             ("2. after x y", M.applied(b, "x y")),
             ("3. after Algorithm 3", M.applied(b, "x y " + M.ALG3)),
             ("4. after y' x': solved", M.applied(b, m))]
    assert M.looks_solved(steps[-1][1])
    notes = [["the two flipped edges", "are on the right face"],
             ["small cubes at the", "top back right"],
             ["small cubes back at the top front right,", "J on the right; flipped edges in front"],
             ["the front edges are flipped back"],
             ["J and M on top again"]]
    size, cw, rh = 220, 260, 350
    f = Fig(2 * cw + 20, 3 * rh + 10,
            "Step 5, flipped edges on the right, picture by picture: start; after x the small cubes are at the top "
            "back right; after x y they are back at the top front right with J on the right and the flipped edges "
            "in front; Algorithm 3 flips them; y' x' turns the puzzle back: solved. Orange: the two flipped edges")
    for i, ((title, s), words) in enumerate(zip(steps, notes)):
        x0 = 10 + (i % 2) * cw if i < 4 else 10 + cw / 2
        y0 = 10 + (i // 2) * rh
        f.text(x0 + cw / 2, y0 + 22, title, size=17, bold=True)
        panel(f, s, x0 + cw / 2, y0 + 40 + size / 2, size, track=tr)
        for n, w in enumerate(words):
            f.text(x0 + cw / 2, y0 + size + 76 + n * 19, w, size=14)
    f.save('step5-right.svg')


def fig_step5_cases():
    """Step 5: the only 3 puzzles you can have (A, B, C), close up, with the moves
    under each. The reader matches the picture, no words to decode (Boaz: "No! I
    don't understand" to "two edges share one face"; he chose this, 2026-12-17)."""
    words = {"Flipped edges on the front": "Algorithm 3",
             "Flipped edges on top": "y' x', Algorithm 3, x y",
             "Flipped edges on the right": "x y, Algorithm 3, y' x'"}
    rows = [r for r in M.step_examples()[5] if r[2]]
    assert [r[0] for r in rows] == list(words)
    for name, b, m in rows:
        assert m.replace(M.ALG3, 'Algorithm 3').split() == words[name].replace(',', '').split()
    size, cw = 230, 270
    f = Fig(cw * 3 + 20, size + 120,
            "Step 5: the only three puzzles you can have, close up, J and M on top. A: do Algorithm 3. "
            "B: y' x', Algorithm 3, x y. C: x y, Algorithm 3, y' x'. Orange: the two wrong edges")
    for i, (name, b, m) in enumerate(rows):
        x0 = 10 + i * cw
        tr = [at(b, M.EDGES[n]) for n in M.flipped(b)]
        f.text(x0 + cw / 2, 30, "ABC"[i], size=28, bold=True)
        panel(f, b, x0 + cw / 2, 46 + size / 2, size, track=tuple(tr), zoom=ZOOM)
        f.text(x0 + cw / 2, size + 92, words[name], size=17, bold=True)
    f.save('step5-cases.svg')


def fig_step4_cases():
    """Step 4: the only 3 things the corner can show, A, B, C, with the moves.
    Only the corner matters (the edges are grey: they differ from puzzle to
    puzzle). model.check_method checks the yellow rule on all 108 positions."""
    ex = {r[0]: r for r in M.step_examples()[4]}
    rows = [(ex['Corner one turn off'], "Algorithm 2", "yellow on the right"),
            (ex['Corner two turns off'], "Algorithm 2, twice", "yellow on the front"),
            (ex['Corner matches the centres'], "nothing: go to Step 5", "yellow on top")]
    Y = {"yellow on the right": (1, 0, 0), "yellow on the front": (0, 0, 1), "yellow on top": (0, 1, 0)}
    for (name, b, m), mv, where in rows:
        assert M.colours(b)[(M.CORNER, Y[where])] == 'Y', name
    size, cw = 230, 270
    f = Fig(cw * 3 + 20, size + 150,
            "Step 4: look only at the small corner. A: yellow on the right, do Algorithm 2. B: yellow on the front, "
            "do Algorithm 2 twice. C: yellow on top, nothing to do, go to Step 5. The edges are grey")
    for i, ((name, b, m), mv, where) in enumerate(rows):
        x0 = 10 + i * cw
        grey = {at(b, e) for e in M.EDGES.values()}
        f.text(x0 + cw / 2, 30, "ABC"[i], size=28, bold=True)
        panel(f, b, x0 + cw / 2, 46 + size / 2, size, track=(at(b, M.CORNER),), grey=grey, zoom=ZOOM)
        f.text(x0 + cw / 2, size + 92, where, size=16)
        f.text(x0 + cw / 2, size + 116, mv, size=17, bold=True)
    f.save('step4-cases.svg')


def fig_step3_cases():
    """Step 3 as pictures to match: A, B, C = done, the match on each edge it can
    be on (corner and that edge in colour, the rest grey); D = no edge matches:
    Algorithm 1 twice, look again. There is no one-piece rule for how many times
    (model: the matching edge and the count both vary), so the pictures show
    when to stop."""
    done = M.step3_done_examples()
    names = {'UF': 'the top front edge', 'UR': 'the top right edge', 'FR': 'the front right edge'}
    nomatch = M.step_examples()[3][0][1]
    assert not M.corner_matches_edges(nomatch)
    size, cw, rh = 220, 260, 350
    f = Fig(2 * cw + 20, 2 * rh + 10,
            "Step 3: look at the small corner and the 3 edges next to it. A: the corner matches the top front edge, "
            "B: the top right edge, C: the front right edge; then Step 3 is done. D: no edge matches; do Algorithm 1 "
            "twice and look again")
    cells = [(n, done[n]) for n in ('UF', 'UR', 'FR')] + [(None, nomatch)]
    for i, (n, s) in enumerate(cells):
        x0, y0 = 10 + (i % 2) * cw, 10 + (i // 2) * rh
        f.text(x0 + cw / 2, y0 + 30, "ABCD"[i], size=28, bold=True)
        if n:
            keep = {at(s, M.CORNER), at(s, M.EDGES[n])}
            grey = {at(s, p) for p in SMALL} - keep
            panel(f, s, x0 + cw / 2, y0 + 46 + size / 2, size, track=tuple(keep), grey=grey, zoom=ZOOM)
            lines = [("matches " + names[n], False), ("done: go to Step 4", True)]
        else:
            grey = {at(s, p) for p in M.CENTRES}
            panel(f, s, x0 + cw / 2, y0 + 46 + size / 2, size, track=(at(s, M.CORNER),), grey=grey, zoom=ZOOM)
            lines = [("no edge matches", False), ("Algorithm 1 twice, look again", True)]
        for k, (line, bold) in enumerate(lines):
            f.text(x0 + cw / 2, y0 + size + 92 + k * 24, line, size=15 if not bold else 16, bold=bold)
    f.save('step3-cases.svg')


def fig_step2_cases():
    """Step 2 as pictures to match: where the logo M is. A: on the front,
    Algorithm 1. B: on the right, y' x', Algorithm 1, x y. C: on top, done.
    The small cubes are grey (they don't matter here)."""
    ex = {r[0]: r for r in M.step_examples()[2]}
    rows = [(ex['Logo on the front'], "on the front", "Algorithm 1"),
            (ex['Logo on the right'], "on the right", "y' x', Algorithm 1, x y"),
            (ex['Logo on top'], "on top", "done: go to Step 3")]
    face = {"on the front": 'F', "on the right": 'R', "on top": 'U'}
    for (name, b, m), where, mv in rows:
        assert M.logo_face(b) == face[where] and M.STEP2[face[where]] == m, name
    size, cw = 230, 290
    f = Fig(cw * 3 + 20, size + 160,
            "Step 2: where is the logo M? A: on the front, do Algorithm 1. B: on the right, do y' x', Algorithm 1, "
            "x y. C: on top, next to J, nothing to do, go to Step 3. The small cubes are grey")
    for i, ((name, b, m), where, mv) in enumerate(rows):
        x0 = 10 + i * cw
        grey = {at(b, p) for p in SMALL}
        f.text(x0 + cw / 2, 30, "ABC"[i], size=28, bold=True)
        panel(f, b, x0 + cw / 2, 60 + size / 2, size, track=(('big', True, False, True),), grey=grey, scale=1.2)
        f.text(x0 + cw / 2, size + 116, "logo " + where, size=16)
        f.text(x0 + cw / 2, size + 140, mv, size=17, bold=True)
    f.save('step2-cases.svg')


def fig_icon():
    f = Fig(64, 64, "Meffert's Pocket Cube")
    s = M.solved()
    panel(f, s, 32, 32, 62, labels=False)
    f.save('icon.svg')


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    fig_hold()
    fig_cases()
    fig_case_overview()
    fig_sub_cases()
    fig_step3_help()
    fig_flow()
    fig_xy()
    fig_step5_right()
    fig_step5_cases()
    fig_step4_cases()
    fig_step3_cases()
    fig_step2_cases()
    fig_steps()
    fig_icon()
