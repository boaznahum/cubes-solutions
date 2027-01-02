"""The pictures of the big cubes guide. Every cube in them is a state of model.py, so that no picture can show a wrong one.

    python3 figures.py                                  writes img/ with flat cubes: quick, to see the order of things
    python3 -B ../../tools/big-cubes/real3d_guide.py    the same with the realistic cube: run this one before a push

A picture is a row of cells, one cube each: on a phone (NAME.svg) below each other, on a computer (NAME-wide.svg) beside each other.
Pink: the piece to follow. Cyan: the place where it belongs. Grey: doesn't matter. A hidden face floats out of its own side, with its name."""
import html, json, math, os, sys
from model import CLEAN, FACES, FLIP, NAME, PAIR, Cube, flat, inverse

HERE = os.path.dirname(os.path.abspath(__file__))
LOOK = json.load(open(os.path.join(HERE, 'look.json')))
COLOUR = {k: LOOK['colours'][v] for k, v in {'U': 'yellow', 'D': 'white', 'F': 'blue', 'B': 'green', 'R': 'red', 'L': 'orange', 'grey': 'grey'}.items()}
PINK, CYAN, PURPLE = '#ff2f9e', '#00c8e0', '#7a2bd0'
EDGES = ('wing', 'midge'); ALL = ('centre', 'wing', 'midge', 'corner')
AWAY = 1.14                                             # how far a hidden face stands out, in cubes
STYLE = ('<style>text{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;fill:#1c1b19}.m{font-family:ui-monospace,Menlo,Consolas,monospace;font-weight:700;fill:%s}'
         '.q{fill:#66625a}@media screen and (prefers-color-scheme:dark){text{fill:#eceae5}.m{fill:#c79bff}.q{fill:#a9a59c}.a{stroke:#c79bff}.h{fill:#c79bff}}</style>' % PURPLE)


# ---- one cube ------------------------------------------------------------------------------------------------------------
def iso(x, y, z): return (x - z) * 0.7071, (x + z) * 0.4082 - y * 0.8165     # seen along (1, 1, 1), as the realistic cube


class Cell:
    """moves: the cube is a solved one after these. show: the kinds of pieces in colour, or a function (cube, number of a sticker) -> bool.
    pink, cyan: names of places, as in model.py ('F(2,3)', 'FL.2'). hidden: the hidden faces that matter. then: the moves to the next cell."""
    def __init__(s, n, moves='', show=ALL, pink=(), cyan=(), hidden='', text='', then='', arrows=(), front=True, go=(), bw=False, free=False):
        s.n, s.moves, s.cube = n, moves, Cube(n).play(moves)
        s.show, s.pink, s.cyan, s.hidden, s.text, s.then, s.arrows, s.front, s.go, s.bw, s.free = show, pink, cyan, hidden, text, then, arrows, front, go, bw, free
    def colour(s, i):
        c = s.cube; j = c.state[i]
        on = s.show(c, i) if callable(s.show) else c.kind(i) in s.show
        return c.colours()[i] if on else 'grey'
    def pieces(s):
        """for the realistic drawing: {piece: {direction: colour name}}"""
        names = {'U': 'yellow', 'D': 'white', 'F': 'blue', 'B': 'green', 'R': 'red', 'L': 'orange', 'grey': 'grey'}; out = {}
        for i, (p, (a, d)) in enumerate(s.cube.places): out.setdefault(p, {})[tuple(d if k == a else 0 for k in range(3))] = names[s.colour(i)]
        return out
    def box(s):
        """left, top, right, bottom, in cubes of the size 1, from the middle of the cube"""
        l, t, r, b = -0.72, -0.84, 0.72, 0.84 + (0.1 if s.front else 0)
        if 'D' in s.hidden: b = 0.84 + 0.8165 * AWAY + 0.02
        if 'L' in s.hidden: l, t = -0.7071 * (1 + AWAY) - 0.02, min(t, -0.84 - 0.02)
        if 'B' in s.hidden: r, t = 0.7071 * (1 + AWAY) + 0.02, min(t, -0.84 - 0.02)
        if set('LB') & set(s.hidden): t = -0.4082 * (1 + AWAY) - 0.43
        return l, min(t, -0.84), r, b


def sticker(n, p, f, out=0.0, inset=0.03):
    """The corners of a sticker on the paper, the cube 1 wide; out: its face has slid out of the cube so far"""
    a, d = f; u, v = [k for k in range(3) if k != a]; res = []
    for du, dv in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        q = [x / 2 for x in p]; q[a] = d * n / 2; q[u] += du * (0.5 - inset); q[v] += dv * (0.5 - inset)
        q = [x / n for x in q]; q[a] += d * out; res.append(iso(*q))
    return res


