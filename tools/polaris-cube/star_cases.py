"""Star cases (Step 2), and Boaz's rule for them, tried on all 360 star arrangements.

One run of the star algorithm moves back -> top -> front -> back. Left, right, bottom stay.
Boaz's rule: keep the stars that are home on left, right or bottom, and do a run that
brings another star home. This script shows when that is possible and how many runs it takes.

Run from this folder:  python3 star_cases.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "polaris-cube"))
from model import cyc, AXIS, OPP
from collections import Counter
from functools import lru_cache

F = "UDFBLR"
HOME = tuple(F)                                   # arrangement = the star on each face, in the order of F
HOLDS = [(t, b) for t in F for b in F if b not in (t, OPP[t])]


def step(k, top, back):
    n = cyc(dict(zip(F, k)), top, back)
    return tuple(n[f] for f in F)


def homes(k):
    return {f for i, f in enumerate(F) if k[i] == f}


def wrong(k):
    return [f for i, f in enumerate(F) if k[i] != f]


def safe(k):
    """Runs that move no star that is home and bring at least one more star home."""
    return [n for t, b in HOLDS for n in [step(k, t, b)] if homes(k) < homes(n)]


def at_corner(k):
    w = wrong(k)
    return len(w) == 3 and not any(OPP[a] in w for a in w)


def nxt(k):
    """Boaz's rule. Stuck only with three wrong stars at a corner: then home on top, star at the back."""
    s = safe(k)
    return s if s else [step(k, t, b) for t, b in HOLDS if k[F.index(b)] == t]


@lru_cache(None)
def worst(k):
    return 0 if k == HOME else 1 + max(worst(n) for n in nxt(k))


@lru_cache(None)
def best(k):
    return 0 if k == HOME else 1 + min(best(n) for n in nxt(k))


def main():
    # every arrangement, and the fewest runs for it
    dist, level = {HOME: 0}, [HOME]
    while level:
        new = []
        for k in level:
            for t, b in HOLDS:
                n = step(k, t, b)
                if n not in dist:
                    dist[n] = dist[k] + 1
                    new.append(n)
        level = new
    assert len(dist) == 360
    assert not any(len(wrong(k)) in (1, 2) for k in dist)

    # the rule is stuck only when three wrong stars meet at a corner
    stuck = [k for k in dist if k != HOME and not safe(k)]
    assert len(stuck) == 16 and all(at_corner(k) for k in stuck)
    # there: 'home on top, star at the back' always leaves three wrong stars with two opposite (one run);
    # 'home in front, star on top' always leaves three at a corner again
    for k in stuck:
        for t, b in HOLDS:
            n = step(k, t, b)
            if k[F.index(b)] == t:
                assert len(wrong(n)) == 3 and not at_corner(n) and dist[n] == 1
            elif k[F.index(t)] == OPP[b]:
                assert at_corner(n)
    # three wrong, two of them opposite: one run brings all three home
    assert all(dist[k] == 1 for k in dist if len(wrong(k)) == 3 and not at_corner(k))
    # a star opposite its home goes home in one run: star in front, home at the back
    for k in dist:
        for f in F:
            if k[F.index(OPP[f])] == f:
                assert all(step(k, t, f)[F.index(f)] == f for t in F if t not in (f, OPP[f]))

    print("wrong stars | arrangements | fewest runs | Boaz's rule: best choice / worst choice")
    for w in (0, 3, 4, 5, 6):
        ks = [k for k in dist if len(wrong(k)) == w]
        kinds = [("", ks)]
        if w == 3:
            kinds = [("two opposite", [k for k in ks if not at_corner(k)]), ("at a corner", [k for k in ks if at_corner(k)])]
        for name, g in kinds:
            print(f"{w} {name:13}| {len(g):3} | {min(dist[k] for k in g)}-{max(dist[k] for k in g)} |"
                  f" {max(best(k) for k in g)} / {max(worst(k) for k in g)}")
    assert all(best(k) == dist[k] for k in dist)          # with the best choices the rule is as short as possible
    assert max(worst(k) for k in dist) == 5
    print("ok  the rule works for all 360; stuck only with three wrong stars at a corner; never more than 5 runs")


if __name__ == "__main__":
    main()
