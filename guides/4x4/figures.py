"""The pictures of the 4x4 guide, every state from the model.

    python3 figures.py [NAME ...]                                  flat cubes, a second: to try a layout. Never commit these
    python3 -B ../../tools/4x4/real3d_guide.py [NAME ...]          the same pictures with the realistic cube: these go on the page

NAME.svg is for a phone, 360 wide; NAME-wide.svg, where there is one, for a computer and paper. Grey doesn't matter. Pink: the pairs of which
the page speaks. The icon is a solved 4x4 with the top front pair flipped, drawn as the one of the big cubes."""
import importlib.util, json, math, os, sys
from model import FLIPPED, FLIPPED_LONG, HERE, big, cube as played

OUT = os.path.join(HERE, 'img')
LOOK = json.load(open(os.path.join(HERE, '../big-cubes/look.json')))
HEX = LOOK['colours']
SIDE = {'U': 'yellow', 'D': 'white', 'F': 'blue', 'B': 'green', 'R': 'red', 'L': 'orange'}
VIEW = [(0, 1, 0), (0, 0, 1), (1, 0, 0)]
HIDDEN = {'left': (-1, 0, 0), 'back': (0, 0, -1), 'bottom': (0, -1, 0)}
FAR = 1.583                 # how far out a hidden face floats, in cubes: as in the 3x3 guide, just clear of the cube
NAME_AT = {'left': (1, 2.55), 'back': (-1, 2.55), 'bottom': (-2.35, 1.8)}      # the name of a hidden face, from its middle, as in the 3x3 guide
C30 = math.cos(math.radians(30))
PINK = '#ff2bd6'
STYLE = """<style>
.ln{stroke:#1f1f1c}.ink{fill:#1f1f1c}.muted{fill:#6b6a64}.arrow{stroke:#1f62c8;fill:none}.head{fill:#1f62c8}.rule{stroke:#c9c7c0}
text{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
@media screen and (prefers-color-scheme: dark){.ink{fill:#ecebe6}.muted{fill:#a6a49b}.arrow{stroke:#8fb6f0}.head{fill:#8fb6f0}.rule{stroke:#55534c}}
</style>"""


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
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w:.0f} {s.h:.0f}" role="img" aria-label="{s.label}">{STYLE}' + '\n'.join(s.p) + '</svg>\n')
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


def whole(f, c, ox, oy, s, grey=lambda c, home, here: False, hidden=(), pink=()):
    """A cube with its hidden faces, their names, "front", and the pairs in pink."""
    n = c.n; draw(f, n, fills(c, grey, hidden), hidden, ox, oy, s)
    for h in hidden:
        x, y = proj([k * n * FAR for k in HIDDEN[h]], ox, oy, s); dx, dy = NAME_AT[h]; f.text(x + dx * s, y + dy * s + 5, h, 13, 'muted')
    x, y = proj((0, -n / 2, n / 2), ox, oy, s); f.text(x - .55 * s, y + .55 * s + 9, 'front', 13, 'muted')
    for pair in pink: outline(f, pair, n, ox, oy, s, hidden)


def outline(f, pair, n, ox, oy, s, hidden):
    """Round a pair, say 'UF', wherever it is seen: on the cube itself, both sides together, and on a hidden face"""
    ways = [tuple(big.FACES[x][1] if k == big.FACES[x][0] else 0 for k in range(3)) for x in pair]; along = next(k for k in range(3) if not any(w[k] for w in ways))
    def point(a, out, other, far):           # a: along the edge; out: the side, which is `far` away; other: the other side, how far along this one
        q = [0, 0, 0]; q[along] = a; i = next(k for k in range(3) if out[k]); j = next(k for k in range(3) if other[0][k]); q[i], q[j] = out[i] * far, other[0][j] * other[1]; return proj(q, ox, oy, s)
    h, inner = n / 2, n / 2 - 1; shapes = []
    (a, b), on = ways, [w in VIEW for w in ways]
    if all(on): shapes.append([point(-1, a, (b, inner), h), point(1, a, (b, inner), h), point(1, a, (b, h), h), point(1, b, (a, inner), h), point(-1, b, (a, inner), h), point(-1, a, (b, h), h)])
    else:
        for w, o in ((a, b), (b, a)):
            if w in VIEW: far = h
            elif w in [HIDDEN[x] for x in hidden]: far = n * FAR
            else: continue
            shapes.append([point(-1, w, (o, inner), far), point(1, w, (o, inner), far), point(1, w, (o, h), far), point(-1, w, (o, h), far)])
    for pts in shapes:
        for colour, w in (('#ffffff', 6.5), (PINK, 4)): polygon(f, pts, f'fill="none" stroke="{colour}" stroke-width="{w}" stroke-linejoin="round"')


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
    """Only the yellow, the corners grey; the top row of each side lies round the top. (x, y): the top left corner of the yellow side"""
    n, top, rim = view; c = size / n; g = 9
    box = lambda x, y, w, h, yellow: f.p.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3" fill="{HEX["yellow" if yellow else "grey"]}" class="ln" stroke-width="1.1"/>')
    for (i, j), yellow in top.items(): box(x + i * c + 1, y + j * c + 1, c - 2, c - 2, yellow)
    for (side, k), yellow in rim.items():
        if side in 'FB': box(x + k * c + 1, y + size + 3 if side == 'F' else y - 3 - g, c - 2, g, yellow)
        else: box(x + size + 3 if side == 'R' else x - 3 - g, y + k * c + 1, g, c - 2, yellow)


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


def icon():
    with open(os.path.join(OUT, 'icon.svg'), 'w') as f: f.write(load('big_cubes_figures', '../big-cubes/figures.py', big).icon(4, FLIPPED_LONG))
    print('img/icon.svg')


PICTURES = {'centres-goal': centres_goal, 'flipped-see': flipped_see, 'flipped-do': flipped_do, 'icon': icon}


def main(names=()):
    os.makedirs(OUT, exist_ok=True)
    for name in names or PICTURES: PICTURES[name]()


if __name__ == '__main__': main(sys.argv[1:])