def soft(points, r):
    """A path through the points, its corners rounded by the part r of each side"""
    d = ''
    for k, (x, y) in enumerate(points):
        (a, b), (c, e) = points[k - 1], points[(k + 1) % 4]
        d += f"{'L' if d else 'M'}{x + (a - x) * r:.1f} {y + (b - y) * r:.1f}Q{x:.1f} {y:.1f} {x + (c - x) * r:.1f} {y + (e - y) * r:.1f}"
    return d + 'Z'


def body_flat(c, x, y, s):
    """The cube itself, flat; tools/big-cubes/real3d_guide.py puts a drawing of Blender in its place. x, y: its middle; s: the length of its side"""
    o = []
    hull = ' '.join(f'{x + a * s:.1f},{y + b * s:.1f}' for a, b in (iso(*(k / 2 for k in q)) for q in ((-1, 1, -1), (1, 1, -1), (1, -1, -1), (1, -1, 1), (-1, -1, 1), (-1, 1, 1))))
    o.append(f'<polygon points="{hull}" fill="#26252a" stroke="#26252a" stroke-width="2" stroke-linejoin="round"/>')
    for i, (p, f) in enumerate(c.cube.places):
        if f[1] > 0: o.append(f'<path d="{soft([(x + a * s, y + b * s) for a, b in sticker(c.n, p, f)], .14)}" fill="{COLOUR[c.colour(i)]}"/>')
    return ''.join(o)


body = body_flat
HIDDEN = {'D': 'bottom', 'L': 'left', 'B': 'back'}


LETTER = {'U': 'Y', 'D': 'W', 'F': 'B', 'B': 'G', 'R': 'R', 'L': 'O'}


def body_bw(c, x, y, s):
    """The cube for a black-and-white printer: the letter of its colour on each piece that matters, grey for the others. With its hidden faces"""
    o = []
    for i, (p, f) in enumerate(c.cube.places):
        h = next(k for k in FACES if FACES[k] == f)
        if f[1] < 0 and h not in c.hidden: continue
        q = [(x + a * s, y + b * s) for a, b in sticker(c.n, p, f, AWAY if f[1] < 0 else 0)]; k = c.colour(i)
        o.append(f'<path d="{soft(q, .14)}" fill="{"#c9c9c9" if k == "grey" else "#ffffff"}" stroke="#222222" stroke-width="1.2"/>')
        if k != 'grey':
            size = s / c.n * .58; a, b = sum(u for u, _ in q) / 4, sum(v for _, v in q) / 4
            o.append(f'<text x="{a:.1f}" y="{b + size * .36:.1f}" font-size="{size:.1f}" text-anchor="middle" style="fill:#000000;font-weight:600">{LETTER[k]}</text>')
    return ''.join(o)


def middle(c, name, beside=''):
    """Where the arrow of a place begins or ends: a sticker of it that is drawn, if it can be on the face beside"""
    see = [(h, sticker(c.n, p, f, AWAY if f[1] < 0 else 0)) for i, (p, f) in enumerate(c.cube.places) if c.cube.name(i) == name
           for h in [next(k for k in FACES if FACES[k] == f)] if f[1] > 0 or h in c.hidden]
    q = dict(see).get(beside) or see[0][1]
    return sum(a for a, _ in q) / 4, sum(b for _, b in q) / 4


