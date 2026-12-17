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


def draw(f, s, ox, oy, sc, hot=(), track=(), dark=False):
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


def panel(f, s, cx, cy, size, hot=(), track=(), dark=False, labels=True):
    """Draw s centred in a box of size x size around (cx, cy), with "front" and
    "right" under the faces that point that way (lower left, lower right)."""
    x0, x1, y0, y1 = extent(s)
    sc = size / 9.0
    draw(f, s, cx - (x0 + x1) / 2 * sc, cy - (y0 + y1) / 2 * sc, sc, hot, track, dark)
    if labels:
        yb = cy + (y1 - y0) / 2 * sc + 4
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


def fig_steps():
    s = M.solved()
    logo_block = ('big', True, False, True)
    b2 = M.applied(s, M.ALG1)
    before_after('step2.svg', "Step 2: the logo block (orange) is on the front, diagonal to the small cubes; "
                 "after Algorithm 1 it is on top, next to the signature",
                 [(b2, M.ALG1, '', (logo_block,), 'Algorithm 1')])
    corner = ('small', (1, 1, 1))
    b3 = M.applied(s, ' '.join([M.ALG1] * 4))
    before_after('step3.svg', "Step 3: the small corner (orange) is turned the wrong way; "
                 "Algorithm 1 twice turns it so its colours match the edges",
                 [(b3, M.ALG1 + ' ' + M.ALG1, '', (corner,), 'Algorithm 1, twice')])
    b4 = M.applied(s, M.ALG2 + ' ' + M.ALG2)
    before_after('step4.svg', "Step 4: the small corner and edges are turned round from the centres; "
                 "Algorithm 2 cycles them into place",
                 [(b4, M.ALG2, '', (), 'Algorithm 2')])
    b5 = M.applied(s, M.ALG3)
    before_after('step5.svg', "Step 5: two small edges on the front are flipped; Algorithm 3 flips them back",
                 [(b5, M.ALG3, '', (), 'Algorithm 3')])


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
    """Step 3 helpers: a map of the 7 small cubes (corner, edges, centres), and
    the goal next to a 'not yet' example (Boaz: "can't you just give a map")."""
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
    f.save('step3-map.svg')

    bad = M.applied(s0, ' '.join([M.ALG1] * 4))
    good = M.applied(s0, M.ALG2 + ' ' + M.ALG2)
    assert not M.corner_matches_edges(bad)
    assert M.corner_matches_edges(good) and not M.corner_matches_centres(good)
    c = M.colours(good)
    match = [at(good, e) for e in M.EDGES.values()
             if all(c.get((e, d)) == c.get((M.CORNER, d)) for d in M.faces_of(e))]
    size, cw = 250, 300
    f = Fig(cw * 2 + 20, size + 80, "Step 3. Left, not yet: no small edge has the corner's colours. "
            "Right, the goal: the edges next to the corner show the same colours as the corner, on the same sides")
    for i, (t, s, tr) in enumerate([("Not yet: no edge matches", bad, [at(bad, M.CORNER)]),
                                    ("Goal: edges match the corner", good, [at(good, M.CORNER)] + match)]):
        x0 = 10 + i * cw
        f.text(x0 + cw / 2, 26, t, size=18, bold=True)
        panel(f, s, x0 + cw / 2, 40 + size / 2, size, track=tuple(tr))
    f.save('step3-goal.svg')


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
    fig_steps()
    fig_icon()
