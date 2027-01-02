"""The pictures of the 4x4 guide, every state from the model.

    python3 figures.py [NAME ...]                                  flat cubes, a second: to try a layout. Never commit these
    python3 -B ../../tools/4x4/real3d_guide.py [NAME ...]          the same pictures with the realistic cube: these go on the page

NAME.svg is for a phone, 360 wide; NAME-wide.svg, where there is one, for a computer and paper. Grey doesn't matter. Pink, and cyan for a
second one: the pair or piece of which the page speaks. Purple arrows: where a piece goes. The icon is a solved 4x4 with the top front pair flipped, drawn as the one of the big cubes."""
import importlib.util, json, math, os, sys
from model import CORNERS, DIAGONAL, FLIP, FLIPPED, FLIPPED_LONG, HERE, NEIGHBOURS, PAIR, SWAP, big, cube as played, flat, inverse

OUT = os.path.join(HERE, 'img')
LOOK = json.load(open(os.path.join(HERE, '../big-cubes/look.json')))
HEX = LOOK['colours']
SIDE = {'U': 'yellow', 'D': 'white', 'F': 'blue', 'B': 'green', 'R': 'red', 'L': 'orange'}
VIEW = [(0, 1, 0), (0, 0, 1), (1, 0, 0)]
HIDDEN = {'left': (-1, 0, 0), 'back': (0, 0, -1), 'bottom': (0, -1, 0)}
FAR = 1.583                 # how far out a hidden face floats, in cubes: as in the 3x3 guide, just clear of the cube
NAME_AT = {'left': (1, 2.55), 'back': (-1, 2.55), 'bottom': (-2.35, 1.8)}      # the name of a hidden face, from its middle, as in the 3x3 guide
C30 = math.cos(math.radians(30))
PINK, CYAN, PURPLE = '#ff2bd6', '#19c8f5', '#8f35e6'
BW = False                  # True while a picture of the black-and-white sheet is drawn: letters for colours, a dashed line for cyan
LETTER = {'yellow': 'Y', 'white': 'W', 'blue': 'B', 'green': 'G', 'red': 'R', 'orange': 'O'}
STYLE = """<style>
.ln{stroke:#1f1f1c}.ink{fill:#1f1f1c}.muted{fill:#6b6a64}.arrow{stroke:#1f62c8;fill:none}.head{fill:#1f62c8}.rule{stroke:#c9c7c0}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){.ink{fill:#ecebe6}.muted{fill:#a6a49b}.arrow{stroke:#8fb6f0}.head{fill:#8fb6f0}.rule{stroke:#55534c}}
</style>"""
STYLE_BW = STYLE.split('@media')[0].replace('#6b6a64', '#1f1f1c') + '</style>'         # that sheet is white in the dark too


def load(name, path, model=None):
    """A file of another guide. model: what its "from model import ..." means, in place of the model of this folder."""
    mine = sys.modules['model']; sys.modules['model'] = model or mine
    try:
        spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, path)); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    finally: sys.modules['model'] = mine
    return m


class Fig:
    def __init__(s, w, h, label): s.w, s.h, s.label, s.p = w, h, label, []
    def text(s, x, y, t, size=15, cls='ink', bold=False, mono=False):
        s.p.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" class="{cls}" text-anchor="middle"' + (' font-weight="600"' if bold else '')
                   + (' style="font-family:ui-monospace,SFMono-Regular,Menlo,monospace"' if mono else '') + f'>{t}</text>')
    def arrow(s, x0, y0, x1, y1):
        """From the state before to the one after"""
        d = math.hypot(x1 - x0, y1 - y0); u, v = (x1 - x0) / d, (y1 - y0) / d; bx, by = x1 - 16 * u, y1 - 16 * v
        s.p.append(f'<path d="M{x0},{y0} L{bx + 4 * u:.1f},{by + 4 * v:.1f}" class="arrow" stroke-width="5"/>'
                   f'<path d="M{x1},{y1} L{bx - 10 * v:.1f},{by + 10 * u:.1f} L{bx + 10 * v:.1f},{by - 10 * u:.1f} Z" class="head"/>')
    def save(s, name):
        with open(os.path.join(OUT, name), 'w') as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w:.0f} {s.h:.0f}" role="img" aria-label="{s.label}">{STYLE_BW if BW else STYLE}' + '\n'.join(s.p) + '</svg>\n')
        print('img/' + name, flush=True)


# ---- the cube from the front and right ---------------------------------------------------------------------------------
def proj(v, ox, oy, s):
    """A point (right, up, front) of the cube, a piece 1 wide, on the paper; (ox, oy): its middle, s: the size of a piece"""
    x, y, z = v; return ox + (x - z) * C30 * s, oy + ((x + z) / 2 - y) * s