def draw(c, x, y, s):
    o = []
    for h in '' if c.bw else c.hidden:                  # behind the cube
        for i, (p, f) in enumerate(c.cube.places):
            if f == FACES[h]:
                o.append(f'<path d="{soft([(x + a * s, y + b * s) for a, b in sticker(c.n, p, f, AWAY)], .14)}" fill="{COLOUR[c.colour(i)]}" stroke="#55524b" stroke-width="1"/>')
    o.append((body_bw if c.bw else body)(c, x, y, s))
    for h in c.hidden:
        a, b, turn = {'D': (-0.44 - 3 / s, 0.64 + 0.8165 * AWAY + 6 / s, 30), 'L': (-0.7071 * (0.5 + AWAY), 0.4082 * (0.5 - AWAY) + 0.36, -30), 'B': (0.7071 * (0.5 + AWAY), 0.4082 * (0.5 - AWAY) + 0.36, 30)}[h]
        px, py = x + a * s, y + b * s
        o.append(f'<text class="q" x="{px:.0f}" y="{py:.0f}" font-size="14" text-anchor="middle" transform="rotate({turn} {px:.0f} {py:.0f})">{HIDDEN[h]}</text>')
    if c.front:
        px, py = x - 0.37 * s, y + 0.695 * s
        o.append(f'<text class="q" x="{px:.0f}" y="{py:.0f}" font-size="14" text-anchor="middle" transform="rotate(30 {px:.0f} {py:.0f})">front</text>')
    for names, colour, more in ((c.cyan, '#000000' if c.bw else CYAN, ' stroke-dasharray="5 3.5"' if c.bw else ''), (c.pink, '#000000' if c.bw else PINK, '')):
        for name in names:
            hit = [(p, f) for i, (p, f) in enumerate(c.cube.places) if c.cube.name(i) == name]
            assert hit, ('no such place', c.n, name)
            seen = [(p, f) for p, f in hit if f[1] > 0 or next(k for k in FACES if FACES[k] == f) in c.hidden]
            assert seen, ('this place cannot be seen: a hidden face is missing', c.n, name)
            for p, f in seen:
                path = soft([(x + a * s, y + b * s) for a, b in sticker(c.n, p, f, AWAY if f[1] < 0 else 0, .07)], .2)
                o.append(f'<path d="{path}" fill="none" stroke="#fff" stroke-width="6.5"/><path d="{path}" fill="none" stroke="{colour}" stroke-width="4"{more}/>')
    for points in c.arrows:                             # a way through places (right, up, front), in cubes of the size 1 from the middle
        q = [(x + a * s, y + b * s) for a, b in (iso(*v) for v in points)]
        (a, b), (e, f) = q[-2:]; w = math.atan2(f - b, e - a); tip = lambda k, r: f'{e + r * math.cos(w + k):.1f},{f + r * math.sin(w + k):.1f}'
        line = 'M' + 'L'.join(f'{u:.1f} {v:.1f}' for u, v in q)
        o.append(f'<path d="{line}" fill="none" stroke="#fff" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/><polygon points="{tip(0, 17)} {tip(2.2, 15)} {tip(-2.2, 15)}" fill="#fff" stroke="#fff" stroke-width="4"/>'
                 f'<path d="{line}" fill="none" stroke="{PURPLE}" stroke-width="5.5" stroke-linejoin="round"/><polygon points="{tip(0, 15)} {tip(2.2, 12)} {tip(-2.2, 12)}" fill="{PURPLE}"/>')
    for start, end, *bow in c.go:                           # a bowed arrow from a piece to the place where it goes
        (a, b), (e, f) = [(x + u * s, y + v * s) for u, v in (middle(c, start, 'F'), middle(c, end, 'F'))]; far = math.hypot(e - a, f - b); ink = '#000000' if c.bw else PURPLE
        bow = bow[0] if bow else -.16 if 'D' in c.hidden else .16; off = s / c.n * .36      # past the word "front"; the letters on both stickers stay free
        mx, my = (a + e) / 2 + (f - b) * bow, (b + f) / 2 - (e - a) * bow; w = math.atan2(my - b, mx - a); a, b = a + off * math.cos(w), b + off * math.sin(w); w = math.atan2(f - my, e - mx)
        u, v = e - (off + 9) * math.cos(w), f - (off + 9) * math.sin(w); line = f'M{a:.1f} {b:.1f}Q{mx:.1f} {my:.1f} {u:.1f} {v:.1f}'
        tip = ' '.join(f'{u + r * math.cos(w + k):.1f},{v + r * math.sin(w + k):.1f}' for k, r in ((0, 12), (2.2, 9), (-2.2, 9)))
        o.append(f'<path d="{line}" fill="none" stroke="#fff" stroke-width="8"/><polygon points="{tip}" fill="#fff" stroke="#fff" stroke-width="5"/><path d="{line}" fill="none" stroke="{ink}" stroke-width="4"/><polygon points="{tip}" fill="{ink}"/>')
    return ''.join(o)


# ---- a picture -------------------------------------------------------------------------------------------------------------
FILES = {}


def words(text, x, y, size, width, cls=''):
    """Text in the middle, in as many lines as it needs; gives (svg, height)"""
    lines, line = [], ''
    for w in text.split():
        if line and len(line + ' ' + w) * size * (0.61 if cls == 'm' else 0.53) > width: lines.append(line); line = w
        else: line = (line + ' ' + w).strip()
    if line: lines.append(line)
    return ''.join(f'<text{f" class=\"{cls}\"" if cls else ""} x="{x:.0f}" y="{y + (k + 1) * size * 1.25 - 3:.0f}" font-size="{size}" text-anchor="middle">{html.escape(t, quote=False)}</text>' for k, t in enumerate(lines)), len(lines) * size * 1.25


def at_home(cells):
    """Every marked piece belongs at the marked place. (Not for a picture on a solved cube, and not where the hole has moved: free)"""
    for c in cells:
        if c.pink and c.cyan and not c.free:
            solved = Cube(c.n); homes = {solved.name(j) for i, j in enumerate(c.cube.state) if c.cube.name(i) in c.pink}
            assert homes == set(c.cyan), ('the marked piece belongs elsewhere', c.n, c.pink, homes, c.cyan)


