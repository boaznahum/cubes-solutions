"""Computer model of a big cube of any size from 4, used to check every sequence on the page.

Moves, as on the page: U D L R F B the outer layer; r (or 2R) only the layer next to it; 3R only the third; Rw (or 2Rw) the outer two
together, 3Rw three; M E S the middle layer of a cube with an odd number, turned like L, D, F (on an even cube: all layers between);
x y z the whole cube, like R, U, F. After each: nothing, ' or 2. Also "(r' U2)x4".

Places: x right, y up, z to the reader. Every sticker is a numbered place, and a state says for each place from which place its
sticker came. So centre pieces of one colour are told apart, and "nothing else moved" is exact.

Names, layers counted from the left, from the bottom and from the back: FL.2 = the piece of the edge front left in the second layer
from the bottom, UF.2 = of the edge top front in the second layer from the left. F(2,3) = the centre piece of the front in column 2
from the left, row 3 from the bottom; D(2,3) and U(2,3) = column 2 from the left, row 3 from the back.

Run:  python3 model.py        (prints each check on 4x4, 5x5, 6x6 and 7x7; fails loudly if one is wrong)
Also used by: tools/big-cubes/sequences.py (the sequences of the 4x4 too), tools/4x4."""
import os, random, re
from collections import defaultdict
from functools import lru_cache
FACES = {'U': (1, 1), 'D': (1, -1), 'R': (0, 1), 'L': (0, -1), 'F': (2, 1), 'B': (2, -1)}  # axis, side
NAME = {v: k for k, v in FACES.items()}
SIZES = (4, 5, 6, 7)


@lru_cache(None)
def stickers(n):
    """All places of an n cube, each (the small cube, (axis, side) it looks to), and the number of each."""
    m = n - 1; rng = range(-m, m + 1, 2)                # coordinates of the small cubes
    places = [(tuple(p), (a, d)) for a in range(3) for d in (1, -1) for p in
              ([tuple(d * m if i == a else (u if i == (a + 1) % 3 else v) for i in range(3)) for u in rng for v in rng])]
    return places, {p: i for i, p in enumerate(places)}


def rot(v, axis, cw):                                   # a quarter turn clockwise, seen from the + end of the axis
    a, b = (axis + 1) % 3, (axis + 2) % 3; w = list(v)
    w[a], w[b] = (v[b], -v[a]) if cw else (-v[b], v[a])
    return tuple(w)


