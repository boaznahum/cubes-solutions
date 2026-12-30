"""How good is one single hold for the stars (Step 2)? "top": a wrong star on top, its home in front (goes round in a
circle, 2026-12-29). "back": a wrong star at the back, its home on top (always ends). Over all 360 arrangements, with the
worst and the mean number of runs. Run: python3 tools/polaris-cube/star_rule_try.py"""
from functools import lru_cache
from itertools import permutations

F = "UDFBLR"
OPP = dict(zip("UDFBLR", "DUBFRL"))
HOLDS = [(t, f, OPP[f]) for t in F for f in F if f not in (t, OPP[t])]


def cyc(st, h):
    """back -> top -> front -> back; st: place -> star."""
    t, f, b = h
    s = dict(st)
    s[t], s[f], s[b] = st[b], st[t], st[f]
    return s


def even(p):
    return sum(p[i] > p[j] for i in range(6) for j in range(i + 1, 6)) % 2 == 0


ALL = [dict(zip(F, (F[i] for i in p))) for p in permutations(range(6)) if even(p)]
key = lambda s: "".join(s[f] for f in F)                                       # noqa: E731


def choices(s, hold="back"):
    wrong = {f for f in F if s[f] != f}
    star, home, third = (0, 1, 2) if hold == "top" else (2, 0, 1)
    good = [h for h in HOLDS if s[h[star]] == h[home]]
    best = [h for h in good if h[third] in wrong]                   # and the third star that moves is wrong too
    if best:
        return "a", best
    if good:
        return "b", good                                            # the third star leaves its home for a while
    return "c", [h for h in HOLDS if h[0] in wrong and h[1] in wrong]        # every wrong star is opposite its home


def solve(pick):
    """Mean over the choices, worst over the choices, by steps of value iteration (a rule may go round in a circle)."""
    mean, worst = {key(s): 0.0 for s in ALL}, {key(s): 0 for s in ALL}
    for _ in range(60):
        m, w = {}, {}
        for s in ALL:
            k = key(s)
            if k == F:
                m[k] = w[k] = 0
                continue
            n = [key(cyc(s, h)) for h in pick(s)[1]]
            m[k], w[k] = 1 + sum(mean[x] for x in n) / len(n), 1 + max(worst[x] for x in n)
        mean, worst = m, w
    return mean, worst


if __name__ == "__main__":
    for hold in ("top", "back"):
        pick = lambda s: choices(s, hold)                                      # noqa: E731,B023
        mean, worst = solve(pick)
        print(hold, "mean", round(sum(mean.values()) / 360, 2), "worst", max(worst.values()))
        count = {}
        for s in ALL:
            if key(s) != F:
                n = sum(s[f] != f for f in F)
                c = count.setdefault((n, pick(s)[0]), [0, 0])
                c[0] += 1
                c[1] = max(c[1], worst[key(s)])
        for k, v in sorted(count.items()):
            print(k, "arrangements", v[0], "worst runs", v[1])