def chain(name, label, cells, side=None, per_row=None, flow=True):
    """A row of cells with the moves between them. side: the length of a cube's side on a phone, in points of a picture 360 wide.
    flow: the cells follow each other, with an arrow between them on a phone"""
    at_home(cells); boxes = [c.box() for c in cells]
    l, t, r, b = min(q[0] for q in boxes), min(q[1] for q in boxes), max(q[2] for q in boxes), max(q[3] for q in boxes)
    s = side or min(170, 344 / (r - l))
    # a phone: one below the other
    y, o = 6.0, []
    for k, c in enumerate(cells):
        if c.text: w, h = words(c.text, 180, y, 16, 340); o.append(w); y += h + 6
        o.append(draw(c, 180 - (l + r) / 2 * s, y - t * s, s)); y += (b - t) * s + 8
        if k < len(cells) - 1 and not flow: y += 14
        elif k < len(cells) - 1:
            w, h = words(c.then, 195, y, 19, 290, 'm') if c.then else ('', 20)
            o.append(w); top = y + 1; y += h + 6
            o.append(f'<path class="a" d="M26 {top:.0f}V{y - 6:.0f}" stroke="{PURPLE}" stroke-width="3.5" fill="none"/><path class="h" d="M17 {y - 9:.0f}h18l-9 11z" fill="{PURPLE}"/>'); y += 8
    write(name, label, 360, y + 4, ''.join(o))
    # a computer: beside each other, in rows of per_row
    per = per_row or min(len(cells), 4 if r - l < 1.5 else 3); gap = 74 if any(c.then for c in cells) else 22
    s = min(150, (880 - gap * (per - 1)) / per / (r - l)); cw = (r - l) * s; y, o = 6.0, []
    need = max([0] + [max(len(part) for part in lines_of(c.then)) * 9.6 + 16 for c in cells[:-1] if c.then])
    gap = max(gap, need)
    if per * cw + gap * (per - 1) > 880: cw = (880 - gap * (per - 1)) / per; s = cw / (r - l)
    rows = math.ceil(len(cells) / per); s = min(s, (760 - 80 * rows) / rows / (b - t)); cw = (r - l) * s      # not higher than a computer's screen
    for start in range(0, len(cells), per):
        room = min(cw + gap * .6, 880 - (per - 1) * (cw + gap))      # so that the words of the first and the last cube stay in the picture
        row = cells[start:start + per]; high = max([words(c.text, 0, 0, 15, room)[1] for c in row if c.text] + [0])
        if start and cells[start - 1].then:             # the moves from the last cube of the row above
            last = cells[start - 1].then; o.append(f'<path class="a" d="M14 {y - 4:.0f}V{y + 12:.0f}" stroke="{PURPLE}" stroke-width="3.5"/><path class="h" d="M6 {y + 10:.0f}h16l-8 11z" fill="{PURPLE}"/><text class="m" x="32" y="{y + 14:.0f}" font-size="16">{html.escape(last, quote=False)}</text>'); y += 30
        for k, c in enumerate(row):
            x = k * (cw + gap)
            if c.text: o.append(words(c.text, x + cw / 2, y, 15, room)[0])
            o.append(draw(c, x - l * s, y + high + 6 - t * s, s))
            if c.then and k < len(row) - 1:
                my = y + high + 6 + (-t) * s; mx = x + cw + gap / 2
                parts = lines_of(c.then)
                for j, part in enumerate(parts): o.append(f'<text class="m" x="{mx:.0f}" y="{my - 14 - (len(parts) - 1 - j) * 20:.0f}" font-size="16" text-anchor="middle">{html.escape(part, quote=False)}</text>')
                o.append(f'<path class="a" d="M{mx - gap / 2 + 8:.0f} {my:.0f}H{mx + gap / 2 - 16:.0f}" stroke="{PURPLE}" stroke-width="3.5"/><path class="h" d="M{mx + gap / 2 - 18:.0f} {my - 8:.0f}v16l12 -8z" fill="{PURPLE}"/>')
        y += high + 6 + (b - t) * s + 14
    wide = per * cw + gap * (per - 1)                   # every wide picture is 880 wide, so that the cubes of all have a like size
    write(name + '-wide', label, 880, y, f'<g transform="translate({(880 - wide) / 2:.0f} 0)">{"".join(o)}</g>')


def lines_of(moves, longest=8):
    """Moves for a narrow place: at most so many letters in a line"""
    out = ['']
    for m in moves.split():
        if out[-1] and len(out[-1] + ' ' + m) > longest: out.append(m)
        else: out[-1] = (out[-1] + ' ' + m).strip()
    return out


def write(name, label, w, h, inside):
    FILES[name] = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-label="{html.escape(label)}">{STYLE}{inside}</svg>\n'


