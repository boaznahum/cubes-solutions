"""The 4x4 app's engine beside tools/4x4/solve_test.py, on the same mixed cubes. Two questions, whose answers stand in apps/4x4/README.md:

  python3 tools/4x4/app_compare.py b [COUNT]        do Beginner and Advanced meet the same about special case B? (2000 cubes: without A always, with A never)
  python3 tools/4x4/app_compare.py turns [COUNT]    where does the app need other turns than the Python program: the centres or the pairs? (150 cubes)

The cubes, the app's answers and the guide's cube come from apps/4x4/test/stress.py."""
import multiprocessing as mp, os, sys
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../apps/4x4/test'))
import stress as S


def same_b(numbers):
    """(who solved, A came up, both ways the same about B) -> how many cubes"""
    answers, c = S.ask([S.mixed('opp', i) for i in numbers]), Counter()
    for a, b in zip(answers[::2], answers[1::2]): c['app', a['A'], a['B'] == b['B']] += 1
    for i in numbers: short, long = S.guide.one(('opp', i, True)); c['python', short[0], short[1] == long[1]] += 1
    return c


def turns(numbers):
    """Turns of the centres and of the pairs, in the app and in the Python program"""
    mixes, c = [S.mixed('1', i) for i in numbers], Counter()
    for mix, answer in zip(mixes, S.ask(mixes)[1::2]):
        start = answer['steps'][:next(k for k, s in enumerate(answer['steps']) if s['step'] not in ('centres', 'pairs'))]
        for step in ('centres', 'pairs'):
            h = S.guide.Hands(S.four.cube()); h.do(' '.join(m for s in start if s['step'] == step for m in s['before'] + s['moves'] + s['after'])); c['app', step] += h.turns
        h = S.guide.Hands(S.four.cube(mix)); h.centres(); c['python', 'centres'] += h.turns; before = h.turns; h.join(); c['python', 'pairs'] += h.turns - before
    return c


if __name__ == '__main__':
    what, count = sys.argv[1], int((sys.argv[2:] or [2000 if sys.argv[1] == 'b' else 150])[0])
    with mp.Pool() as pool: total = sum(pool.map({'b': same_b, 'turns': turns}[what], [range(i, min(i + 50, count)) for i in range(0, count, 50)], chunksize=1), Counter())
    for key, n in sorted(total.items()): print(*key, n if what == 'b' else f'{n / count:.1f}')
