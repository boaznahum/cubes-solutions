"""Boaz's story for Step 2 (30 December 2026), tried on all 360 arrangements of the stars: a star that is in place (none:
white), then its opposite, then the four round the middle. How many runs does each part need, and is there always a hold?
A run: back -> top -> front -> back; left, right and bottom stay. The hold is always "the star at the back, its home on top".
Run: python3 tools/polaris-cube/step2_story_try.py"""
from collections import Counter
from itertools import combinations

from star_rule_try import ALL, F, HOLDS, OPP, cyc, key

ACROSS = lambda h: [f for f in F if f not in h]                                # noqa: E731  left, right and bottom of a hold


def bring(s, star, keep=()):
    """The states after bringing `star` home with every hold that the words allow; the stars in `keep` must not move."""
    if s[star] == star:
        return [(0, s)]
    at = next(f for f in F if s[f] == star)
    if at == OPP[star]:                                          # opposite its home: the star in front, its home at the back
        out = [(1, cyc(s, h)) for h in HOLDS if h[1] == at and h[2] == star and not set(keep) & set(h)]
        assert out and all(t[star] == star for _, t in out)
        return out
    out = [(1, cyc(s, h)) for h in HOLDS if h[2] == at and h[0] == star and not set(keep) & set(h)]
    assert out and all(t[star] == star and all(t[k] == k for k in keep) for _, t in out), ("no hold", s, star, keep)
    return out


def ring(s, a):
    """The four stars round the axis a - OPP[a]: (runs, how) with the fewest words."""
    four = [f for f in F if f not in (a, OPP[a])]
    right = [f for f in four if s[f] == f]
    if len(right) == 4:
        return {0}
    holds = [h for h in HOLDS if not {a, OPP[a]} & set(h)]
    assert len(holds) == 8
    if len(right) == 1:                                          # the right one to the bottom; star at the back, home on top
        good = [h for h in holds if right[0] not in h and s[h[2]] == h[0]]
        assert len(good) == 1, (s, good)
        assert key(cyc(s, good[0])) == F
        return {1}
    assert not right
    n = set()
    for h in holds:                                              # none is right: one run, whichever way it is held
        t = cyc(s, h)
        assert sum(t[f] == f for f in four) == 1, (s, h, t)
        n |= {1 + x for x in ring(t, a)}
    return n


if __name__ == "__main__":
    for name, first in (("a star in place, none: white", lambda s: [f for f in F if s[f] == f] or ["U"]),
                        ("always white first", lambda s: ["U"]),
                        ("in place, best one with its opposite in place too", lambda s: [f for f in F if s[f] == f and s[OPP[f]] == OPP[f]] or [f for f in F if s[f] == f] or ["U"])):
        part, total, worst = [Counter(), Counter(), Counter()], 0.0, 0
        for s in ALL:
            ways = []
            for a in first(s):
                for n1, s1 in bring(s, a):
                    for n2, s2 in bring(s1, OPP[a], (a,)):
                        for n3 in ring(s2, a):
                            ways.append((n1, n2, n3))
            for i in range(3):
                for w in ways:
                    part[i][w[i]] += 1 / len(ways)
            total += sum(map(sum, ways)) / len(ways)
            worst = max(worst, max(map(sum, ways)))
        print(f"{name}: mean {total / 360:.2f} runs, worst {worst}")
        for i, t in enumerate(("first star", "its opposite", "the other four")):
            print("   ", t, {k: f"{v / 3.6:.0f} %" for k, v in sorted(part[i].items())})
    print("none in place at the start:", sum(all(s[f] != f for f in F) for s in ALL), "of 360")
    # how to see whose home a face is: two corners across a star share exactly one colour, two beside each other two
    corners = [a + b + c for a in "UD" for b in "FB" for c in "LR"]
    for f in F:
        four = [set(c) for c in corners if f in c]
        shared = Counter(len(x & y) for x, y in combinations(four, 2))
        assert shared == {1: 2, 2: 4} and all(x & y == {f} for x, y in combinations(four, 2) if len(x & y) == 1)
    print("ok: two corners across a star have exactly one colour in common, the colour of the star that belongs there")