# ---- the pictures of the page ------------------------------------------------------------------------------------------------
CENTRES, PAIRED = ('centre',), ('centre', *EDGES)
C4, C5, C5M = "l' F r F' l F r' F'", "l' F r F' l F r' F'", "l' F M' F' l F M F'"


def follow(n, start, steps, piece):
    """Where the piece that is at this place at the start is after each part of the moves: a list of places"""
    c = Cube(n).play(start); i = next(i for i in range(len(c.places)) if c.name(i) == piece); mark = c.state[i]; out = [piece]
    for m in steps: c.play(m); out.append(c.name(c.state.index(mark)))
    return out


def steps(n, start, parts, piece, goal, **more):
    """Cells from the start through every part of the moves; pink goes with the piece, cyan stays at its goal until it is there"""
    way = follow(n, start, parts, piece); texts = more.pop('texts', [''] * len(way)); out = []
    for k, at in enumerate(way):
        out.append(Cell(n, ' '.join([start] + parts[:k]), pink=(at,), cyan=() if at == goal or k and not more.get('keep', 1) else (goal,), text=texts[k], then=parts[k] if k < len(parts) else '',
                        **{a: b for a, b in more.items() if a != 'keep'}))
    return out


def notation():
    chain('pieces', 'A 4x4 three times: the centre pieces in colour, the edge pieces, the corners. A 5x5 with only the fixed middle pieces in colour',
          [Cell(4, show=('centre',), text='centre pieces'), Cell(4, show=EDGES, text='edge pieces'), Cell(4, show=('corner',), text='corners'),
           Cell(5, show=lambda c, i: c.kind(i) == 'centre' and sorted(map(abs, c.places[i][0]))[:2] == [0, 0], text='5x5: the fixed middle pieces')], side=130, per_row=4, flow=False)
    def layer(n, *ks): return lambda c, i: (n + 1 - c.places[i][0][0]) // 2 in ks      # counted from the right
    def up(n, k): x = (n + 1 - 2 * k) / 2 / n; return [(x, -.42, .5), (x, .5, .5), (x, .5, -.3)]
    def down(n, k): return [(0, .5, -.4), (0, .5, .5), (0, -.32, .5)]
    chain('turns', 'Which layers turn: R the outer right one; r only the one next to it; Rw both; 3R only the third; M the middle one of a 5x5, downwards in front',
          [Cell(5, show=layer(5, 1), arrows=[up(5, 1)], text='R: the outer layer'), Cell(5, show=layer(5, 2), arrows=[up(5, 2)], text='r: only the layer next to it'),
           Cell(5, show=layer(5, 1, 2), arrows=[up(5, 1.5)], text='Rw: both together'), Cell(6, show=layer(6, 3), arrows=[up(6, 3)], text='3R: only the third, here on a 6x6'),
           Cell(5, show=layer(5, 3), arrows=[down(5, 3)], text='M: the middle layer, like L')], side=130, per_row=3, flow=False)


def story():
    sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools', 'big-cubes')); import solve_test as S, random
    h = S.Hands(4, S.mix(4, random.Random(3))); a = Cube(4); a.state = h.c.state[:]
    S.centres(h); b = Cube(4); b.state = h.c.state[:]
    S.edges(h); d = Cube(4); d.state = h.c.state[:]
    cells = [Cell(4, text=t) for t in ('mixed', 'the centres are done', 'the edges are done: now it turns like a 3x3', 'solved')]
    for c, q in zip(cells, (a, b, d)): c.cube = q; c.moves = 'mix ' + c.text
    chain('story', 'A 4x4, mixed; then with its centres done; then with its edges done; then solved', cells, side=130, per_row=4)


def part1():
    ring = ('D(2,3)', 'F(2,3)', 'D(3,3)')
    go = tuple((a, follow(4, '', [C4], a)[1]) for a in ring); assert [b for _, b in go] == [*ring[1:], ring[0]], go
    chain('three', 'A solved 4x4 with three arrows: the piece at the front left of the bottom centre goes to the upper left of the front centre, that one to the front right of the bottom centre, and that one to the first place',
          [Cell(4, pink=ring, hidden='D', go=[(*g, bow) for g, bow in zip(go, (-.1, .3, 1.9))])])
    chain('commutator', "A solved 4x4, and after each part of l' F r F' l F r' F': a white piece comes to the front, goes to the top, the column goes back, and the white piece comes back to the front",
          steps(4, '', ["l'", "F r F'", "l", "F r' F'"], 'D(2,3)', 'F(2,3)', hidden='D', free=True, texts=['the white piece to follow, and where it will go', 'it comes up, with its whole column',
                'it goes aside, to the top', 'the column goes back without it', 'it comes back: three pieces have changed places']), side=108, per_row=3)


