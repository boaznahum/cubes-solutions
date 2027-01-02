"""4x4: mixed cubes solved by the text of guides/4x4/, guides/big-cubes/ and guides/beginner-3x3/ alone.

  python3 tools/4x4/solve_test.py [COUNT] [SEED]     2000 fully mixed cubes, and 400 more with the special cases put in; prints how often A and B
                                                     came up, and the turns with the short and with the long sequence for A

Fully mixed: every layer turned, 60 turns; steps 1 to 3 of the page. The 400 more: centres and pairs stay done, in half of them one pair is flipped,
in half two pairs are swapped; what was put in is compared at the end with what came up, and never used for a decision: `Hands` shows only colours.

Nothing is written here a second time. Centres and pairs: tools/big-cubes/solve_test.py. The steps of the 3x3: `Solver` in
guides/beginner-3x3/model.py (for 4a the two sequences of "Advanced"): the colours of the 4x4 are read as a 3x3, its solver says the turns, and
they are played on the 4x4. Here: only what stands on the 4x4 page, when to look for A and B and what to do."""
import importlib.util, itertools, multiprocessing, os, random, sys
from collections import Counter
from functools import lru_cache
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, path)); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m); return m


four, three = load('model_4x4', 'guides/4x4/model.py'), load('model_3x3', 'guides/beginner-3x3/model.py')
pairing = load('solve_big_cubes', 'tools/big-cubes/solve_test.py')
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


class Same(pairing.Hands):
    """The same cube in the hands of the program of the big cubes; its turns are counted here"""
    def __init__(s, hands): super().__init__(4, ''); s.c, s.do = hands.cube, hands.do


class Hands:
    """A 4x4 in the hands: sees colours, turns, counts the turns (not those of the whole cube)."""
    def __init__(s, cube): s.cube, s.done, s.came = cube, [], Counter()
    def do(s, moves):
        """Two turns of one layer after each other are one turn, or none: a program turns a layer to look, and turns it back."""
        s.cube.play(moves)
        for m in four.flat(moves):
            layer, n = m.rstrip("2'") if m[-1] in "2'" else m, {"'": 3, '2': 2}.get(m[-1], 1)
            if layer in 'udlrfb': layer = '2' + layer.upper()
            if s.done and s.done[-1][0] == layer: n = (n + s.done.pop()[1]) % 4
            if n: s.done.append((layer, n))
    @property
    def turns(s): return sum(layer[0] not in 'xyz' for layer, _ in s.done)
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

    # ---- steps 1 and 2 of the page, by the text of guides/big-cubes/
    def centres(s): pairing.centres(Same(s))
    def join(s): pairing.edges(Same(s)); assert not s.open(), 'the pairs are not joined'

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
    """One cube, solved twice: with the short and with the long sequence for A. Each time: A, B, all turns, those of centres and pairs."""
    seed, i, full = job; rnd = random.Random(f'{seed}-{i}-{full}'); a, b = i % 2, i // 2 % 2; out = []
    turns = lambda letters, n: ' '.join(rnd.choice(letters) + rnd.choice(["", "'", "2"]) for _ in range(n))
    mix = turns('UDLRFBudlrfb', 60) if full else ' '.join(
        [turns('UDLRFB', 20), four.FLIPPED_LONG if a else '', turns('UDLRFB', 20), four.SWAP if b else '', turns('UDLRFB', 20)])
    for long in (False, True):
        h = Hands(four.cube(mix)); before = 0
        if full: h.centres(); h.join(); before = h.turns
        h.solve(long); out.append((h.came['A'], h.came['B'], h.turns, before))
        assert h.came['A'] <= 1 and h.came['B'] <= 1, ('a special case twice', h.came, mix)
        if not full: assert h.came['A'] == a and (h.came['B'] == b or (a and not long)), ('not what was put in', h.came, a, b, mix)
    assert out[0][0] == out[1][0]
    return out


def main(count=2000, seed=1, known=400):
    page = [m for _, m in four.page_sequences()]
    for q in (four.FLIPPED, four.FLIPPED_LONG, four.SWAP, four.CORNERS, four.PAIR, four.FLIP): assert four.flat(q) in page, f'not on the page: {q}'
    jobs = [(seed, i, True) for i in range(count)] + [(seed, i, False) for i in range(known)]
    with multiprocessing.Pool() as pool: done = pool.map(one, jobs, chunksize=20)
    kinds = (('no case', (0, 0)), ('only A', (1, 0)), ('only B', (0, 1)), ('A and B', (1, 1))); mean = lambda v: f'{sum(v) / len(v):.0f}' if v else '-'
    for text, part in ((f'{count} fully mixed cubes', done[:count]), (f'{known} cubes with centres and pairs done, A and B put in', done[count:])):
        print(f'{text}: all solved, with the short and with the long sequence for A')
        for k, name in enumerate(('short', 'long')):
            rows = [d[k] for d in part]; n = len(rows) or 1
            print(f'  A {name:5}: ' + ', '.join(f"{t} {sum(x[:2] == key for x in rows)}" for t, key in kinds)
                  + f"; A in {100 * sum(x[0] for x in rows) / n:.0f} %, B in {100 * sum(x[1] for x in rows) / n:.0f} %, never twice")
            print('           turns on average: ' + ', '.join(f"{t} {mean([x[2] for x in rows if x[:2] == key])}" for t, key in kinds)
                  + f", all {mean([x[2] for x in rows])} (centres and pairs at the start: {mean([x[3] for x in rows])})")
    print('all right')


if __name__ == '__main__': main(*[int(x) for x in sys.argv[1:]])
