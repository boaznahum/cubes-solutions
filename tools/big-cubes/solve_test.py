"""Big cubes: centres and edges of mixed cubes, done only by the rules that stand on the page guides/big-cubes/, in the order of the page.

  python3 tools/big-cubes/solve_test.py                 1000 mixed cubes of 4x4 and 5x5, 100 of 6x6, 30 of 7x7; prints how often each part came up
  python3 tools/big-cubes/solve_test.py N COUNT [SEED]  COUNT cubes of one size

It looks only at colours, as a reader does, and every condition below is a sentence of the page. A cube that isn't finished, or a part
that goes round in a circle, stops it with the scramble. Rules changed here: change the page too, and the other way round."""
import multiprocessing, os, random, sys
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../guides/big-cubes'))
from model import FACES, FLIP, TO_FRONT_RIGHT, Cube, stickers

TURNS = ('', "'", '2')


class Hands:
    """A cube in the hands: sees colours, turns, counts."""
    def __init__(s, n, mix):
        s.n, s.mix, s.c, s.count, s.part5 = n, mix, Cube(n).play(mix), Counter(), 0
        at = lambda x, y, z, f: stickers(n)[1][tuple(2 * v - n - 1 for v in (x, y, z)), FACES[f]]
        r = range(2, n); s.r = r
        s.at = {**{('F', a, b): at(a, b, n, 'F') for a in r for b in r}, **{('B', a, b): at(a, b, 1, 'B') for a in r for b in r},
                **{('D', a, b): at(a, 1, b, 'D') for a in r for b in r}, **{('U', a, b): at(a, n, b, 'U') for a in r for b in r},
                **{('L', a, b): at(1, a, b, 'L') for a in r for b in r}, **{('R', a, b): at(n, a, b, 'R') for a in r for b in r}}
        # the twelve edges: for each layer the two stickers, the first on the first letter's side
        s.edge = {}
        xyz = {'U': (1, n), 'D': (1, 1), 'F': (2, n), 'B': (2, 1), 'R': (0, n), 'L': (0, 1)}
        for e in 'FL FR BL BR UF UB UL UR DF DB DL DR'.split():
            free = ({0, 1, 2} - {xyz[f][0] for f in e}).pop(); s.edge[e] = []
            for k in r:
                v = [0, 0, 0]; v[free] = k
                for f in e: v[xyz[f][0]] = xyz[f][1]
                s.edge[e].append((at(*v, e[0]), at(*v, e[1])))
    def do(s, moves): s.c.play(moves)
    def see(s, i):
        return NAMES[s.n][s.c.state[i]]
    def centre(s, f): return [s.see(s.at[f, a, b]) for a in s.r for b in s.r]
    def done(s, e): return len({(s.see(i), s.see(j)) for i, j in s.edge[e]}) == 1
    def open(s): return [e for e in s.edge if not s.done(e)]


NAMES = {n: [next(k for k, v in FACES.items() if v == f) for _, f in stickers(n)[0]] for n in range(4, 9)}


# ---- centres -----------------------------------------------------------------------------------------------------------
def build(h, want, closed):
    """The front becomes this colour. closed: the colours whose centres are finished."""
    n, r = h.n, h.r
    for _ in range(40 * n * n):
        if set(h.centre('F')) == {want}: return
        if row(h, want) or three(h, want): continue
        # no piece of this colour on the four sides round the front: it is at the back. Hold an open side in front, the back at the bottom
        for look, back in (("x", "x'"), ("z x", "x' z'"), ("z2 x", "x' z2"), ("z' x", "x' z")):
            h.do(look)
            if len(set(h.centre('F'))) > 1 or h.centre('F')[0] not in closed:
                if three(h, want, sides=('',)): h.count['from the back'] += 1; h.do(back); break
            h.do(back)
        else: raise SystemExit(f'no piece found: {n} {h.mix}')
    raise SystemExit(f'centres go round in a circle: {n} {h.mix}')