def part2():
    chain('centres-goal', 'The goal: each side has one colour in the middle; edges and corners are grey. Left orange, back green, bottom white', [Cell(4, show=CENTRES, hidden='LBD')])
    chain('centre-row', "Before and after l' F2 l: a white row in the front centre and a blue row at the bottom change places",
          [Cell(4, inverse("l' F2 l"), CENTRES, pink=('D(2,2)', 'D(2,3)'), cyan=('F(3,2)', 'F(3,3)'), hidden='D', then="l' F2 l"), Cell(4, '', CENTRES, pink=('F(3,2)', 'F(3,3)'), hidden='D')])
    def one(name, n, seq, piece, goal, hidden='D', label=''):
        st = inverse(seq); assert follow(n, st, [seq], piece)[1] == goal
        chain(name, label or f'{n}x{n}, before and after {seq}: the blue piece goes to the hole in the front', [Cell(n, st, CENTRES, pink=(piece,), cyan=(goal,), hidden=hidden, then=seq), Cell(n, '', CENTRES, pink=(goal,), hidden=hidden)])
    one('centre-one', 4, C4, 'D(2,3)', 'F(2,3)')
    one('centre-5-corner', 5, C5, 'D(2,4)', 'F(2,4)')
    one('centre-5-middle', 5, C5M, 'D(2,3)', 'F(2,3)')
    one('centre-top', 4, "l F r' F' l' F r F'", 'U(2,2)', 'F(2,3)', '')
    quarters()
    # a blue piece at the back: x, the commutator, x', the commutator
    parts = ['x', C4, "x'", C4]; st = inverse(' '.join(parts)); c = Cube(4).play(st)
    at = next(c.name(i) for i, j in enumerate(c.state) if Cube(4).name(j) == 'F(2,3)'); assert at[0] == 'B', at
    way = follow(4, st, parts, at); assert [w[0] for w in way] == list('BDFDF'), way
    chain('centre-back', 'A blue piece at the back: x brings the back to the bottom, the commutator brings the piece to the front, x back, and now it is at the bottom',
          [Cell(4, ' '.join([st] + parts[:k]), CENTRES, pink=(way[k],), hidden='BD', text=t, then=parts[k] if k < 3 else '') for k, t in
           enumerate(['the piece is at the back', 'the whole cube turned: the back is at the bottom', 'the piece is in front', 'turned back: the piece is at the bottom. Go on as before'])], side=100, per_row=2)


def quarters():
    """Fronts from 4x4 to 7x7: in each place of the upper left quarter the two layers"""
    first, second = {2: 'l', 3: '3L'}, {2: 'r', 3: '3R'}
    def front(n, x, y, w):
        u = w / n; o = [f'<text x="{x + w / 2:.0f}" y="{y - 8:.0f}" font-size="16" text-anchor="middle">{n}x{n}, front</text><rect x="{x - 2}" y="{y - 2}" width="{w + 4}" height="{w + 4}" rx="4" fill="#26252a"/>']
        for a in range(1, n + 1):
            for k in range(1, n + 1):
                hole = 2 <= a <= n // 2 and 2 <= k <= (n + 1) // 2; inner = 1 < a < n and 1 < k < n
                o.append(f'<rect x="{x + (a - 1) * u + 1.2:.1f}" y="{y + (k - 1) * u + 1.2:.1f}" width="{u - 2.4:.1f}" height="{u - 2.4:.1f}" rx="{u * .14:.1f}" fill="{"#fff" if hole else COLOUR["F"] if inner else COLOUR["grey"]}"/>')
                if hole:
                    two = second[k] if 2 * k != n + 1 else "M'"
                    for j, t in enumerate((first[a], two)):
                        o.append(f'<text x="{x + (a - .5) * u:.1f}" y="{y + (k - 1) * u + u * (.45 + .38 * j):.1f}" font-size="{u * .36:.1f}" text-anchor="middle" style="fill:{("#c2126f", "#0a6c86")[j]};font-weight:700;font-family:ui-monospace,Menlo,Consolas,monospace">{t}</text>')
        return ''.join(o)
    label = 'The front of a 4x4, 5x5, 6x6 and 7x7. In each place of the upper left quarter of the centre: the layer that turns first and the layer that turns second'
    write('quarters', label, 360, 1324, ''.join(front(n, 30, 30 + k * 330, 300) for k, n in enumerate((4, 5, 6, 7))))
    write('quarters-wide', label, 880, 246, ''.join(front(n, 6 + k * 221, 30, 206) for k, n in enumerate((4, 5, 6, 7))))


