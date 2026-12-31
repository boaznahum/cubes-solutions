"""How good is a small set of sequences for the second part of the method, the pairs (#243)?

plan(gens): gens = [(name, exchange, turns)]; exchange m: the pair at place i goes to m[i]. The reader solves one place after
another. For each place where the wanted pair can be, the cheapest row of the sequences (each also backwards) that brings it
home and leaves the finished places alone. Gives turns on average, the order of the places, and the table of cases.
"""
import itertools

import numpy as np

perms = [p for p in itertools.permutations(range(7)) if sum(p[i] > p[j] for i in range(7) for j in range(i + 1, 7)) % 2 == 0]
P = np.array(perms)
W = 7 ** np.arange(7)
LOOK = np.full(7 ** 7, -1)
LOOK[(P * W).sum(1)] = np.arange(len(P))
ONE = int(LOOK[(np.arange(7) * W).sum()])
back = lambda m: tuple(m.index(i) for i in range(7))
_idx = {}


def index(done, x, t):
    """The exchanges that bring place x to t and leave the places `done` (a set of bits) alone."""
    k = done, x, t
    if k not in _idx:
        ok = P[:, x] == t
        for i in range(7):
            if done >> i & 1:
                ok &= P[:, i] == i
        _idx[k] = np.nonzero(ok)[0]
    return _idx[k]


def costs(gens, uses=4):
    """(cost of each exchange, table to read the rows off): at most `uses` sequences one after the other."""
    all_ = [(n, LOOK[(np.array(m)[P] * W).sum(1)], c) for n, m, c in gens] + [(n + "'", LOOK[(np.array(back(m))[P] * W).sum(1)], c) for n, m, c in gens]
    cost = np.full(len(P), 1e9)
    cost[ONE] = 0
    came = np.full((len(P), 2), -1)
    for _ in range(uses):
        new = cost.copy()
        for g, (_, to, c) in enumerate(all_):
            better = cost + c < new[to]
            j = to[better]
            new[j] = cost[better] + c
            came[j, 0], came[j, 1] = g, np.nonzero(better)[0]
        if (new == cost).all():
            break
        cost = new
    return cost, came, [n for n, _, _ in all_]


def plan(gens, uses=4):
    cost, came, names = costs(gens, uses)
    best = {127: (0.0, None)}
    full = lambda d: bin(d).count("1") >= 5              # two places left: they are right by themselves (always an even exchange)
    for done in sorted(range(127), key=lambda d: -bin(d).count("1")):
        if full(done):
            best[done] = (0.0, None)
            continue
        opts = []
        left = [i for i in range(7) if not done >> i & 1]
        for t in left:
            c = [0.0] + [cost[index(done, x, t)].min() for x in left if x != t]
            opts.append((sum(c) / len(left) + best[done | 1 << t][0], t))
        best[done] = min(opts)
    return best, cost, came, names


def table(gens, uses=4):
    best, cost, came, names = plan(gens, uses)
    done, out = 0, []
    while best[done][1] is not None:
        t = best[done][1]
        for x in range(7):
            if x == t or done >> x & 1:
                continue
            ids = index(done, x, t)
            j = ids[cost[ids].argmin()]
            row, c = [], cost[j]
            while j != ONE and c < 1e8:
                row.append(names[came[j, 0]])
                j = came[j, 1]
            out.append((t, x, row[::-1], c))
        done |= 1 << t
    return best[0][0], out