def row(h, want):
    """The easy way: a column of the bottom has more of the colour than the column of the front that it replaces."""
    n = h.n; best = None
    for z in ('',) + tuple('z' + t for t in TURNS):                         # which side is at the bottom
        if z: h.do(z)
        for d in ('',) + tuple('D' + t for t in TURNS):
            if d: h.do(d)
            for f in ('',) + tuple('F' + t for t in TURNS):
                if f: h.do(f)
                for a in range(2, n // 2 + 1):
                    gain = sum((h.see(h.at['D', a, k]) == want) - (h.see(h.at['F', n + 1 - a, k]) == want) for k in h.r)
                    if gain > 1: h.do(f"{a}L' F2 {a}L"); h.count['easy row'] += 1; h.do(back(z) if z else ''); return True
                if f: h.do(back(f))
            if d: h.do(back(d))
        if z: h.do(back(z))
    return False


def three(h, want, sides=('', 'z', "z'", 'z2')):
    """The commutator: the hole in the upper left quarter of the front, in column a from the left and row k from the top; the wanted
    piece at the bottom, where the layer of the hole would bring it to the hole."""
    n = h.n
    for z in sides:
        if z: h.do(z)
        if want in h.centre('D'):
            for f in ('',) + tuple('F' + t for t in TURNS):
                if f: h.do(f)
                for d in ('',) + tuple('D' + t for t in TURNS):
                    if d: h.do(d)
                    for a in range(2, n // 2 + 1):
                        for k in range(2, (n + 1) // 2 + 1):
                            b = n + 1 - k
                            if h.see(h.at['F', a, b]) != want and h.see(h.at['D', a, b]) == want:
                                h.do(f"{a}L' F {k}R F' {a}L F {k}R' F'"); h.count['commutator'] += 1; h.do(back(z) if z else ''); return True
                    if d: h.do(back(d))
                if f: h.do(back(f))
        if z: h.do(back(z))
    return False


def back(t): return t if t[-1] == '2' else t[:-1] if t[-1] == "'" else t + "'"


def centres(h):
    n, mid = h.n, h.n // 2 + 1
    if n % 2:                                                               # the fixed middle says the colour
        for t in ('', 'x', "x'", 'x2', 'y', "y'"):
            if t: h.do(t)
            if h.see(h.at['F', mid, mid]) == 'D': break
            if t: h.do(back(t))
    build(h, 'D', ''); h.do('y2'); build(h, 'U', 'D'); h.do('x')            # white, yellow behind it; then yellow up
    closed = 'UD'
    for home in 'FRB':                                                      # blue; on its right red; on its right green; orange is left over
        want = h.see(h.at['F', mid, mid]) if n % 2 else home
        build(h, want, closed); closed += want; h.do('y')
    assert all(len(set(h.centre(f))) == 1 for f in FACES), (n, h.mix)


# ---- edges -------------------------------------------------------------------------------------------------------------
TO_FL = {'FL': '', 'FR': 'y', 'BR': 'y2', 'BL': "y'", 'UF': "z'", 'UR': "z' x'", 'DF': 'z', 'UL': "L", 'DL': "L'", 'UB': "U' L", 'DB': "D L'", 'DR': "D2 L'"}
TO_FR = {'FR': '', **TO_FRONT_RIGHT}


def edges(h):
    n = h.n; mid = n // 2 + 1
    for _ in range(60 * n):
        still = h.open()
        if not still: return
        if len(still) == 1: turned(h, still[0]); continue
        h.do(TO_FL[still[0]]); assert not h.done('FL')
        for _ in range(4 * n):
            if h.done('FL') or h.open() == ['FL']: break                   # finished; or the only one left: part 5
            one(h, mid)
        else: raise SystemExit(f'an edge goes round in a circle: {n} {h.mix}')
        h.count['edge'] += 1
    raise SystemExit(f'edges go round in a circle: {n} {h.mix}')


def one(h, mid):
    """One more piece of the edge at front left: the middle piece there (even cube: the upper one of the two) says the colours."""
    n = h.n; see = lambda e, k: tuple(h.see(i) for i in h.edge[e][k - 2])
    front, left = see('FL', mid)
    for e, get in TO_FR.items():
        if any(set(see(e, k)) == {front, left} for k in h.r):
            if get: h.do(get)
            k = next(k for k in h.r if set(see('FR', k)) == {front, left})
            if see('FR', k)[0] != front:                                    # not the same colour in front: the flip alone first
                h.do(FLIP); h.count['flip alone'] += 1; k = n + 1 - k; assert see('FR', k)[0] == front
            hole = n + 1 - k                                                # upper piece: into the lower half, and the other way round
            assert see('FL', hole) != (front, left), 'the place is taken'
            assert n > 4 or hole == 2, 'a 4x4 needs only the slice d'
            s = f"{hole}D" if hole <= n // 2 else f"{n + 1 - hole}U'"
            h.do(f"{s} {FLIP} {back(s)}"); h.count['slice, flip, slice back'] += 1
            assert see('FL', hole) == (front, left)
            return
    # the piece is in the edge at front left itself, turned round: another open edge to the front right, and the same sequence takes it out
    still = h.open(); e = next(e for e in still if e != 'FL')
    if TO_FR[e]: h.do(TO_FR[e])
    k = next(k for k in h.r if see('FL', k) == (left, front)); s = f"{k}D" if k <= n // 2 else f"{n + 1 - k}U'"
    h.do(f"{s} {FLIP} {back(s)}"); h.count['taken out of its own edge, part ' + ('3' if len(still) > 2 else '4')] += 1


def turned(h, e):
    """One edge left: bring it to the top front. Which layer differs from the middle piece? For that layer (r' U2) x4 r'."""
    n = h.n; h.do({'UF': '', 'UR': 'U', 'UL': "U'", 'UB': 'U2', 'FL': "F", 'FR': "F'", 'DF': 'F2', 'DR': "D' F2", 'DL': 'D F2', 'DB': 'D2 F2', 'BR': "R2 F'", 'BL': "L2 F"}[e])
    assert h.open() == ['UF'], h.open()
    see = lambda k: tuple(h.see(i) for i in h.edge['UF'][k - 2])
    k = next(k for k in range(2, n // 2 + 1) if see(k) != see(n // 2 + 1))
    h.do(f"{k}R' U2 " * 4 + f"{k}R'"); h.count['one edge, turned round'] += 1; h.part5 += 1
    assert h.part5 <= (n - 3) // 2, (n, 'part 5 too often', h.mix)


def mix(n, rnd): return ' '.join(rnd.choice([f"{k}{f}" for f in 'UDLRFB' for k in range(1, n // 2 + 1)]) + rnd.choice(['', "'", '2']) for _ in range(15 * n))


def part(job):
    """Some cubes of one size, in a process of their own: what came up"""
    n, count, seed = job; rnd = random.Random(seed); total, five = Counter(), Counter()
    for _ in range(count):
        h = Hands(n, mix(n, rnd)); centres(h); edges(h)
        assert not h.open() and all(len(set(h.centre(f))) == 1 for f in FACES), (n, h.mix)
        assert [h.centre(f)[0] for f in 'UDLRFB'] in HOLDS, ('wrong order of the colours', n, h.mix)
        total += h.count; five[h.part5] += 1
    return n, count, total, five


def run(jobs, seed=1, size=25):
    """The cubes of all sizes in parts of 25, the long ones first, as many at once as the computer has processors"""
    parts = [(n, min(size, count - i), f'{seed}-{n}-{i}') for n, count in sorted(jobs, reverse=True) for i in range(0, count, size)]
    sums = {n: [0, Counter(), Counter()] for n, _ in jobs}
    with multiprocessing.Pool() as pool:
        for n, count, total, five in pool.imap_unordered(part, parts): sums[n][0] += count; sums[n][1] += total; sums[n][2] += five
    for n, count in jobs:
        ready, total, five = sums[n]; assert ready == count
        print(f"{n}x{n}: {ready} of {count} cubes, centres and edges done. 'One edge, a piece turned round' came up: "
              + ', '.join(f"{k} times in {v} cubes" for k, v in sorted(five.items())))
        print('      on average for one cube: ' + ', '.join(f"{k} {v / count:.2g}" for k, v in total.most_common()))


def holds():
    out = []
    for a in ('', 'x', 'x2', "x'", 'z', "z'"):
        for b in ('', 'y', 'y2', "y'"):
            c = Cube(4).play(f'{a} {b}'); at = {f: next(i for i, (p, q) in enumerate(stickers(4)[0]) if q == FACES[f]) for f in 'UDLRFB'}
            out.append([NAMES[4][c.state[at[f]]] for f in 'UDLRFB'])
    return out


HOLDS = holds()

if __name__ == '__main__':
    a = [int(x) for x in sys.argv[1:]]
    run([a[:2]], *a[2:]) if a else run([(4, 1000), (5, 1000), (6, 100), (7, 30)])
    print('all right')