def pairs(name, n, seqs, piece, goal, hidden='L', texts=None, label='', per_row=None, hole=None):
    """The moves from a cube on which they finish the edge at front left"""
    st = inverse(' '.join(seqs)); assert follow(n, st, seqs, piece)[-1] == goal, (name, follow(n, st, seqs, piece))
    cells = steps(n, st, seqs, piece, goal, show=PAIRED, hidden=hidden, texts=texts or [''] * (len(seqs) + 1))
    for k, place in (hole or {}).items(): cells[k].cyan, cells[k].free = place, True     # the hole has moved with its layer
    chain(name, label, cells, per_row=per_row)
    return Cube(n).play(st)


def part3():
    chain('edges-goal', 'The goal: the pieces of each edge match; the corners are grey', [Cell(4, show=PAIRED, hidden='LBD')])
    chain('edge-bring', "The edge with the missing piece is at the top back. After U R' it is at the front right; the edge at front left has stayed",
          steps(4, inverse(f"U R' {PAIR}"), ['U', "R'"], 'UB.2', 'FL.2', show=PAIRED, hidden='LB'), per_row=2)
    pairs('edge-pair', 4, ['d', FLIP, "d'"], 'FR.3', 'FL.2', texts=['the piece at the front right, and its place', 'slice: the hole is next to the piece', 'flip: the edge at the front right is turned round', 'slice back: the piece is in its place'],
          label="4x4: before, and after each part of d, R F' U R' F, d'", per_row=2, hole={1: ('FR.2',), 2: ()})
    chain('edge-flip', "4x4, before and after R F' U R' F: the edge at the front right is turned round, and the colours in front are the same",
          [Cell(4, inverse(f'{FLIP} {PAIR}'), PAIRED, pink=('FR.2',), cyan=('FL.2',), hidden='L', then=FLIP), Cell(4, inverse(PAIR), PAIRED, pink=('FR.3',), cyan=('FL.2',), hidden='L')])
    for name, n, k, s in (('edge-5-d', 5, 2, 'd'), ('edge-5-u', 5, 4, "u'"), ('edge-6-3d', 6, 3, '3D'), ('edge-7-3u', 7, 5, "3U'")):
        seq = f'{s} {FLIP} {inverse(s)}'
        pairs(name, n, [seq], f'FR.{n + 1 - k}', f'FL.{k}', label=f'{n}x{n}, before and after {seq}')
    seqs = [PAIR, FLIP, f"u' {FLIP} u"]
    c = pairs('edge-inside', 5, seqs, 'FL.2', 'FL.4', texts=['the piece is in the left edge itself, turned round', 'it has come out, to the front right', 'turned round: now the colours in front are the same', 'in its place'],
              label='5x5: the missing piece is in the left edge itself. Once the sequence, then the flip, then the sequence again', per_row=2)
    see = lambda e: {NAME[f]: c.colours()[i] for i, (p, f) in enumerate(c.places) if c.name(i) == e}
    assert see('FL.2') == {'F': see('FL')['L'], 'L': see('FL')['F']}, 'the piece must be turned round'
    seq = "U R U' l' U R' U' l"; three = ('UF.2', 'FR.3', 'UB.2')
    chain('edge-three', "4x4, solved, and after U R U' l' U R' U' l: the piece from the top front is at the front right, two others have moved on",
          [Cell(4, '', PAIRED, pink=three[:1], cyan=three[1:2], hidden='B', then=seq, free=True), Cell(4, seq, PAIRED, pink=three[1:2], hidden='B')])


def part4():
    chain('last-goal', 'The goal: the last two edges match too, so all twelve do; the corners are grey', [Cell(4, show=PAIRED, hidden='L')])
    pairs('last-two', 4, [FLIP, PAIR], 'FR.2', 'FL.2', texts=['two edges are open, and the colours in front are different', 'now they are the same', 'both edges are done'],
          label="4x4, two edges open: first the flip alone, then d R F' U R' F d'. Both edges are done")
    low = f"u' {FLIP} u"; st = inverse(f'{PAIR} {low}'); assert Cube(5).play(st).broken() == ['FL', 'FR']
    for a, b, s in (('FR.4', 'FL.2', st), ('FR.2', 'FL.4', f'{st} {PAIR}')): assert follow(5, s, [PAIR if a == 'FR.4' else low], a)[1] == b
    chain('last-two-5', f"5x5, two edges open, the colours in front are the same: first {PAIR}, then {low}. Both edges are done",
          [Cell(5, st, PAIRED, pink=('FR.4',), cyan=('FL.2',), hidden='L', text='the upper piece first', then=PAIR),
           Cell(5, f'{st} {PAIR}', PAIRED, pink=('FR.2',), cyan=('FL.4',), hidden='L', text='then the lower one', then=low), Cell(5, '', PAIRED, hidden='L', text='both edges are done')])


def wrong(n, moves):
    """The edge pieces that don't match the middle piece of their edge (an odd cube)"""
    c = Cube(n).play(moves); col = c.colours(); see = {}
    for i, (p, f) in enumerate(c.places):
        if c.kind(i) in EDGES: see.setdefault(c.name(i), {})[f] = col[i]
    return tuple(sorted(k for k in see if '.' in k and see[k] != see[k[:2]]))


