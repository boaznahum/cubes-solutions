"""Big cubes: what every sequence of the two plans (big-cubes, 4x4) really does, on a cube of any size.

  python3 tools/big-cubes/sequences.py            checks all sequences on 4x4, 5x5, 6x6 and 7x7 where they apply; ends with "all right"
  python3 tools/big-cubes/sequences.py show N "MOVES"   prints what MOVES does on an N cube

The planner's proof for PLAN.md. The Guide may build guides/big-cubes/model.py on it.

Moves: U D L R F B turn the outer layer; 2R only the second layer from R, 3R only the third; Rw the two outer layers together,
3Rw three; u d l r f b = 2U 2D 2L ... (the site's letters); M/E/S: the middle layer of a cube with an odd number, turned
like L, D, F (on an even cube: all layers between); x y z the whole cube. After each: nothing, ' or 2.
Stickers are numbered places; a state says for each place from which place its sticker came. Colours play no part, so
"nothing else moved" is exact, also for centres of one colour (those are told apart here)."""
import itertools, re, sys
from collections import defaultdict
FACES = {'U': (1, 1), 'D': (1, -1), 'R': (0, 1), 'L': (0, -1), 'F': (2, 1), 'B': (2, -1)}  # axis, side
NAME = {v: k for k, v in FACES.items()}

