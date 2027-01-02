"""4x4: mixed cubes, from "centres and pairs done" to solved, by the text of guides/4x4/ and of guides/beginner-3x3/ alone.

  python3 tools/4x4/solve_test.py [COUNT] [SEED]     2000 cubes (some seconds); prints how often the special cases A and B came up, and the turns
                                                     with the short and with the long sequence for A

Every cube is mixed with outer turns; in half of them one pair is flipped, in half two pairs are swapped, so a quarter each has none, A, B, both.
What was put in is never used for a decision: `Hands` shows only colours. It is compared at the end, with what came up.

The steps of the 3x3 are those of guides/beginner-3x3/model.py (`Solver`, for 4a the two sequences of "Advanced"): the colours of the 4x4 are
read as a 3x3, its solver says the turns, and they are played on the 4x4. Joining pairs: `join`, by the text of guides/big-cubes/, part 3;
to be replaced by tools/big-cubes/solve_test.py when that is on main, which also does the centres (#344)."""
import importlib.util, itertools, multiprocessing, os, random, sys
from collections import Counter
from functools import lru_cache
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, path)); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m); return m


four, three = load('model_4x4', 'guides/4x4/model.py'), load('model_3x3', 'guides/beginner-3x3/model.py')
for f in ('quarter', 'mul', 'app', 'transpose'): setattr(three, f, lru_cache(None)(getattr(three, f)))    # the same few turns again and again

PLACES, NUMBER = four.big.stickers(4)
COLOUR = [three.COLOUR[four.big.NAME[face]] for _, face in PLACES]       # of each sticker, on the solved cube
AXIS = {n: next((k, v) for k, v in enumerate(n) if v) for n in three.NORMAL.values()}


def seen_at(p):
    """The stickers of the 4x4 that stand for the place p of a 3x3: for each side of p a list, piece by piece."""
    small = itertools.product(*[(3 * v,) if v else (-1, 1) for v in p])
    return list(zip(*[[NUMBER[q, AXIS[n]] for n in three.normals(p)] for q in small]))


SEEN = {p: seen_at(p) for p in three.PIECES}
ROTATIONS = {three.I}
while len(ROTATIONS) < 24: ROTATIONS |= {three.mul(three.quarter(ax, 1), o) for o in ROTATIONS for ax in range(3)}
PIECE = {}                                                               # place and its colours -> which piece of a 3x3, and how it is turned
for home in three.PIECES:
    for o in ROTATIONS:
        p = three.app(o, home); PIECE[p, tuple(three.COLOUR[three.FACE_OF[three.app(three.transpose(o), n)]] for n in three.normals(p))] = home, o
EDGE = {name: three.pos(name) for name in 'UF UB UL UR DF DB DL DR FL FR BL BR'.split()}
WHOLE = [f'{a} {b}'.split() for a in ('', 'x', 'x2', "x'", 'z', "z'") for b in ('', 'y', 'y2', "y'")]
# guides/big-cubes/, part 3: the outer turns that bring an edge to the front right, front left stays
TO_FRONT_RIGHT = {'FR': '', 'UR': "R'", 'DR': 'R', 'BR': 'R2', 'UF': "U' R'", 'UB': "U R'", 'UL': "U2 R'", 'DF': 'D R', 'DB': "D' R", 'DL': 'D2 R', 'BL': 'B2 R2'}