def part5():
    chain('flipped-goal', 'The goal: all edges match; the corners are grey', [Cell(5, show=PAIRED, hidden='BD')])
    simple = "r' U2 r' U2 r' U2 r' U2 r'"
    chain('flipped', "5x5: one edge left at the top front, its two outer pieces turned round. After r' U2 four times and r', four edges are open",
          [Cell(5, CLEAN, PAIRED, pink=('UF.2', 'UF.4'), hidden='BD', text='the last open edge', then=simple),
           Cell(5, f'{CLEAN} {simple}', PAIRED, pink=wrong(5, f'{CLEAN} {simple}'), hidden='BD', text='four edges are open: pair them again')])
    assert wrong(5, CLEAN) == ('UF.2', 'UF.4')
    assert Cube(5).play(f'{CLEAN} {simple}').broken() == ['DB', 'DF', 'UB', 'UF'] and Cube(5).play(CLEAN).broken() == ['UF']
    chain('flipped-clean', '5x5: the long sequence turns only the two outer pieces; everything else stays',
          [Cell(5, CLEAN, PAIRED, pink=('UF.2', 'UF.4'), then=CLEAN), Cell(5, '', PAIRED, pink=('UF.2', 'UF.4'))])


def part6():
    chain('sizes', 'The centres in colour on a 4x4, 5x5, 6x6 and 7x7', [Cell(n, show=CENTRES, text=f'{n}x{n}') for n in (4, 5, 6, 7)], side=120, per_row=4, flow=False)


def sheets():
    """The pictures of the two cheat sheets: one cube for each sequence, as it is before the moves"""
    def one(name, n, seq, pink, cyan, show=CENTRES, hidden='D', label='', start=None):
        st = inverse(seq) if start is None else start
        if cyan: assert [follow(n, st, [seq], a)[1] for a in pink] == list(cyan), (name, [follow(n, st, [seq], a) for a in pink])
        for bw in (False, True):
            two = lambda c, i: c.kind(i) == 'centre' or c.kind(i) in EDGES and c.name(i)[:2] in ('FL', 'FR')      # fewer letters: only the two edges
            c = Cell(n, st, two if bw and hidden == 'L' else show, pink=pink, cyan=cyan, hidden=hidden, go=tuple(zip(pink, cyan)), bw=bw); at_home([c]); l, t, r, b = c.box(); s = 150
            write(('bw/' if bw else 'cheat-') + name, label, (r - l) * s + 8, (b - t) * s + 8, draw(c, 4 - l * s, 4 - t * s, s))
    go = ': the marked piece goes to the marked place in front'
    one('row', 4, "l' F2 l", ('D(2,2)', 'D(2,3)'), ('F(3,3)', 'F(3,2)'), label='4x4: a row at the bottom goes to the front')
    one('one', 4, C4, ('D(2,3)',), ('F(2,3)',), label='4x4, from the bottom' + go)
    one('middle', 5, C5M, ('D(2,3)',), ('F(2,3)',), label='5x5, from the bottom' + go)
    one('top', 4, "l F r' F' l' F r F'", ('U(2,2)',), ('F(2,3)',), hidden='', label='4x4, from the top' + go)
    one('flip', 4, FLIP, ('FR.2',), (), PAIRED, 'L', '4x4: the edge at the front right has other colours in front than the one at the front left', inverse(f'{FLIP} {PAIR}'))
    for name, n, k, s in (('pair', 4, 2, 'd'), ('low', 5, 4, "u'"), ('third', 6, 3, '3D')):
        one(name, n, f'{s} {FLIP} {inverse(s)}', (f'FR.{n + 1 - k}',), (f'FL.{k}',), PAIRED, 'L', f'{n}x{n}: the marked piece goes from the front right to the front left')
    one('last', 5, CLEAN, ('UF.2', 'UF.4'), (), PAIRED, '', '5x5: one edge left, at the top front; the two pieces next to the corners are turned round', CLEAN)


def icon():
    c = Cell(4, C4); o = body_flat(c, 32, 32, 36)
    FILES['icon'] = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">{o}</svg>\n'


PICTURES = (icon, notation, story, part1, part2, part3, part4, part5, part6, sheets)


def main(folder=os.path.join(HERE, 'img')):
    os.makedirs(os.path.join(folder, 'bw'), exist_ok=True)
    for f in PICTURES: f()
    for name, svg in FILES.items():
        with open(os.path.join(folder, name + '.svg'), 'w', encoding='utf-8') as out: out.write(svg)
    print(len(FILES), 'pictures in', os.path.relpath(folder))


if __name__ == '__main__': main(*sys.argv[1:2])
