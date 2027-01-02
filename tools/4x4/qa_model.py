"""The QA's own test of the sequences on guides/4x4/ (#343). It shares no code with model.py: its own small cube (stickers as points that
are turned in space), and the sequences are read from the page itself, so a wrong letter on the page is found too.

Run:  python3 tools/4x4/qa_model.py [ROOT] [figures]   (ROOT: another checkout to test; figures: the colours after case A, to hold Figure 4
against; under a second)"""
import os, re, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')
AX = {'R': (0, 1), 'L': (0, -1), 'U': (1, 1), 'D': (1, -1), 'F': (2, 1), 'B': (2, -1)}
FACE = {v: k for k, v in AX.items()}
C = (-3, -1, 1, 3)                                      # the small cubes' coordinates; a sticker's own face stands at 4


def start():
    cube = {}
    for a, s in AX.values():
        for u in C:
            for v in C: p = [u, v]; p.insert(a, 4 * s); cube[tuple(p)] = tuple(p)
    return cube                                         # where a sticker is -> where it was at the start


def spin(p, a, s):                                      # clockwise, looking at the face (a, s) from outside
    b, c = (a + 1) % 3, (a + 2) % 3; q = list(p); q[b], q[c] = s * p[c], -s * p[b]; return tuple(q)


def play(cube, text):
    text = text.replace('&#39;', "'").replace('’', "'")
    text = re.sub(r"\(([^()]*)\) ?[×x](\d+)", lambda m: ' '.join([m[1]] * int(m[2])), text)
    for t in text.split():
        m = re.fullmatch(r"([UDLRFB]w?|[udlrfb])(['2]?)", t); assert m, t
        a, s = AX[m[1][0].upper()]; on = {3, 4} if m[1].isupper() else {1} if len(m[1]) == 1 else {1, 3, 4}
        for _ in range({'': 1, '2': 2, "'": 3}[m[2]]):
            cube = {(spin(p, a, s) if s * p[a] in on else p): o for p, o in cube.items()}
    return cube


def face(p): return next(FACE[a, (1 if p[a] > 0 else -1)] for a in range(3) if abs(p[a]) == 4)
def sides(p): return frozenset(FACE[a, (1 if p[a] > 0 else -1)] for a in range(3) if abs(p[a]) >= 3)
def look(cube):
    """centres of one colour?; edges that came apart; edges whole but not home: edge -> (the edge it is, its U or F... side by side); corners"""
    centres = all(face(p) == face(o) for p, o in cube.items() if len(sides(p)) == 1)
    edges, corners = {}, {}
    for p, o in cube.items():
        if len(sides(p)) == 2: edges.setdefault(sides(p), set()).add((face(p), face(o), sides(o)))
        if len(sides(p)) == 3 and p != o: corners[sides(p)] = sides(o)
    apart = {''.join(sorted(e)) for e, v in edges.items() if len(v) > 2}
    moved = {''.join(sorted(e)): (''.join(sorted(next(iter(v))[2])), any(f != g for f, g, _ in v)) for e, v in edges.items()
             if len(v) == 2 and any(f != g for f, g, _ in v)}
    return centres, apart, moved, len(corners)


page = open(os.path.join(ROOT, 'guides/4x4/index.html'), encoding='utf-8').read()
def codes(i):
    """The sequences of one section, by its id, up to the next heading"""
    part = re.split(r'<h[23]', page.split(f'id="{i}"')[1])[0]
    return [' '.join(c.split()) for c in re.findall(r'<(?:code|pre)>(.*?)</(?:code|pre)>', part, re.S) if ' ' in c.strip()]
ROW, PIECE = codes('centres')
TURN, PAIR = codes('pairs')
A, = codes('flipped-do')
A_LONG, = codes('flipped-advanced')
B_CORNERS, = codes('swap-see')
B, = codes('swap-do')
see = lambda text: look(play(start(), text))