class Hands:
    """A 4x4 in the hands: sees colours, turns, counts the turns (not those of the whole cube)."""
    def __init__(s, cube): s.cube, s.turns, s.came = cube, 0, Counter()
    def do(s, moves):
        s.cube.play(moves); s.turns += sum(m[0] not in 'xyz' for m in four.flat(moves))
    def see(s, i): return COLOUR[s.cube.state[i]]
    def pieces(s, name):
        """The two pieces of an edge, the lower (or left, or back) one first: each with its two colours"""
        sides = SEEN[EDGE[name]]; order = {n: k for k, n in enumerate(three.normals(EDGE[name]))}
        a, b = (sides[order[three.NORMAL[f]]] for f in name)
        return [(s.see(i), s.see(j)) for i, j in zip(a, b)]
    def open(s): return [e for e in EDGE if len(set(s.pieces(e))) > 1]

    def as_3x3(s):
        """What the eye sees when a pair is one edge and four centre pieces are one centre"""
        st = {}
        for p, sides in SEEN.items():
            looks = [{s.see(i) for i in side} for side in sides]
            assert all(len(x) == 1 for x in looks), 'a centre or a pair is not whole'
            st[p] = PIECE[p, tuple(x.pop() for x in looks)]
        return st
    def step(s, *names):
        """Steps of the 3x3 guide"""
        solver = three.Solver(s.as_3x3())
        for name in names: getattr(solver, name)()
        s.do(' '.join(solver.moves))

    # ---- step 2 of the page, by the text of guides/big-cubes/
    def join(s):
        for _ in range(12):
            if not s.open(): return
            for hold in WHOLE:                                           # turn the whole cube until an open edge is at the front left
                s.do(' '.join(hold))
                if 'FL' in s.open(): break
                s.do(four.inverse(' '.join(hold)))
            lower, upper = s.pieces('FL')                                # the upper one says the two colours
            at = next(e for e in s.open() if e != 'FL' and any(set(q) == set(upper) for q in s.pieces(e)))
            s.do(TO_FRONT_RIGHT[at])
            right = next(q for q in s.pieces('FR') if set(q) == set(upper))
            if right[0] != upper[0]: s.do(four.FLIP)                     # the colours in front are different
            s.do(four.PAIR); assert len(set(s.pieces('FL'))) == 1
        assert not s.open(), 'the pairs are not joined'

    # ---- steps 3 to 5 of the page
    def up(s, name): return s.pieces(name)[0][0] == 'yellow'
    def solve(s, long):
        s.step('cross', 'corners', 'middle')
        if sum(s.up(e) for e in ('UF', 'UR', 'UB', 'UL')) in (1, 3):      # special case A
            s.came['A'] += 1
            while s.up('UF'): s.do('U')
            if long: s.do(four.FLIPPED_LONG)
            else:
                s.do(four.FLIPPED); assert sorted(s.open()) == ['DB', 'DF', 'UB', 'UF']
                s.join(); return s.solve(long)                           # the 3x3 part once more from its start
        s.step('yellow_cross', 'cross_sides')
        for _ in range(2):
            if s.corners_in_place(): break
            s.do(four.CORNERS)                                           # none: once or twice
        n = s.corners_in_place(); assert n in (1, 2, 4), n
        if n == 2:                                                       # special case B
            s.came['B'] += 1; s.do(four.SWAP)
            s.step('cross_sides'); assert s.corners_in_place() != 2, 'B a second time'
        s.step('corner_places', 'corner_twists')
        assert all(len({s.see(i) for i, (_, f) in enumerate(PLACES) if f == face}) == 1 for face in AXIS.values()), 'not solved'
    def corners_in_place(s):
        solver = three.Solver(s.as_3x3()); return sum(solver.in_place(three.pos(k)) for k in four.TOP)


def one(job):
    """One cube, solved twice: with the short and with the long sequence for A"""
    seed, i = job; rnd = random.Random(f'{seed}-{i}'); a, b = i % 2, i // 2 % 2
    mix = lambda: ' '.join(rnd.choice('UDLRFB') + rnd.choice(["", "'", "2"]) for _ in range(20))
    moves = ' '.join([mix(), four.FLIPPED_LONG if a else '', mix(), four.SWAP if b else '', mix()]); out = []
    for long in (False, True):
        h = Hands(four.cube(moves)); h.solve(long)
        assert h.came['A'] == a, ('A came up', h.came['A'], 'times, put in', a)     # also: never a second time
        assert h.came['B'] <= 1 and (h.came['B'] == b or (a and not long)), ('B', h.came['B'], b)
        out.append((h.came['A'], h.came['B'], h.turns))
    return out


def main(count=2000, seed=1):
    page = [m for _, m in four.page_sequences()]
    for q in (four.FLIPPED, four.FLIPPED_LONG, four.SWAP, four.CORNERS): assert four.flat(q) in page, f'not on the page: {q}'
    with multiprocessing.Pool() as pool: done = pool.map(one, [(seed, i) for i in range(count)], chunksize=25)
    print(f'{count} cubes, centres and pairs done, mixed: all solved, with the short and with the long sequence for A')
    for k, name in enumerate(('short', 'long')):
        rows = [d[k] for d in done]; kinds = Counter((a, b) for a, b, _ in rows)
        print(f'A {name:5}: ' + ', '.join(f"{t} {kinds[key]}" for t, key in (('no case', (0, 0)), ('only A', (1, 0)), ('only B', (0, 1)), ('A and B', (1, 1))))
              + f"; A a second time: {sum(a > 1 for a, _, _ in rows)}")
        mean = lambda v: f'{sum(v) / len(v):.0f}' if v else '-'
        print('         turns on average: ' + ', '.join(f"{t} {mean([n for a, b, n in rows if (a, b) == key])}" for t, key in
              (('no case', (0, 0)), ('only A', (1, 0)), ('only B', (0, 1)), ('A and B', (1, 1)))) + f", all {mean([n for *_, n in rows])}")
    print('all right')


if __name__ == '__main__': main(*[int(x) for x in sys.argv[1:]])
