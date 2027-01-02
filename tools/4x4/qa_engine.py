"""The QA's own test of the 4x4 app's engine (#350): apps/4x4/test/ask.mjs solves mixed cubes, and here they are played on another cube than
the app's and the guide's (the one of qa_model.py), with own eyes: nothing that the app says about itself is believed.

Run:  python3 tools/4x4/qa_engine.py [ROOT] [COUNT] [SEED]      (ROOT: another checkout; 1,000 cubes, each in Beginner and Advanced: about 20 s)

Checked for every cube: each sequence stands on a page, letter by letter; the steps come in the guide's order, and only special case A goes
back to the pairs, only B to the side colours; after the centres they are whole and in the right order, after the pairs all 12 are joined; then
only outer layers turn, but for A and B; A is played exactly when one or three yellow pairs face up, the short one in Beginner and the long one in Advanced, B exactly when just
two corners are in their places; at the end the cube is solved."""
import json, multiprocessing, multiprocessing.pool, os, random, re, subprocess, sys
from collections import Counter
from functools import lru_cache
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, '../..')
AX = {'R': (0, 1), 'L': (0, -1), 'U': (1, 1), 'D': (1, -1), 'F': (2, 1), 'B': (2, -1)}
FACE = {v: k for k, v in AX.items()}
PLACES = [tuple(p) for a, s in AX.values() for u in (-3, -1, 1, 3) for v in (-3, -1, 1, 3) for p in [[u, v][:a] + [4 * s] + [u, v][a:]]]
NUMBER = {p: i for i, p in enumerate(PLACES)}
face = lambda p: next(FACE[a, 1 if p[a] > 0 else -1] for a in range(3) if abs(p[a]) == 4)
SIDES = [frozenset(FACE[a, 1 if p[a] > 0 else -1] for a in range(3) if abs(p[a]) >= 3) for p in PLACES]
SIDE = [face(p) for p in PLACES]


@lru_cache(None)
def turn(t):
    """For each place the place from which its sticker comes"""
    f, wide, much = re.fullmatch(r"([UDLRFBudlrfbxyz])(w?)(['2]?)", t).groups()
    a, s = AX[{'x': 'R', 'y': 'U', 'z': 'F'}.get(f, f.upper())]
    on = {-4, -3, -1, 1, 3, 4} if f in 'xyz' else {1, 3, 4} if wide else {3, 4} if f.isupper() else {1}
    b, c = (a + 1) % 3, (a + 2) % 3; come = list(range(96))
    for p in PLACES:
        if s * p[a] not in on: continue
        q = p
        for _ in range({'': 1, '2': 2, "'": 3}[much]): n = list(q); n[b], n[c] = s * q[c], -s * q[b]; q = tuple(n)
        come[NUMBER[q]] = NUMBER[p]
    return come


class Cube:
    def __init__(s): s.c = SIDE[:]                          # colours, named by the side that they have on the solved cube
    def play(s, moves):
        for t in moves: s.c = [s.c[i] for i in turn(t)]
    def at(s, *sides):                                      # the colours of a place by its sides: for an edge both pieces
        return {f: {s.c[i] for i in range(96) if SIDES[i] == frozenset(sides) and SIDE[i] == f} for f in sides}
    def centre(s, f): return s.at(f)[f]
    def whole(s): return all(len(s.centre(f)) == 1 for f in 'UDLRFB')
    def order(s):                                           # are the six colours as on a solved cube, held in some way?
        m = {f: next(iter(s.centre(f))) for f in 'UDLRFB'}; back = {frozenset(x) for x in ('UD', 'LR', 'FB')}
        round_ = lambda a, b, c: {'U': (1, 1), 'D': (1, -1), 'R': (0, 1), 'L': (0, -1), 'F': (2, 1), 'B': (2, -1)}[a] and hand(a, b, c)
        return all(frozenset((m[x], m[y])) in back for x, y in ('UD', 'LR', 'FB')) and round_(m['U'], m['F'], m['R']) == hand('U', 'F', 'R')
    def joined(s): return all(len(v) == 1 for e in EDGES for v in s.at(*e).values())
    def up(s): return sum(s.at('U', f)['U'] == s.centre('U') for f in 'FRBL')
    def home(s):                                            # corners of the top in their places, turned or not
        return sum({x for v in s.at('U', a, b).values() for x in v} == {x for f in ('U', a, b) for x in s.centre(f)} for a, b in ('FR', 'RB', 'BL', 'LF'))
    def solved(s): return all(len({s.c[i] for i in range(96) if SIDE[i] == f}) == 1 for f in 'UDLRFB')


def hand(a, b, c):
    v = [[AX[x][1] if AX[x][0] == i else 0 for i in range(3)] for x in (a, b, c)]
    return (v[0][0] * (v[1][1] * v[2][2] - v[1][2] * v[2][1]) - v[0][1] * (v[1][0] * v[2][2] - v[1][2] * v[2][0]) + v[0][2] * (v[1][0] * v[2][1] - v[1][1] * v[2][0]))


EDGES = ['UF', 'UR', 'UB', 'UL', 'DF', 'DR', 'DB', 'DL', 'FR', 'FL', 'BR', 'BL']
ORDER = ['centres', 'pairs', 'cross', 'corners', 'middle', 'up', 'sides', 'places', 'twist']
SHORT, LONG, SWAP = "r' U2 r' U2 r' U2 r' U2 r'", "r' U2 l F2 l' F2 r2 U2 r U2 r' U2 F2 r2 F2", "r2 U2 r2 Uw2 r2 Uw2 U2"