c = play(start(), ROW); home = {p: o for p, o in c.items() if len(sides(p)) == 1}
assert {p for p, o in home.items() if face(o) != face(p)} == {(x, y, 4) for x in (1,) for y in (-1, 1)} | {(-1, -4, z) for z in (-1, 1)}
assert all(home[1, y, 4][1] == -4 and home[1, y, 4][0] == -1 for y in (-1, 1)); print('ok  a row: bottom in the layer l and front in the layer r change places; the other centres stay')
c = play(start(), PIECE); m = {p: o for p, o in c.items() if p != o}
assert len(m) == 3 and m[-1, 1, 4] == (-1, -4, 1); print('ok  one piece: front left of the bottom centre to the upper left of the front centre; three centre pieces move, nothing else')
c = play(start(), TURN); assert all(face(c[p]) == face(p) for p in c if len(sides(p)) == 1)
assert sides(c[3, 1, 4]) == sides(c[4, 1, 3]) == {'F', 'R'} and face(c[3, 1, 4]) == 'R' and c[3, 1, 4][1] == -1
assert sides(c[-3, 1, 4]) == {'F', 'L'} and c[-3, 1, 4] == (-3, 1, 4); print('ok  the flip alone: front right turned round, its upper and lower piece change, front left and the centres stay')
apart = play(start(), PAIR); assert look(apart)[0]                          # the centres are whole
# the two pieces that PAIR puts together at the front left: the upper one of the front left, and the upper one of the front right
up, low = apart[-3, 1, 4], apart[-3, -1, 4]; assert up == (-3, 1, 4) and sides(low) == {'F', 'R'} and low[1] == 1, (up, low)
assert face(low) == 'F'; print('ok  slice, flip, slice back: the upper piece of front right comes under the upper one of front left, its front colour in front')
assert see(A) == (True, {'FU', 'BU', 'DF', 'BD'}, {}, 0); print('ok  case A: exactly these four come apart: top front, top back, bottom front, bottom back')
assert see(A_LONG) == (True, set(), {'FU': ('FU', True)}, 0); print('ok  case A, long: only the top front pair turns over')
assert see(B) == (True, set(), {'FU': ('BU', True), 'BU': ('FU', True)}, 0), see(B); b = play(start(), B)
assert all(face(o) == 'U' for p, o in b.items() if face(p) == 'U'); print('ok  case B: the two pairs change places, nothing else; yellow stays up')
c = see(B_CORNERS); assert c[:3] == (True, set(), {}) and c[3] == 3; c = play(start(), B_CORNERS)
assert all(p == o for p, o in c.items() if sides(p) == {'U', 'F', 'R'}); print('ok  the corner sequence: three corners, the front right one stays')
assert see("R L F2 U' B")[1] == set() and len(re.findall('OLL parity|PLL parity', page)) == 2
print('all right')


def written(path):
    """Every sequence of three turns or more on a page of ours, written out"""
    html = open(os.path.join(ROOT, 'guides', path), encoding='utf-8').read(); text = re.findall(r'<(?:code|pre|b|span)[^>]*>([^<]*)</', re.sub(r'<br ?/?>', ' ', html))
    for t in text:
        t = ' '.join(t.replace('&#39;', "'").replace('’', "'").split())
        if re.fullmatch(r"(?:[UDLRFBudlrfb]w?['2]? ){2,}[UDLRFBudlrfb]w?['2]?", t): yield t
for sheet in ('4x4/cheat-sheet.html', '4x4/cheat-sheet-bw.html'):
    if not os.path.exists(os.path.join(ROOT, 'guides', sheet)): continue
    guides = set(written('4x4/index.html')) | set(written('beginner-3x3/index.html')) | {"R' D' R D"}; mine = list(written(sheet))
    for need in (ROW, PIECE, TURN, PAIR, A, A_LONG, B, B_CORNERS): assert need in mine, (sheet, 'missing', need)
    assert set(mine) <= guides, (sheet, 'not in the guides', set(mine) - guides); print(f'ok  {sheet}: {len(mine)} sequences, letter by letter those of the guides')


def colours_after(text, places):
    """To hold a picture against: the colours at these places, each (x, y, z) with the sticker's own side at 4 or -4"""
    c = play(start(), text); name = dict(U='yellow', D='white', F='blue', B='green', R='red', L='orange')
    return [name[face(c[p])] for p in places]
if 'figures' in sys.argv:
    print('after A, left and right piece of each pair:')
    for what, ps in {'top front, top': [(-1, 4, 3), (1, 4, 3)], 'top front, front': [(-1, 3, 4), (1, 3, 4)], 'top back, top': [(-1, 4, -3), (1, 4, -3)],
                     'top back, back': [(-1, 3, -4), (1, 3, -4)], 'bottom front, front': [(-1, -3, 4), (1, -3, 4)], 'bottom front, bottom': [(-1, -4, 3), (1, -4, 3)],
                     'bottom back, back': [(-1, -3, -4), (1, -3, -4)], 'bottom back, bottom': [(-1, -4, -3), (1, -4, -3)]}.items():
        print(f'  {what:22}', *colours_after(f'{A_LONG} {A}', ps))