@lru_cache(None)
def turn(n, tok):
    """One move: for each place, the place from which its sticker comes."""
    if tok[0] in 'udlrfb': tok = '2' + tok[0].upper() + tok[1:]
    m = re.fullmatch(r"(\d*)([UDLRFBMESxyz])(w?)([2']?)", tok)
    if not m: raise SystemExit('not a move: ' + tok)
    num, f, wide, t = m.groups()
    if f in 'MESxyz':
        f2 = {'M': 'L', 'E': 'D', 'S': 'F', 'x': 'R', 'y': 'U', 'z': 'F'}[f]; layers = range(n) if f in 'xyz' else [n // 2] if n % 2 else range(1, n - 1)
    else:
        f2 = f; k = int(num) if num else (2 if wide else 1); layers = range(k) if wide else [k - 1]
    axis, side = FACES[f2]; coords = {side * (n - 1 - 2 * l) for l in layers}; places, ix = stickers(n)
    come = list(range(len(places)))
    for i, (p, (a, d)) in enumerate(places):
        if p[axis] in coords:
            nv = [0, 0, 0]; nv[a] = d; q, nv = p, tuple(nv)
            for _ in range({'': 1, '2': 2, "'": 3}[t]): q, nv = rot(q, axis, side == 1), rot(nv, axis, side == 1)
            na = next(k for k in range(3) if nv[k]); come[ix[q, (na, nv[na])]] = i
    return come


class Cube:
    def __init__(s, n):
        s.n = n; s.places, s.ix = stickers(n)
        s.state = list(range(len(s.places)))
    def play(s, moves):
        for tok in flat(moves): st = s.state; s.state = [st[i] for i in turn(s.n, tok)]
        return s
    def colours(s): return ''.join(NAME[s.places[j][1]] for j in s.state)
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


# ---- the sequences of the page ------------------------------------------------------------------------------------------
FLIP = "R F' U R' F"                                    # cubesolve, NxNEdges.py:449
PAIR = f"d {FLIP} d'"                                   # NxNEdges.py:276-281
SIMPLE = "(r' U2)x4 r'"                                 # EdgeSliceParity.py:139-156
CLEAN = "r' U2 l F2 l' F2 r2 U2 r U2 r' U2 F2 r2 F2"    # EdgeSliceParity.py:158-182
FOUR = ['DB', 'DF', 'UB', 'UF']


def cycle(kind, want):
    """'A>B>C': the piece at A goes to B, B to C, C to A, and nothing else moves at all."""
    a, b, c = want.split('>')
    return lambda q: dict(q.moved()) == {kind: {b: a, c: b, a: c}}


def centre3(under, a, b, n):
    """Centres, the commutator with the layers a and b from the left: the piece of the bottom (or of the top) goes to the front."""
    if under: return f"{a}L' F {b}L' F' {a}L F {b}L F'", f"D({a},{b})>F({a},{b})>D({b},{n + 1 - a})"
    return f"{a}L F {b}L F' {a}L' F {b}L' F'", f"U({a},{n + 1 - b})>F({a},{b})>U({b},{a})"


def every_centre3(n):
    """centre3 for every pair of different inner layers, from both sides"""
    return all(cycle('centre', want)(Cube(n).play(moves)) for under in (1, 0) for a in range(2, n) for b in range(2, n) if a != b
               for moves, want in [centre3(under, a, b, n)])


def quarter(a, k, n):
    """The same as the page says it: the hole in the front is in column a from the left and row k from the top, both in the upper left
    quarter (the middle row of an odd cube too); the piece at the bottom is where the layer of that column would bring it to the hole."""
    b = n + 1 - k
    return f"{a}L' F {k}R F' {a}L F {k}R' F'", f"D({a},{b})>F({a},{b})>D({b},{n + 1 - a})"


def every_quarter(n):
    """quarter for every hole; and with the front turned, these holes are all centre pieces but the fixed one"""
    holes = [(a, k) for a in range(2, n // 2 + 1) for k in range(2, (n + 1) // 2 + 1)]; seen = set()
    for a, k in holes:
        p = (a, n + 1 - k)
        for _ in range(4): seen.add(p); p = (p[1], n + 1 - p[0])
    return all(cycle('centre', quarter(a, k, n)[1])(Cube(n).play(quarter(a, k, n)[0])) for a, k in holes) and len(seen) == (n - 2) ** 2 - n % 2


TO_FRONT_RIGHT = {'UR': "R'", 'DR': "R", 'BR': "R2", 'UF': "U' R'", 'UB': "U R'", 'UL': "U2 R'", 'DF': "D R", 'DB': "D' R", 'DL': "D2 R", 'BL': "B2 R2"}


def brings(n):
    """TO_FRONT_RIGHT: each edge comes to the front right, whole; the one at front left stays; no edge and no centre is broken"""
    for e, moves in TO_FRONT_RIGHT.items():
        c = Cube(n).play(moves); w = c.moved()['wing']
        if {w[f'FR.{k}'][:2] for k in range(2, n) if 2 * k != n + 1} != {e} or any(k[:2] == 'FL' for k in w) or c.broken() or not c.same_colour(): return False
    return True


def row3(c):
    """The same with the third layer"""
    m = c.moved()['centre']; n = c.n
    return all(m[f'F({n - 2},{k})'][:4] == 'D(3,' for k in range(2, n)) and {k[0] for k in m} == {'F', 'D'}


def row(c):
    """The bottom's column next to the left is now in the front, next to the right; the centres of the other four faces stay; but
    edges are broken."""
    m = c.moved()['centre']; n = c.n
    return all(m[f'F({n - 1},{k})'][:4] == 'D(2,' for k in range(2, n)) and {k[0] for k in m} == {'F', 'D'} \
        and {'UF', 'DB'} <= set(c.broken())


def pair(layer):
    """The piece at front left in this layer (from the bottom) and the one at front right as far from the top change places; the rest
    of the edge at front left stays; no other edge is broken, every centre keeps its colour."""
    def right(c):
        m = c.moved(); w = m['wing']; k = layer(c.n) if callable(layer) else layer; here, there = f'FL.{k}', f'FR.{c.n + 1 - k}'
        return (w.get(here), w.get(there)) == (there, here) and [x for x in w if x[:2] == 'FL'] == [here] \
            and 'FL' not in m.get('midge', {}) and c.broken() == ['FL', 'FR'] and c.same_colour()
    return right


def flip(c):
    """The edge at front right is turned round, whole; four other edges change places, whole; front left stays."""
    m = c.moved(); w = m['wing']; n = c.n
    return all(w[f'FR.{k}'] == f'FR.{n + 1 - k}' for k in range(2, n) if 2 * k != n + 1) and (n % 2 == 0 or m['midge']['FR'] == 'turned') \
        and {k[:2] for k in w} == {'FR', 'DF', 'DR', 'UB', 'UL'} and not c.broken() and c.same_colour()


def opens_four(layer):
    """Four edge pieces of this layer go round, one from each of four edges; besides them only centre pieces move, each in
    its own face."""
    def right(c):
        m = c.moved(); k = c.n + 1 - layer
        return dict(m['wing']) == {f'UF.{layer}': f'UB.{layer}', f'UB.{layer}': f'DF.{k}', f'DF.{k}': f'DB.{k}', f'DB.{k}': f'UF.{layer}'} \
            and set(m) == {'wing', 'centre'} and c.same_colour() and c.broken() == ['DB', 'DF', 'UB', 'UF']
    return right


def turned_round(c):
    """Only the two pieces next to the corners of the edge top front change places, each turned round; centres keep their colour."""
    m = c.moved(); a, b = 'UF.2', f'UF.{c.n - 1}'
    return dict(m['wing']) == {a: b, b: a} and set(m) <= {'wing', 'centre'} and c.same_colour()


CHECKS = [  # name, moves, sizes, what it must do
    ("centres, easy: a row of the bottom to the front", "l' F2 l", SIZES, row),
    ("centres, easy: a row in the third layer", "3L' F2 3L", (6, 7), row3),
    ("centres, from the bottom, 4x4 letters", "l' F r F' l F r' F'", (4,), cycle('centre', "D(2,3)>F(2,3)>D(3,3)")),
    ("centres, from the bottom", "l' F 3L' F' l F 3L F'", SIZES, lambda c: cycle('centre', centre3(1, 2, 3, c.n)[1])(c)),
    ("centres, from the bottom, the middle layer", "l' F M' F' l F M F'", (5, 7), lambda c: cycle('centre', centre3(1, 2, c.n // 2 + 1, c.n)[1])(c)),
    ("centres, from the top, 4x4 letters", "l F r' F' l' F r F'", (4,), cycle('centre', "U(2,2)>F(2,3)>U(3,2)")),
    ("centres, from the top", "l F 3L F' l' F 3L' F'", SIZES, lambda c: cycle('centre', centre3(0, 2, 3, c.n)[1])(c)),
    ("centres: hole in column 2, row 2", "l' F r F' l F r' F'", SIZES, lambda c: cycle('centre', quarter(2, 2, c.n)[1])(c)),
    ("centres: hole in column 2, middle row", "l' F M' F' l F M F'", (5, 7), lambda c: cycle('centre', quarter(2, c.n // 2 + 1, c.n)[1])(c)),
    ("centres: hole in column 2, row 3", "l' F 3R F' l F 3R' F'", (6, 7), lambda c: cycle('centre', quarter(2, 3, c.n)[1])(c)),
    ("centres: hole in column 3, row 2", "3L' F r F' 3L F r' F'", (6, 7), lambda c: cycle('centre', quarter(3, 2, c.n)[1])(c)),
    ("centres: hole in column 3, row 3", "3L' F 3R F' 3L F 3R' F'", (6, 7), lambda c: cycle('centre', quarter(3, 3, c.n)[1])(c)),
    ("centres: hole in column 3, middle row", "3L' F M' F' 3L F M F'", (7,), cycle('centre', quarter(3, 4, 7)[1])),
    ("edges: slice, flip, slice back", PAIR, SIZES, pair(2)),
    ("edges: the same for the upper piece", f"u' {FLIP} u", SIZES, pair(lambda n: n - 1)),
    ("edges: the same, third layer", f"3D {FLIP} 3D'", (6, 7), pair(3)),
    ("edges: the upper piece, third layer", f"3U' {FLIP} 3U", (6, 7), pair(lambda n: n - 2)),
    ("edges: the flip alone", FLIP, SIZES, flip),
    ("one edge piece, to the right", "U R U' l' U R' U' l", SIZES, lambda c: cycle('wing', f"UF.2>FR.{c.n - 1}>UB.2")(c)),
    ("one edge piece, to the left", "U' L' U l' U' L U l", SIZES, cycle('wing', "UF.2>FL.2>UB.2")),
    ("one edge, a piece turned round", SIMPLE, SIZES, opens_four(2)),
    ("the same, third layer", SIMPLE.replace('r', '3R'), (6, 7), opens_four(3)),
    ("one edge, a piece turned round, opens nothing", CLEAN, SIZES, turned_round),
]


def basics(n):
    """The turns themselves: the letters mean what the page says, a turn four times is nothing, a commutator undone is nothing."""
    same = lambda a, b: Cube(n).play(a).state == Cube(n).play(b).state
    home = Cube(n).state
    assert Cube(n).play("R").colours()[[i for i, (p, f) in enumerate(stickers(n)[0]) if f == FACES['U'] and p[0] == n - 1][0]] == 'F', "R brings the front up"
    assert same("Rw", "R r") and same("r", "2R") and same("3Rw", "R r 3R") and same("r", f"{n - 1}L'") and same("x", ' '.join(f"{k}R" for k in range(1, n + 1)))
    assert same("3L'", "r") == (n == 4)
    if n % 2: assert same("M", f"{n // 2 + 1}L") and same("E", f"{n // 2 + 1}D") and same("S", f"{n // 2 + 1}F")
    for f in "UDLRFB":
        for tok in (f, f.lower(), f + "w", "3" + f): assert Cube(n).play(f"({tok})x4").state == home and same(tok + "2", f"{tok} {tok}")
    mix = ' '.join(random.Random(n).choice("U D L R F B u d l r f b Rw 3U x y".split()) + random.Random(n * k).choice(["", "'", "2"]) for k in range(40))
    assert Cube(n).play(mix + ' ' + inverse(mix)).state == home
    assert Cube(n).play("(R U R' U')x6").state == home
    c = Cube(n).play(mix); assert all(c.colours().count(f) == n * n for f in FACES)


def touched(n, moves):
    """The places (small cubes) whose piece changes"""
    return {stickers(n)[0][i][0] for i, j in enumerate(Cube(n).play(moves).state) if i != j}


def commutators():
    """Part 1: A and B have one place in common; what the four steps do with the white piece; three times is nothing."""
    for n in SIZES:
        for a, b in (("l'", "F r F'"), ("U R U'", "l'"), ("U' L' U", "l'")): assert len(touched(n, a) & touched(n, b)) == 1, (n, a, b)
    place = lambda moves: Cube(4).name(Cube(4).play(moves).state.index(next(i for i in range(96) if Cube(4).name(i) == 'D(2,3)')))
    assert place("l'") == 'F(2,3)' and place("l' F r F'")[0] == place("l' F r F' l")[0] == 'U' and place("l' F r F' l F r' F'") == 'F(2,3)'
    was, now = Cube(4).colours(), Cube(4).play("l' F r F' l F r' F'").colours()
    assert sorted(a + b for a, b in zip(was, now) if a != b) == ['DF', 'FD'] and Cube(4).play("(l' F r F' l F r' F')x3").colours() == was


def page():
    """Every sequence of three turns or more on the page and on the cheat sheets stands in CHECKS, whole or as a part of one that does."""
    text = ''
    for name in ('index.html', 'cheat-sheet.html', 'cheat-sheet-bw.html'):
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), name), encoding='utf-8') as f: text += f.read()
    known = {' '.join(flat(q)) for _, q, _, _ in CHECKS}; seen = set()
    for q in re.findall(r"<(?:code|pre)[^>]*>([^<]*)</", text):
        toks = q.split()
        if len(toks) > 2 and all(re.fullmatch(r"\d?[UDLRFBudlrfbMESxyz]w?[2']?", t) for t in toks) and not toks in (list('xyz'), list('MES')) \
                and any("'" in t or '2' in t[1:] for t in toks):
            assert any(f" {' '.join(toks)} " in f' {k} ' for k in known), ('on the page, not in CHECKS', q); seen.add(' '.join(toks))
    return len(seen)


def main():
    for n in SIZES:
        basics(n); print(f"ok  {n}x{n}  the letters of the moves")
        assert every_centre3(n); print(f"ok  {n}x{n}  centres, the commutator: any two different inner layers, from the bottom and from the top")
        assert every_quarter(n); print(f"ok  {n}x{n}  centres: a hole in the upper left quarter of the front, every column and row; with F these are all centre pieces")
        assert brings(n); print(f"ok  {n}x{n}  edges: one or two outer turns bring any edge to the front right, front left stays")
    for name, moves, sizes, right in CHECKS:
        for n in sizes: assert right(Cube(n).play(moves)), (name, moves, n, dict(Cube(n).play(moves).moved()))
        print("ok ", ' '.join(f"{n}x{n}" for n in sizes).ljust(16), moves.ljust(42), name)
    commutators(); print("ok  part 1: A and B have one place in common; the white piece goes where the page says; three times the eight turns is nothing")
    print(f"ok  the page: {page()} different sequences, all in CHECKS")
    print("all right")


if __name__ == '__main__': main()