def polygon(f, points, more): f.p.append('<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in points) + f'" {more}/>')


def fills(c, grey, hidden):
    """What can be seen: ((small cube, direction, colour name), ...)"""
    ways = VIEW + [HIDDEN[h] for h in hidden]; out = []
    for (p, (axis, sign)), colour, j in zip(c.places, c.colours(), c.state):
        way = tuple(sign if k == axis else 0 for k in range(3))
        if way in ways: out.append((p, way, 'grey' if grey(c, c.places[j], p) else SIDE[colour]))
    return tuple(out)


def draw(f, n, seen, hidden, ox, oy, s):
    """The cube itself, flat. real3d_guide.py puts the realistic one in the place of this."""
    for p, way, colour in seen:
        i = next(k for k in range(3) if way[k]); u, v = [k for k in range(3) if k != i]; far = n * FAR if way not in VIEW else n / 2; pts = []
        for du, dv in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            q = [x / 2 for x in p]; q[i] = way[i] * far; q[u] += du * .47; q[v] += dv * .47; pts.append(proj(q, ox, oy, s))
        polygon(f, pts, f'fill="{HEX[colour]}" class="ln" stroke-width="1"')


def draw_bw(f, n, seen, hidden, ox, oy, s):
    """The same cube for a black-and-white printer: white with the letter of its colour, or grey"""
    for p, way, colour in seen:
        i = next(k for k in range(3) if way[k]); u, v = [k for k in range(3) if k != i]; far = n * FAR if way not in VIEW else n / 2; pts = []
        for du, dv in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            q = [x / 2 for x in p]; q[i] = way[i] * far; q[u] += du * .48; q[v] += dv * .48; pts.append(proj(q, ox, oy, s))
        polygon(f, pts, f'fill="{"#c9c9c9" if colour == "grey" else "#ffffff"}" stroke="#222222" stroke-width="1" stroke-linejoin="round"')
        if colour != 'grey': letter(f, sum(x for x, _ in pts) / 4, sum(y for _, y in pts) / 4, colour, .62 * s)


def letter(f, x, y, colour, size): f.p.append(f'<text x="{x:.1f}" y="{y + .36 * size:.1f}" font-size="{size:.1f}" text-anchor="middle" style="fill:#000000;font-weight:600">{LETTER[colour]}</text>')


def whole(f, c, ox, oy, s, grey=lambda c, home, here: False, hidden=(), pink=(), cyan=(), front=True):
    """A cube with its hidden faces, their names, "front", and the pairs ('UF') or pieces (a small cube) in pink and in cyan."""
    n = c.n; (draw_bw if BW else draw)(f, n, fills(c, grey, hidden), hidden, ox, oy, s); small = 13 if s > 18 else 11
    for h in hidden:
        x, y = proj([k * n * FAR for k in HIDDEN[h]], ox, oy, s); dx, dy = NAME_AT[h]; f.text(x + dx * s, y + dy * s + 5, h, small, 'muted')
    x, y = proj((0, -n / 2, n / 2), ox, oy, s); f.text(x - .55 * s, y + .55 * s + 9, 'front', small, 'muted')
    for what, colour in ((pink, PINK), (cyan, CYAN)):
        for w in what: outline(f, w, n, ox, oy, s, hidden, colour)


EDGES = 'UF UB UL UR DF DB DL DR FL FR BL BR'.split()


def pair(name, n=4):
    """'UF' -> the small cubes of this pair (on a 3x3: of this edge)"""
    at = [0, 0, 0]
    for x in name: at[big.FACES[x][0]] = big.FACES[x][1] * (n - 1)
    along = at.index(0); return [tuple(v if k == along else at[k] for k in range(3)) for v in range(3 - n, n - 2, 2)]


def outline(f, what, n, ox, oy, s, hidden, colour=PINK):
    """Round a pair ('UF'), or round one piece (a small cube), wherever it is seen: on the cube itself, its sides together, and on a hidden face"""
    cubes = pair(what, n) if isinstance(what, str) else [what]; p = cubes[0]; h = n / 2
    ways = [tuple((1 if p[k] > 0 else -1) if k == i else 0 for k in range(3)) for i in range(3) if abs(p[i]) == n - 1]
    span = [(min(q[k] for q in cubes) / 2 - .5, max(q[k] for q in cubes) / 2 + .5) for k in range(3)]; shapes = []
    def side(way, far):                      # the corners of this side of it, in a row round it
        i = next(k for k in range(3) if way[k]); u, v = [k for k in range(3) if k != i]; out = []
        for a, b in ((0, 0), (1, 0), (1, 1), (0, 1)):
            q = [0, 0, 0]; q[i] = way[i] * far; q[u], q[v] = span[u][a], span[v][b]; out.append(tuple(q))
        return out
    seen = [w for w in ways if w in VIEW]
    if len(seen) == 2:                       # one line round both sides: without the edge that they share
        a, b = side(seen[0], h), side(seen[1], h); both = [q for q in a if q in b]
        k = next(k for k in range(4) if a[k] in both and a[(k + 1) % 4] in both); m = b.index(a[k]); turn = 1 if b[(m + 1) % 4] not in both else -1
        shapes.append([a[(k + 1 + t) % 4] for t in range(4)] + [b[(m + turn * t) % 4] for t in (1, 2)])
    else: shapes += [side(w, h) for w in seen]
    shapes += [side(w, n * FAR) for w in ways if w in [HIDDEN[x] for x in hidden]]
    thin = .6 if BW else .72 if s < 18 else 1
    for pts in shapes:
        for c, w in (('#ffffff', 6.5), ('#000000' if BW else colour, 4)):
            dash = ' stroke-dasharray="5 3.5"' if BW and w == 4 and colour == CYAN else ''
            polygon(f, [proj(q, ox, oy, s) for q in pts], f'fill="none" stroke="{c}" stroke-width="{w * thin:.1f}" stroke-linejoin="round"{dash}')


def way_arrow(f, a, b, w=5, bow=0.0, both=False):
    """Purple, from a to b on the paper; bow: how far its middle is pulled to the left of a -> b; both: a head at each end. As in the 3x3 guide."""
    (x0, y0), (x1, y1) = a, b; d = math.hypot(x1 - x0, y1 - y0); qx, qy = (x0 + x1) / 2 + (y1 - y0) / d * bow, (y0 + y1) / 2 - (x1 - x0) / d * bow
    hl, heads, ends, ink = 2.7 * w, [], [a, b], '#000000' if BW else PURPLE
    for i in (0, 1) if both else (1,):
        x, y = ends[i]; t = math.atan2(y - qy, x - qx)
        heads.append('M' + ' L'.join(f'{x + k * math.cos(t + e):.1f},{y + k * math.sin(t + e):.1f}' for k, e in ((0, 0), (hl, 2.6), (hl, -2.6))) + ' Z')
        ends[i] = x - .75 * hl * math.cos(t), y - .75 * hl * math.sin(t)
    line = f'<path d="M{ends[0][0]:.1f},{ends[0][1]:.1f} Q{qx:.1f},{qy:.1f} {ends[1][0]:.1f},{ends[1][1]:.1f}" fill="none" stroke-linecap="round" '
    f.p.append(line + f'stroke="#ffffff" stroke-width="{w + 3}"/>' + ''.join(f'<path d="{h}" fill="#ffffff" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"/>' for h in heads)
               + line + f'stroke="{ink}" stroke-width="{w}"/>' + ''.join(f'<path d="{h}" fill="{ink}"/>' for h in heads))


def middle(p, way, n, ox, oy, s, far=None):
    """The middle of one side of a small cube on the paper"""
    q = [x / 2 for x in p]; i = next(k for k in range(3) if way[k]); q[i] = way[i] * (far or n / 2); return proj(q, ox, oy, s)


def now(c, home):
    """Where the piece that began at this small cube is now"""
    return next(p for (p, _), j in zip(c.places, c.state) if c.places[j][0] == home)


def goes(c, a, b):
    """Stops when a pair that is marked at a and drawn with an arrow to b does not go there."""
    at = {now(c, p) for p in pair(a)}; assert at == set(pair(b)), (a, b, at)


def kind(home): return sum(abs(x) == 3 for x in home[0])                  # 1 centre piece, 2 edge piece, 3 corner
def only_centres(c, home, here): return kind(home) != 1
def no_top_corners(c, home, here): return kind(home) == 3 and home[0][1] == 3


# ---- the top from above ------------------------------------------------------------------------------------------------
def above_4x4(c):
    """(column, row) -> is it yellow; 'F0' ... the row of the sides: (side, number from the left or from the back) -> yellow. Corners left out."""
    top, rim = {}, {}
    for (p, (axis, sign)), colour in zip(c.places, c.colours()):
        if p[1] != 3: continue
        col, row = (p[0] + 3) // 2, (p[2] + 3) // 2; corner = abs(p[0]) == abs(p[2]) == 3; yellow = colour == 'U' and not corner
        if axis == 1: top[col, row] = yellow
        else: rim[{(2, 1): 'F', (2, -1): 'B', (0, 1): 'R', (0, -1): 'L'}[axis, sign], row if axis == 0 else col] = yellow
    return 4, top, rim


def above_3x3(T, st):
    top, rim = {}, {}
    for x in (-1, 0, 1):
        for z in (-1, 0, 1):
            p = (x, 1, z); corner = x and z; yellow = lambda n: not corner and T.col(st, p, n) == 'yellow'; top[x + 1, z + 1] = yellow((0, 1, 0))
            for n, side, k in (((0, 0, 1), 'F', x + 1), ((0, 0, -1), 'B', x + 1), ((1, 0, 0), 'R', z + 1), ((-1, 0, 0), 'L', z + 1)):
                if n in T.normals(p): rim[side, k] = yellow(n)
    return 3, top, rim


def above(f, view, x, y, size):
    """The yellow alone, or all colours; the top row of each side lies round the top. (x, y): the top left corner of the yellow side"""
    n, top, rim = view; c = size / n; g = 15 if BW else 9
    def box(x, y, w, h, yellow):
        colour = yellow if isinstance(yellow, str) else 'yellow' if yellow else 'grey'; fill = HEX[colour] if not BW else '#c9c9c9' if colour == 'grey' else '#ffffff'
        f.p.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3" fill="{fill}" class="ln" stroke-width="1.1"/>')
        if BW and colour != 'grey': letter(f, x + w / 2, y + h / 2, colour, min(.55 * max(w, h), .9 * min(w, h)))
    for (i, j), yellow in top.items(): box(x + i * c + 1, y + j * c + 1, c - 2, c - 2, yellow)
    for (side, k), yellow in rim.items():
        if side in 'FB': box(x + k * c + 1, y + size + 3 if side == 'F' else y - 3 - g, c - 2, g, yellow)
        else: box(x + size + 3 if side == 'R' else x - 3 - g, y + k * c + 1, g, c - 2, yellow)


def above_colours(c):
    """The same for any cube, with all colours: for the corners"""
    n, top, rim = c.n, {}, {}
    for (p, (axis, sign)), colour in zip(c.places, c.colours()):
        if p[1] != n - 1: continue
        col, row = (p[0] + n - 1) // 2, (p[2] + n - 1) // 2
        if axis == 1: top[col, row] = SIDE[colour]
        else: rim[{(2, 1): 'F', (2, -1): 'B', (0, 1): 'R', (0, -1): 'L'}[axis, sign], row if axis == 0 else col] = SIDE[colour]
    return n, top, rim


def corner_ways(f, c, x, y, size):
    """On a view from above: an arrow for each corner that isn't in its place, from where it is to its place. Two that change places: one arrow."""
    cell = size / c.n; spot = lambda name: (x + (cell / 2 if 'L' in name else size - cell / 2), y + (cell / 2 if 'B' in name else size - cell / 2))
    m = {here: home for here, home in c.moved()['corner'].items() if home != 'turned'}; mid = (x + size / 2, y + size / 2)
    for here, home in m.items():
        two = m.get(home) == here
        if two and here > home: continue
        a, b = spot(here), spot(home); out = (b[1] - a[1]) * ((a[0] + b[0]) / 2 - mid[0]) - (b[0] - a[0]) * ((a[1] + b[1]) / 2 - mid[1])
        way_arrow(f, a, b, 5, (.16 * size if out > 0 else -.16 * size) if abs(out) > 1 else 0, two)


# ---- the pictures ------------------------------------------------------------------------------------------------------
def centres_goal():
    s = 24; f = Fig(360, 370, 'The goal of step 1: all six centres have one colour, the edges and the corners are grey. Yellow on top, blue in front, red on the right; on the hidden faces orange on the left, green at the back, white at the bottom')
    whole(f, played(), 180, 156, s, only_centres, ('left', 'back', 'bottom')); f.save('centres-goal.svg')


def up(view): n, top, _ = view; return [side for side, at in (('F', (1, n - 1)), ('R', (n - 1, 1)), ('B', (1, 0)), ('L', (0, 1))) if top[at]]


def flipped_see():
    T = load('model_3x3', '../beginner-3x3/model.py')
    one, three = above_4x4(played(f"{FLIPPED_LONG} U2 {T.FUR}")), above_4x4(played(FLIPPED_LONG))
    none, line, ell, four = (above_3x3(T, T.run(q)) for q in (T.inverse(T.FUR + ' U ' + T.FRU), T.inverse(T.FRU), T.inverse(T.FUR), 'U'))
    assert [len(up(v)) for v in (one, three, none, line, ell, four)] == [1, 3, 0, 2, 2, 4] and up(line) == ['R', 'L'] and up(ell) == ['B', 'L']
    label = 'The top from above, only the yellow of the pairs in colour. 4x4, special case A: one pair faces up, or three. 3x3: none, two in a line, two in an L, or four face up'
    def part(f, x, y, size, views, step):
        for (view, text), k in zip(views, range(9)): above(f, view, x + k * step, y, size); f.text(x + k * step + size / 2, y + size + 25, 'front', 12, 'muted'); f.text(x + k * step + size / 2, y + size + 43, text, 15)
    a, b = [(one, 'one'), (three, 'three')], [(none, 'none'), (line, 'two'), (ell, 'two'), (four, 'four')]
    f = Fig(360, 636, label); f.text(180, 20, 'Special case A, only on a 4x4', 15, bold=True); part(f, 34, 48, 126, a, 166)
    f.p.append('<path d="M20,232 H340" class="rule" stroke-width="1"/>'); f.text(180, 255, 'As on a 3x3: go on', 15, bold=True)
    part(f, 42, 283, 110, b[:2], 166); part(f, 42, 468, 110, b[2:], 166); f.save('flipped-see.svg')
    f = Fig(760, 216, label); f.text(140, 20, 'Special case A, only on a 4x4', 15, bold=True); part(f, 20, 48, 104, a, 136)
    f.p.append('<path d="M281,10 V206" class="rule" stroke-width="1"/>'); f.text(520, 20, 'As on a 3x3: go on', 15, bold=True); part(f, 306, 52, 88, b, 116); f.save('flipped-see-wide.svg')


def flipped_do():
    before = played(FLIPPED_LONG); after = played(f'{FLIPPED_LONG} {FLIPPED}'); four = after.broken(); assert four == ['DB', 'DF', 'UB', 'UF'] and not before.broken()
    label = 'Before: everything below the last layer is done, and the top front pair does not face up. After r prime U2 four times and r prime: the top front, top back, bottom front and bottom back pairs have come apart, the centres are whole'
    def both(f, a, b, s): whole(f, before, *a, s, no_top_corners, (), ['UF']); whole(f, after, *b, s, no_top_corners, ('back', 'bottom'), four)
    f = Fig(360, 676, label); both(f, (180, 104), (142, 428), 25); f.arrow(180, 222, 180, 262); f.text(276, 236, "(r' U2) ×4 r'", 15, mono=True); f.save('flipped-do.svg')
    f = Fig(760, 380, label); both(f, (118, 170), (520, 164), 25); f.arrow(262, 170, 342, 170); f.text(302, 150, "(r' U2) ×4 r'", 14, mono=True); f.save('flipped-do-wide.svg')


def row_of(name, label, views, phone, wide, text=15):
    """Several cubes in one picture: phone and wide are (how many beside each other, size of a piece, width and height of one, its middle in there).
    views: (what draws it: f, ox, oy, s; the words under it, mono or not)"""
    for end, width, (cols, s, w, h, mx, my) in (('', 360, phone), ('-wide', 760, wide)):
        rows = -(-len(views) // cols); f = Fig(width, rows * h, label); x0 = (width - cols * w) / 2
        for k, (view, words) in enumerate(views):
            last = len(views) % cols if k // cols == rows - 1 and len(views) % cols else cols; x = x0 + (cols - last) * w / 2 + k % cols * w; y = k // cols * h
            view(f, x + mx, y + my, s)
            for q, (t, mono) in enumerate(words): f.text(x + mx, y + h - 12 - 18 * (len(words) - 1 - q), t, text if mono else 13, 'ink', mono, mono)
        f.save(f'{name}{end}.svg')


FOUR = (2, 20.5, 172, 218, 86, 88), (4, 22, 188, 232, 94, 94)        # two beside each other on a phone, four on a computer


def pieces():
    show = lambda k: lambda f, x, y, s: whole(f, played(), x, y, s, lambda c, home, here: kind(home) != k)
    row_of('pieces', 'A 4x4 three times: the 24 centre pieces in colour, the 12 edge pairs in colour, the 8 corners in colour; the rest is grey',
           [(show(1), [('24 centre pieces', 0)]), (show(2), [('24 edge pieces, 12 pairs', 0)]), (show(3), [('8 corners', 0)])], (2, 20.5, 172, 218, 86, 88), (3, 25, 250, 262, 125, 106))


def notation():
    def turn(name, layers, axis):
        low, high = ((lambda k: (k, -3, 3)), (lambda k: (k, 3, 3))) if axis == 0 else ((lambda k: (3, k, 3)), (lambda k: (-3, k, 3)))      # the arrow's ends are in the front: one more quarter turn would leave it
        c = played(name); stays = [k for k in (-3, -1, 1, 3) if now(c, low(k)) == low(k)]
        assert set(stays) == {-3, -1, 1, 3} - set(layers) and all(now(c, low(k)) == high(k) for k in layers), name
        def view(f, x, y, s):
            whole(f, played(), x, y, s, lambda c, home, here: here[axis] not in layers); m = sum(layers) / len(layers) / 2
            ends = [(m, -1.6, 2), (m, 1.6, 2)] if axis == 0 else [(1.6, m, 2), (-1.6, m, 2)]
            way_arrow(f, *(proj(q, x, y, s) for q in ends), 6)
        return view
    row_of('notation', 'Four turns, the turning layers in colour: R, the outer layer on the right; r, only the layer next to it; Rw, both together; Uw, the top layer and the one next to it',
           [(turn('R', (3,), 0), [('R', 1), ('the outer layer', 0)]), (turn('r', (1,), 0), [('r', 1), ('the next one, alone', 0)]), (turn('Rw', (3, 1), 0), [('Rw', 1), ('both together', 0)]),
            (turn('Uw', (3, 1), 1), [('Uw', 1), ('the two at the top', 0)])], (2, 20.5, 172, 238, 86, 88), (4, 22, 188, 250, 94, 94))


def story():
    view = lambda moves, grey: lambda f, x, y, s: whole(f, played(moves), x, y, s, grey)
    mixed = "r U F' l2 D R u' B f R' U2 l B' d F r' U L2 b' D'"; every = lambda c, home, here: False
    row_of('story', 'The goals: a mixed cube; all centres done; all pairs joined, the corners still grey; the whole cube solved',
           [(view(mixed, every), [('mixed', 0)]), (view('', only_centres), [('1. centres', 0)]), (view('', no_corners), [('2. edge pairs', 0)]), (view('', every), [('3. solved, like a 3x3', 0)])], *FOUR)


def before_after(name, label, one, two, moves, gap, phone, wide):
    """one, two: what draws the cube before and after: f, ox, oy, s. phone, wide: size of a piece, height, and the middles of both cubes. gap: how far down the phone's arrow is"""
    for end, w, (s, h, a, b) in (('', 360, phone), ('-wide', 760, wide)):
        f = Fig(w, h, label); one(f, *a, s); two(f, *b, s)
        if end: t = moves.split(); half = (len(t) + 1) // 2; f.arrow(332, a[1], 402, a[1]); f.text(367, a[1] - 38, ' '.join(t[:half]), 14, mono=True); f.text(367, a[1] - 18, ' '.join(t[half:]), 14, mono=True)
        else: f.arrow(60, gap - 20, 60, gap + 20); f.text(214, gap + 5, moves, 15, mono=True)
        f.save(f'{name}{end}.svg')


def centres_one():
    q = "l' F r F' l F r' F'"; places = D1, F1, D2 = (-1, -3, 1), (-1, 1, 3), (1, -3, 1); before, down, front = played(inverse(q)), (0, -1, 0), (0, 0, 1)
    assert [now(played(q), p) for p in places] == [F1, D2, D1]
    def view(c, arrows):
        def go(f, x, y, s):
            whole(f, c, x, y, s, lambda c, home, here: kind(home) != 1 or here[1] == 3 or here[0] == 3, ('bottom',), [D1 if arrows else F1], [F1, D2] if arrows else [D1, D2])
            if not arrows: return
            at = {p: middle(p, down if p[1] == -3 else front, 4, x, y, s, 4 * FAR if p[1] == -3 else None) for p in places}
            way_arrow(f, at[D1], at[F1], 5, -1.6 * s)          # only this one: three arrows hide the pieces
        return go
    before_after('centres-one', 'Before: a white piece at the upper left of the front centre, a blue one at the front left of the bottom centre; an arrow shows that the blue one goes to the front. After: the front centre is blue, the bottom centre is white',
                 view(before, True), view(played(), False), q, 306, (22, 632, (180, 92), (180, 440)), (24, 310, (150, 100), (590, 100)))


def no_corners(c, home, here): return kind(home) == 3


def pairs_goal():
    f = Fig(360, 232, 'The goal of step 2: all centres and all pairs are done, only the corners are grey'); whole(f, played(), 180, 108, 26, no_corners); f.save('pairs-goal.svg')


def pairs_join():
    left, right = (-3, -1, 3), (3, 1, 3); assert now(played(PAIR), right) == left and now(played(PAIR), left) == right; before = played(inverse(PAIR))
    sides = pair('FL') + pair('FR'); grey = lambda c, home, here: kind(home) == 3 or kind(home) == 2 and here not in sides
    def view(c, arrow):
        def go(f, x, y, s):
            whole(f, c, x, y, s, grey, ('left',), [left, right])
            if arrow: way_arrow(f, middle(left, (0, 0, 1), 4, x, y, s), middle(right, (0, 0, 1), 4, x, y, s), 5, .7 * s, True)
        return go
    assert before.broken() == ['FL', 'FR']
    before_after('pairs-join', 'Before: at the front left and at the front right the two pieces do not match; an arrow shows that the lower left and the upper right piece change places. After: both pairs are joined',
                 view(before, True), view(played(), False), PAIR, 286, (24, 568, (228, 152), (228, 462)), (25, 274, (210, 160), (650, 160)))


def like_3x3():
    mix = "R U F' L2 U B' R'"; view = lambda c: lambda f, x, y, s: whole(f, c, x, y, s * 4 / c.n, pink=['UF', 'FR'])
    a, b = played(mix), big.Cube(3).play(mix); look = lambda c, n: [{col for (p, (ax, sg)), col in zip(c.places, c.colours()) if p in pair(e, n) and (ax, sg) == big.FACES[x]} for e in ('UF', 'FR') for x in e]
    assert look(a, 4) == look(b, 3)
    row_of('like-3x3', 'A 4x4 and a 3x3 after the same turns: every pair of the 4x4 has the colours of the edge in the same place of the 3x3. Two of them are outlined', [(view(a), [('4x4: a pair', 0)]), (view(b), [('3x3: an edge', 0)])],
           (2, 20.5, 172, 218, 86, 88), (2, 25, 300, 262, 150, 106))


def after_each(name, label, start, turns, hidden, cyan=()):
    """One small view after each part of a sequence; the same pair is pink all the way, and where there is a second one it is cyan"""
    views, done = [], ''
    def view(c, done):
        def where(e):                        # the whole pair, if its two pieces are beside each other, else each of them
            at = {now(played(done), p) for p in pair(e)}; return [x for x in EDGES if set(pair(x)) == at] or sorted(at)
        return lambda f, x, y, s: whole(f, c, x, y, s, no_top_corners, hidden, where('UF'), [p for e in cyan for p in where(e)])
    for k, t in enumerate(('',) + turns): done += ' ' + t; views.append((view(played(f'{start} {done}'), done), [(f'{k}. {t}' if t else 'start', bool(t))]))
    row_of(name, label, views, (2, 15.8, 180, 262, 59, 101), (4, 16.6, 190, 274, 62, 106) if len(views) == 8 else (3, 20, 236, 326, 76, 128), 14)


def flipped_steps():
    parts = ("r' U2",) * 4 + ("r'",); assert flat(' '.join(parts)) == flat(FLIPPED)
    after_each('flipped-steps', "The cube at the start, after each of the four times r prime U2, and after the last r prime. The two pieces of the pair that began at the top front are outlined all the way", FLIPPED_LONG, parts, ('back', 'bottom'))


def flipped_advanced():
    view = lambda c: lambda f, x, y, s: whole(f, c, x, y, s, no_top_corners, (), ['UF']); after = played(f'{FLIPPED_LONG} {FLIPPED_LONG}'); assert not after.moved().get('wing')
    goes(played(FLIPPED_LONG), 'UF', 'UF'); assert set(played(FLIPPED_LONG).moved()['wing']) and all(now(played(FLIPPED_LONG), p) == p for e in EDGES if e != 'UF' for p in pair(e))
    lines = "r' U2 l F2 l' F2 r2 U2", "r U2 r' U2 F2 r2 F2"; assert flat(' '.join(lines)) == flat(FLIPPED_LONG)
    label = 'Before: the top front pair does not face up. After: it does, and everything else is as it was'
    f = Fig(360, 480, label); view(played(FLIPPED_LONG))(f, 180, 104, 25); view(after)(f, 180, 362, 25); f.arrow(70, 214, 70, 254); [f.text(218, 229 + 20 * k, t, 14, mono=True) for k, t in enumerate(lines)]; f.save('flipped-advanced.svg')
    f = Fig(760, 226, label); view(played(FLIPPED_LONG))(f, 130, 104, 25); view(after)(f, 630, 104, 25); f.arrow(330, 112, 430, 112); [f.text(380, 72 + 20 * k, t, 14, mono=True) for k, t in enumerate(lines)]; f.save('flipped-advanced-wide.svg')


def swap_see():
    wrong = big.Cube(3).play(inverse(CORNERS)); a, b = played(NEIGHBOURS), played(DIAGONAL); right = lambda c: 4 - sum(v != 'turned' for v in c.moved().get('corner', {}).values())
    assert [right(c) for c in (a, b, wrong, big.Cube(3))] == [2, 2, 1, 4]
    label = 'The top from above. 4x4, special case B: two corners are in their places, the other two must change places, side by side or diagonal. 3x3: one corner is in its place and three go round, or all four are in their places'
    def part(f, x, y, size, views, step):
        for k, (c, text) in enumerate(views): q = x + k * step; above(f, above_colours(c), q, y, size); corner_ways(f, c, q, y, size); f.text(q + size / 2, y + size + 25, 'front', 12, 'muted'); f.text(q + size / 2, y + size + 43, text, 15)
    four, three = [(a, 'two'), (b, 'two')], [(wrong, 'one'), (big.Cube(3), 'four')]
    f = Fig(360, 456, label); f.text(180, 20, 'Special case B, only on a 4x4', 15, bold=True); part(f, 34, 48, 126, four, 166)
    f.p.append('<path d="M20,232 H340" class="rule" stroke-width="1"/>'); f.text(180, 255, 'As on a 3x3: go on', 15, bold=True); part(f, 34, 283, 126, three, 166); f.save('swap-see.svg')
    f = Fig(760, 226, label); f.text(185, 20, 'Special case B, only on a 4x4', 15, bold=True); part(f, 42, 48, 126, four, 160)
    f.p.append('<path d="M380,10 V216" class="rule" stroke-width="1"/>'); f.text(575, 20, 'As on a 3x3: go on', 15, bold=True); part(f, 432, 48, 126, three, 160); f.save('swap-see-wide.svg')


def swap_do():
    goes(played(SWAP), 'UF', 'UB'); goes(played(SWAP), 'UB', 'UF'); assert not played(SWAP).broken()
    def view(c, arrow, pink, cyan):
        def go(f, x, y, s):
            whole(f, c, x, y, s, no_top_corners, ('back',), [pink], [cyan])
            if arrow: way_arrow(f, proj((0, 2, 1.5), x, y, s), proj((0, 2, -1.5), x, y, s), 5, 0, True)
        return go
    before_after('swap-do', 'Before: the top front pair, pink, and the top back pair, cyan; an arrow shows that they change places. After: they have changed places, and nothing else has',
                 view(played(), True, 'UF', 'UB'), view(played(SWAP), False, 'UB', 'UF'), SWAP, 286, (24, 568, (132, 152), (132, 462)), (25, 274, (110, 160), (530, 160)))


def swap_steps():
    after_each('swap-steps', 'The cube at the start and after each of the seven turns. The pair that began at the top front is pink, the one that began at the top back is cyan: at the end they have changed places', '', tuple(flat(SWAP)), ('back', 'bottom'), ('UB',))


def swap_pairs():
    goes(played(SWAP), 'UF', 'UB'); goes(played(SWAP), 'UB', 'UF')
    f = Fig(360, 178, 'The top from above: the corners are right, the front and the back pair must change places'); above(f, above_colours(played(SWAP)), 117, 18, 126)
    way_arrow(f, (180, 18 + 15), (180, 18 + 111), 5, 0, True); f.text(180, 170, 'front', 12, 'muted'); f.save('swap-pairs.svg')


# ---- the cheat sheets ----------------------------------------------------------------------------------------------------
SHEET = {}                                                    # name -> (width, height, what it says, what draws it)


def sheet(name, w, h, label):
    def keep(draw_it): SHEET[name] = w, h, label, draw_it; return draw_it
    return keep


def sheets(names=()):
    """img/cheat-NAME.svg in colour and img/bw/cheat-NAME.svg with letters: the same state, the same marks"""
    global BW
    for name in names or SHEET:
        w, h, label, draw_it = SHEET[name]
        for BW in (False, True): f = Fig(w, h, label); draw_it(f); f.save(f'{"bw/" if BW else ""}cheat-{name}.svg')
        BW = False


def short(a, b, off):
    """From a to b, but both ends this much nearer to each other: the letters under them stay free"""
    d = math.hypot(b[0] - a[0], b[1] - a[1]); u, v = (b[0] - a[0]) / d * off, (b[1] - a[1]) / d * off; return (a[0] + u, a[1] + v), (b[0] - u, b[1] - v)


def sheet_centre(f, q, pieces, places):
    """One or two centre pieces at the bottom that q brings to the front; a round trip, so the state before is the solved one turned back"""
    c = played(inverse(q)); assert {now(played(q), p) for p in pieces} == set(places), q; at, s = (85, 88), 20
    whole(f, c, *at, s, lambda c, home, here: kind(home) != 1 or here[1] == 3 or here[0] == 3, ('bottom',), pieces, places)
    mean = lambda ps, way, far: tuple(sum(v) / len(ps) for v in zip(*(middle(p, way, 4, *at, s, far) for p in ps)))
    way_arrow(f, *short(mean(pieces, (0, -1, 0), 4 * FAR), mean(places, (0, 0, 1), None), 11), 4.5, -1.6 * s)


@sheet('row', 170, 262, 'Two blue pieces in a row at the bottom go to the front, where two white ones stand upright')
def _(f): sheet_centre(f, "l' F2 l", [(-1, -3, 1), (-1, -3, -1)], [(1, 1, 3), (1, -1, 3)])


@sheet('one', 170, 262, 'The blue piece at the front left of the bottom centre goes to the upper left of the front centre')
def _(f): sheet_centre(f, "l' F r F' l F r' F'", [(-1, -3, 1)], [(-1, 1, 3)])


def sheet_pair(f, q, more, pink, cyan, way=None):
    """Front left and front right, both open. Before q: the cube that `more` makes of a done one"""
    c = played(more); sides = pair('FL') + pair('FR'); assert c.broken() == ['FL', 'FR']; x, y, s = at = 148, 130, 20
    whole(f, c, *at, lambda c, home, here: kind(home) == 3 or kind(home) == 2 and here not in sides, ('left',), pink, cyan)
    if way: assert now(played(q), way[0]) == way[1]; way_arrow(f, *short(*(middle(p, (0, 0, 1), 4, *at) for p in way), 10), 4.5, -1.1 * s)


@sheet('flip', 222, 226, 'The edge at the front right has another colour in front than the upper piece at the front left')
def _(f):
    q = f'{inverse(PAIR)} {inverse(FLIP)}'; c = played(q); front = lambda c, p: next(col for (at, (a, d)), col in zip(c.places, c.colours()) if at == p and (a, d) == (2, 1))
    assert front(c, (3, 1, 3)) != front(c, (-3, 1, 3)) and front(played(f'{q} {FLIP}'), (3, 1, 3)) == front(c, (-3, 1, 3)); sheet_pair(f, FLIP, q, ['FR'], [])


@sheet('pair', 222, 226, 'The upper piece at the front right goes to the lower place at the front left')
def _(f): sheet_pair(f, PAIR, inverse(PAIR), [(3, 1, 3)], [(-3, -1, 3)], ((3, 1, 3), (-3, -1, 3)))


def sheet_above(f, views, ways=False):
    size, step = 118, 166
    for k, (view, text) in enumerate(views):
        x = 24 + k * step; above(f, above_colours(view) if ways else view, x, 24, size); f.text(x + size / 2, 24 + size + 33, 'front', 12, 'muted'); f.text(x + size / 2, 24 + size + 52, text, 15)
        if ways: corner_ways(f, view, x, 24, size)


@sheet('flipped-see', 332, 202, 'The top from above, special case A: one yellow pair faces up, or three')
def _(f):
    T = load('model_3x3', '../beginner-3x3/model.py'); one, three = above_4x4(played(f"{FLIPPED_LONG} U2 {T.FUR}")), above_4x4(played(FLIPPED_LONG))
    assert [len(up(v)) for v in (one, three)] == [1, 3]; sheet_above(f, [(one, 'one'), (three, 'three')])


@sheet('swap-see', 332, 202, 'The top from above, special case B: two corners are in their places, the other two must change places, side by side or diagonal')
def _(f):
    two = played(NEIGHBOURS), played(DIAGONAL); assert all(4 - sum(v != 'turned' for v in c.moved()['corner'].values()) == 2 for c in two); sheet_above(f, [(c, 'two') for c in two], True)


@sheet('flipped-do', 160, 186, 'The top front pair does not face up')
def _(f): goes(played(FLIPPED_LONG), 'UF', 'UF'); whole(f, played(FLIPPED_LONG), 80, 86, 20, no_top_corners, (), ['UF'])


@sheet('swap-do', 222, 226, 'The top front pair and the top back pair change places')
def _(f):
    goes(played(SWAP), 'UF', 'UB'); goes(played(SWAP), 'UB', 'UF'); whole(f, played(), 74, 130, 20, no_top_corners, ('back',), ['UF'], ['UB'])
    way_arrow(f, proj((0, 2, 1.5), 74, 130, 20), proj((0, 2, -1.5), 74, 130, 20), 4.5, 0, True)


def icon():
    with open(os.path.join(OUT, 'icon.svg'), 'w') as f: f.write(load('big_cubes_figures', '../big-cubes/figures.py', big).icon(4, FLIPPED_LONG))
    print('img/icon.svg')


PICTURES = {'pieces': pieces, 'notation': notation, 'story': story, 'centres-goal': centres_goal, 'centres-one': centres_one, 'pairs-goal': pairs_goal, 'pairs-join': pairs_join,
            'like-3x3': like_3x3, 'flipped-see': flipped_see, 'flipped-do': flipped_do, 'flipped-steps': flipped_steps, 'flipped-advanced': flipped_advanced,
            'swap-see': swap_see, 'swap-do': swap_do, 'swap-steps': swap_steps, 'swap-pairs': swap_pairs, 'icon': icon, 'sheets': sheets}


def main(names=()):
    os.makedirs(os.path.join(OUT, 'bw'), exist_ok=True)
    for name in names or PICTURES: PICTURES[name]()


if __name__ == '__main__': main(sys.argv[1:])