class Cube:
    def __init__(s, n):
        s.n, m = n, n - 1
        rng = range(-m, m + 1, 2)                       # coordinates of the small cubes
        s.places = [(tuple(p), (a, d)) for a in range(3) for d in (1, -1) for p in
                    ([tuple(d * m if i == a else (u if i == (a + 1) % 3 else v) for i in range(3)) for u in rng for v in rng])]
        s.ix = {p: i for i, p in enumerate(s.places)}
        s.state = list(range(len(s.places)))
    @staticmethod
    def rot(v, axis, cw):                               # a quarter turn clockwise, seen from the + end of the axis
        a, b = (axis + 1) % 3, (axis + 2) % 3; w = list(v)
        w[a], w[b] = (v[b], -v[a]) if cw else (-v[b], v[a])
        return tuple(w)
    def quarter(s, axis, coords, cw):
        new = s.state[:]
        for (p, (a, d)), i in s.ix.items():
            if p[axis] in coords:
                nv = [0, 0, 0]; nv[a] = d; nv = s.rot(tuple(nv), axis, cw); na = next(k for k in range(3) if nv[k])
                new[s.ix[(s.rot(p, axis, cw), (na, nv[na]))]] = s.state[i]
        s.state = new
    def play(s, moves):
        for tok in flat(moves):
            if tok[0] in 'udlrfb': tok = '2' + tok[0].upper() + tok[1:]
            m = re.fullmatch(r"(\d*)([UDLRFBMESxyz])(w?)([2']?)", tok)
            if not m: raise SystemExit('not a move: ' + tok)
            num, f, wide, t = m.groups(); n = s.n
            turns = {'': 1, '2': 2, "'": 3}[t]
            if f in 'MESxyz':
                f2 = {'M': 'L', 'E': 'D', 'S': 'F', 'x': 'R', 'y': 'U', 'z': 'F'}[f]; layers = range(n) if f in 'xyz' else [n // 2] if n % 2 else range(1, n - 1)
            else:
                f2 = f; k = int(num) if num else (2 if wide else 1); layers = range(k) if wide else [k - 1]
            axis, side = FACES[f2]; coords = {side * (n - 1 - 2 * l) for l in layers}
            for _ in range(turns): s.quarter(axis, coords, side == 1)
        return s
    def kind(s, i):
        c = sum(abs(x) == s.n - 1 for x in s.places[i][0])
        if c == 2: return 'midge' if 0 in s.places[i][0] else 'wing'
        return {3: 'corner', 1: 'centre'}[c]
    def name(s, i):
        """The piece of this place: its faces, U/D first, and for a wing or centre its layer: UF.2 = the wing of UF in layer 2 from the left."""
        p, (a, d) = s.places[i]; n = s.n
        out = {ax: NAME[(ax, 1 if p[ax] > 0 else -1)] for ax in range(3) if abs(p[ax]) == n - 1}
        fs = ''.join(out[x] for x in (1, 2, 0) if x in out)
        k = s.kind(i)
        if k == 'wing': ax = next(x for x in range(3) if x not in out); return f"{fs}.{(p[ax] + n - 1) // 2 + 1}"
        if k == 'centre': return NAME[(a, d)] + str(tuple((p[x] + n - 1) // 2 + 1 for x in range(3) if x != a)).replace(' ', '')
        return fs
    def moved(s):
        """kind -> {place: where its piece came from}, pieces only once; a piece at its place but turned: 'turned'"""
        r = defaultdict(dict)
        for i, j in enumerate(s.state):
            if i != j: r[s.kind(i)][s.name(i)] = s.name(j) if s.name(j) != s.name(i) else 'turned'
        return r
    def same_colour(s): return all(s.places[i][1] == s.places[j][1] for i, j in enumerate(s.state) if s.kind(i) == 'centre')
    def broken(s):
        """edges whose pieces no longer belong together (colours and the way round)"""
        by = defaultdict(set)
        for i, j in enumerate(s.state):
            if s.kind(i) in ('wing', 'midge'): by[s.name(i)[:2], s.places[i][1]].add(s.places[j][1] + (s.name(j)[:2],))
        return sorted({k[0] for k, v in by.items() if len(v) > 1})

def flat(moves):
    """'(A B)x3' and '[A, B]' written out"""
    moves = re.sub(r"\(([^()]*)\)x(\d+)", lambda m: ' '.join([m[1]] * int(m[2])), moves)
    return moves.replace('(', ' ').replace(')', ' ').split()
def inverse(moves): return ' '.join(t[:-1] if t[-1] == "'" else t if t[-1] == '2' else t + "'" for t in reversed(flat(moves)))
def show(n, moves):
    c = Cube(n).play(moves); m = c.moved()
    print(f'{n}x{n}  {moves}\n   ' + '; '.join(f"{k}: " + ', '.join(f'{a}<-{b}' for a, b in sorted(v.items())) if len(v) < 14 else f'{k}: {len(v)} moved' for k, v in m.items())
          + f"\n   centres one colour: {c.same_colour()}; edges broken: {c.broken()}")
    return c
# ---- what the two plans say -------------------------------------------------------------------------------------------
FLIP = "R F' U R' F"                                                     # cubesolve NxNEdges.py:449, rf
SIMPLE, CLEAN = "(r' U2)x4 r'", "r' U2 l F2 l' F2 r2 U2 r U2 r' U2 F2 r2 F2"
SWAP = "r2 U2 r2 Uw2 r2 Uw2"
WIDE = "Rw U2 x Rw U2 Rw U2 Rw' U2 Lw U2 Rw' U2 Rw U2 Rw' U2 Rw'"
# (name, moves, sizes, what it must do). cycle(KIND): exactly three pieces of this kind move, nothing else at all.
def cycle(kind): return lambda c: (lambda m: set(m) == {kind} and len(m[kind]) == 3 and 'turned' not in m[kind].values())(c.moved())
def only(**want):    # exactly these places move (centres may change places inside their face), edges stay paired
    return lambda c: c.same_colour() and {k: set(v) for k, v in c.moved().items() if k != 'centre'} == {k: set(v) for k, v in want.items()}
def both(*f): return lambda c: all(g(c) for g in f)
def breaks(*edges): return lambda c: c.broken() == sorted(edges) and c.same_colour()
def trade(c): return not c.broken() and c.same_colour()
B = (4, 5, 6, 7)
CHECKS = [
    ("centres, commutator, source D", "l' F 3L' F' l F 3L F'", B, cycle('centre')),
    ("the same in 4x4 letters", "l' F r F' l F r' F'", (4,), cycle('centre')),
    ("centres, commutator, source U", "l F 3L F' l' F 3L' F'", B, cycle('centre')),
    ("the same in 4x4 letters, U", "l F r' F' l' F r F'", (4,), cycle('centre')),
    ("the + centre pieces of an odd cube", "l' F M' F' l F M F'", (5, 7), cycle('centre')),
    ("any two different inner layers a, b: l = a, 3L = b", lambda n: [f"{a}L' F {b}L' F' {a}L F {b}L F'" for a in range(2, n) for b in range(2, n) if a != b], B, cycle('centre')),
    ("edges, commutator to the right", "U R U' l' U R' U' l", B, cycle('wing')),
    ("edges, commutator to the left", "U' L' U l' U' L U l", B, cycle('wing')),
    ("edges, pair: slice, flip, slice back", f"d {FLIP} d'", B, breaks('FL', 'FR')),
    ("the same, all undone", f"d {FLIP} d' {inverse(FLIP)}", B, cycle('wing')),
    ("one edge flipped, simple", SIMPLE, B, breaks('DB', 'DF', 'UB', 'UF')),
    ("the same from the left, as in cubesolve", "(l' U2)x4 l'", B, breaks('DB', 'DF', 'UB', 'UF')),
    ("the flip alone", FLIP, B, lambda c: c.moved()['wing'].get('FR.2') == f'FR.{c.n - 1}' and trade(c)),
    ("the same, third layer", SIMPLE.replace('r', '3R'), (6, 7), breaks('DB', 'DF', 'UB', 'UF')),
    ("one edge flipped, clean", CLEAN, (4,), only(wing=['UF.2', 'UF.3'])),
    ("one edge flipped, clean, big", CLEAN, (5, 6, 7), lambda c: set(c.moved()['wing']) == {'UF.2', f'UF.{c.n - 1}'} and set(c.moved()) == {'wing', 'centre'} and c.same_colour()),
    ("one edge flipped, wide turns", WIDE, (4,), both(trade, lambda c: set(c.moved()['corner']) == {'UFL', 'UFR'})),
    ("two edges swapped", SWAP + " U2", (4,), only(wing=['UF.2', 'UF.3', 'UB.2', 'UB.3'])),
    ("two edges swapped, 6x6", "r2 3R2 U2 r2 3R2 3Uw2 r2 3R2 3Uw2 U2", (6,), both(trade, lambda c: not c.moved()['corner'] and {k[:2] for k in c.moved()['wing']} == {'UF', 'UB'})),
    ("as in cubesolve, without the U2", SWAP, (4,), only(wing=['UL.2', 'UL.3', 'UR.2', 'UR.3'], corner=['UFL', 'UFR', 'UBL', 'UBR'])),
    ("two diagonal corners", "Rw2 f2 U2 Fw2 U' Rw2 U2 Fw2 U Fw2 R2 U2 F2 Rw2 U", (4,), only(corner=['UFR', 'UBL'])),
    ("two corners side by side", "z r2 U2 R' U2 R' U2 R x U2 Rw2 U2 B2 L U2 L' U2 Rw2 U2 z' y'", (4,), only(corner=['UFR', 'UFL'])),
]
def corner_swap_then_3x3():
    """4x4, last layer, only two corners wrong: after SWAP and U2 the 3x3 guide's own moves go on. Its sequence for two edges side by side, with
    turns of the top between, brings all edges home; then never just two corners are wrong: returns what is not so."""
    edges, tops = "R U R' U R U2 R' U", ('', 'U', 'U2', "U'")
    for two in ("Rw2 f2 U2 Fw2 U' Rw2 U2 Fw2 U Fw2 R2 U2 F2 Rw2 U", "z r2 U2 R' U2 R' U2 R x U2 Rw2 U2 B2 L U2 L' U2 Rw2 U2 z' y'"):
        found = 0
        for a, b, c, d in itertools.product(tops, repeat=4):
            m = Cube(4).play(f"{two} {SWAP} U2 {a} {edges} {b} {edges} {c} {edges} {d}").moved()
            if m.get('wing'): continue
            found += 1; places = [v for v in m.get('corner', {}).values() if v != 'turned']
            if len(places) == 2: return places
        if not found: return 'the edges do not come home'
def check():
    m = corner_swap_then_3x3(); bad = bool(m); print('WRONG' if m else 'ok   ', '4x4 two corners swapped: the sequence for two edges, then the 3x3 guide goes on', m or '')
    for name, moves, sizes, right in CHECKS:
        for n in sizes:
            ok = all(right(Cube(n).play(m)) for m in (moves(n) if callable(moves) else [moves])); bad += not ok
            print(('ok   ' if ok else 'WRONG'), f'{n}x{n}', name + ':', moves(n)[0] + ' ...' if callable(moves) else moves)
    return bad
if __name__ == '__main__':
    if sys.argv[1:2] == ['show']: show(int(sys.argv[2]), sys.argv[3]); sys.exit()
    bad = check(); print(f'{bad} WRONG' if bad else 'all right'); sys.exit(bool(bad))