def pages():
    """All text of the three pages with moves in it, tags away, repeats written out"""
    text = ''
    for g in ('4x4', 'big-cubes', 'beginner-3x3'):
        t = open(os.path.join(ROOT, 'guides', g, 'index.html'), encoding='utf-8').read()
        t = re.sub(r'<br ?/?>', ' ', t); t = re.sub(r'<[^>]*>', '|', t).replace('&#39;', "'").replace('’', "'")
        t = re.sub(r"\(([^()|]*)\) ?[×x](\d)", lambda m: ' '.join([m[1]] * int(m[2])), t); text += re.sub(r'\([^()]*(?:face|whole cube)[^()]*\)|and turn the cube back:|\bthen\b|[|,]', ' ', re.sub(r'\|', '', t))
    return re.sub(r'\s+', ' ', text)


def on_page(m, text):
    """As it stands there, or all of it twice ("do it twice")"""
    half = m.split(); half = ' '.join(half[:len(half) // 2]) if half[:len(half) // 2] * 2 == half else m
    return m in text or half in text


def check(pair):
    job, line = pair; job, got = json.loads(job), json.loads(line); c = Cube(); c.play(job['scramble'].split()); long = job['way'] == 'advanced'
    if 'error' in got: return f"{job}: the engine says {got['error']}"
    now, a, b, turns, said = 0, 0, 0, 0, set()
    last = None
    for s in got['steps']:
        if not s['before'] + s['moves'] + s['after']: continue            # only words
        moves, k = ' '.join(s['moves']), ORDER.index(s['step']); where = f"{job['way']} {job['scramble']}: {s['step']} {s['name']} {moves}"
        if moves in (SHORT, LONG):
            if c.up() not in (1, 3): return where + f': A with {c.up()} pairs up'
            if (moves == LONG) != long: return where + ': the other way\'s sequence'
            a += 1
        elif moves == SWAP:
            if c.home() != 2: return where + f': B with {c.home()} corners home'
            b += 1
        elif s['step'] == 'up' and s['name'] == 'cross-up' and c.up() in (1, 3): return where + ': A was not seen'
        elif s['step'] == 'places' and s['name'] == 'places' and c.home() == 2: return where + ': B was not seen'
        elif k >= 2 and any(t[0].islower() and t[0] not in 'xyz' or 'w' in t for t in s['before'] + s['moves'] + s['after']): return where + ': an inner layer'
        if k < now and not (s['step'] in ('pairs', 'cross') and a and not long or s['step'] == 'sides' and b): return where + f': back from {ORDER[now]}'
        if k >= 1 and now == 0 and not (c.whole() and c.order()): return where + ': the centres are not done'
        if k >= 2 and not c.joined(): return where + ': a pair is open'
        now = k
        for t in s['before'] + s['moves'] + s['after']: c.play([t]); turns += t[0] not in 'xyz' and t.strip("2'") != last; last = t.strip("2'") if t[0] not in 'xyz' else last
        if s['name'] not in ('hold', 'set', 'again') and len(s['moves']) > 2: said.add(moves)
    if not c.solved(): return f'{job}: not solved'
    if a > 1 or b > 1: return f'{job}: A {a} times, B {b} times'
    return job['way'], a, b, turns, said


def main(count=1000, seed=1):
    r = random.Random(f'qa{seed}'); jobs = []
    for _ in range(count):
        mix = ' '.join(r.choice('UDLRFBudlrfb') + r.choice(["", "'", "2"]) for _ in range(50))
        jobs += [json.dumps({'scramble': mix, 'way': w}) for w in ('beginner', 'advanced')]
    n = os.cpu_count() or 2; parts = [jobs[i::n] for i in range(n)]
    run = [subprocess.Popen(['node', os.path.join(ROOT, 'apps/4x4/test/ask.mjs')], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) for _ in parts]
    with multiprocessing.pool.ThreadPool(n) as t: outs = t.starmap(lambda p, q: p.communicate('\n'.join(q) + '\n')[0].splitlines(), list(zip(run, parts)))
    pairs = [x for q, o in zip(parts, outs) for x in zip(q, o)]; assert len(pairs) == len(jobs), (len(pairs), len(jobs))
    with multiprocessing.Pool() as pool: got = pool.map(check, pairs, chunksize=20)
    wrong = [g for g in got if isinstance(g, str)]; fine = [g for g in got if not isinstance(g, str)]
    for w in wrong[:8]: print('WRONG', w)
    text = pages(); said = set().union(*[g[4] for g in fine]) if fine else set(); off = sorted(m for m in said if not on_page(m, text))
    for m in off: print('NOT ON A PAGE', m)
    for way in ('beginner', 'advanced'):
        g = [x for x in fine if x[0] == way]
        if g: print(f"{way}: {len(g)} solved, A {100 * sum(x[1] for x in g) / len(g):.0f} %, B {100 * sum(x[2] for x in g) / len(g):.0f} %, {sum(x[3] for x in g) / len(g):.0f} turns on average")
    print(f'{len(said)} different sequences'); print('all right' if not wrong and not off else f'{len(wrong)} cubes wrong, {len(off)} sequences not on a page'); return bool(wrong or off)


if __name__ == '__main__': sys.exit(main(int((sys.argv[2:] + ['1000'])[0]), (sys.argv[3:] + ['1'])[0]))     # the seed can be any word
