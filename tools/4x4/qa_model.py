"""The QA's own test of the sequences on guides/4x4/ (#343). It shares no code with model.py: its own small cube (stickers as points that
are turned in space), and the sequences are read from the page itself, so a wrong letter on the page is found too.

Run:  python3 tools/4x4/qa_model.py [ROOT]      (ROOT: another checkout to test; under a second)"""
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
part = lambda i: page.split(f'id="{i}"')[1].split('<h3')[0]
long_codes = lambda i: [c for c in re.findall(r'<code>(.*?)</code>', part(i)) if ' ' in c]
A, A_OUT, A_LONG = long_codes('story-flipped')
B_CORNERS, B = long_codes('story-swap')
see = lambda text: look(play(start(), text))

assert play(start(), A) == play(start(), A_OUT); print('ok  case A: the short way to write it and the long one are the same')
assert see(A) == (True, {'FU', 'BU', 'DF', 'BD'}, {}, 0); print('ok  case A: exactly these four come apart: top front, top back, bottom front, bottom back')
assert see(A_LONG) == (True, set(), {'FU': ('FU', True)}, 0); print('ok  case A, long: only the top front pair turns over')
assert see(B) == (True, set(), {'FU': ('BU', True), 'BU': ('FU', True)}, 0), see(B); b = play(start(), B)
assert all(face(o) == 'U' for p, o in b.items() if face(p) == 'U'); print('ok  case B: the two pairs change places, nothing else; yellow stays up')
c = see(B_CORNERS); assert c[:3] == (True, set(), {}) and c[3] == 3; c = play(start(), B_CORNERS)
assert all(p == o for p, o in c.items() if sides(p) == {'U', 'F', 'R'}); print('ok  the corner sequence: three corners, the front right one stays')
assert see("R L F2 U' B") [1] == set() and len(re.findall('OLL parity|PLL parity', page)) == 2
print('all right')
