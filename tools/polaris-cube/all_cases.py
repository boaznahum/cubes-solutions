"""Every case that a reader can meet, and where the guide shows it (Boaz, 2026-12-30: "I want the guide to run the model and make sure
that every special case is covered in the guide", "I want to see examples, not just text").

It solves many scrambled puzzles exactly as the page says, step by step, with the page's own letters, counts each case, and fails when
the page has no word for what to do, when a puzzle isn't solved at the end, when it meets a case that isn't in PAGE below, or when the
page has no such section or picture.
Run: python3 all_cases.py [HOW MANY SCRAMBLES, default 1000] [SEED]     about 25 seconds for 1000; it prints the list
"""
import os
import random
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(HERE, "..", "..", "guides", "polaris-cube")
sys.path.insert(0, GUIDE)
import model as M  # noqa: E402
from model import AXIS, CORNERS, DRF, FACE, OPP, cname, corner, dot, faces_of, piece_at, play, run, whole  # noqa: E402

ORDER = ("DLF", "DRF", "DRB", "DLB")                         # round the white side of white_down(): the map's corners 1, 2, 3, 4
UNDER = {"ULF": "Left", "URB": "Back", "DRF": "Down", "DLB": "hidden"}

# case: (what it is, the section of the page, the pictures that show it)
PAGE = {
    "1 in place": ("Step 1: all corners are in place already", "corners-already", ["s1-already"]),
    "1 Left": ("Step 1: the next corner is at Left", "corners-example", ["s1-ex-2", "s1-ex-3"]),
    "1 Back": ("Step 1: the next corner is at Back", "corners-example", ["s1-ex-4", "s1-ex-5"]),
    "1 Down": ("Step 1: the next corner is at Down already", "corners-down", ["s1-down"]),
    "1 hidden": ("Step 1: corner 2 is at the bottom back left", "corners-hidden", [f"s1-hid-{n}" for n in range(1, 6)]),
    "1 twisted": ("Step 1: a corner comes in twisted, its white not at the bottom", "corners-twisted", ["s1-twisted"]),
    "2 all home": ("Step 2: all stars are in place already", "stars", ["s2-goal"]),
    "2 in place": ("Step 2: a star is in place, it is the first star", "stars-where", ["s2-check"]),
    "2 white": ("Step 2: no star is in place, white comes home", "stars-first", ["s2-st-1", "s2-st-2"]),
    "2 white opposite": ("Step 2: no star is in place, and white is just opposite its home", "stars-white-opposite", ["s2-white-1", "s2-white-2"]),
    "2 opposite star": ("Step 2: the opposite star comes home", "stars-second", ["s2-st-3", "s2-st-4"]),
    "2 opposite there": ("Step 2: the opposite star is in place already", "stars-second", ["s2-st-4"]),
    "2 none of four": ("Step 2: none of the last four is in place", "stars-last", ["s2-st-5", "s2-st-6"]),
    "2 one of four": ("Step 2: one of the last four is in place, and the star at the back belongs on top", "stars-last", ["s2-st-8", "s2-st-9"]),
    "2 half round": ("Step 2: the same, but the star at the back doesn't belong on top: half way round first", "stars-last", ["s2-st-7"]),
    "3 all right": ("Step 3: a corner has its three leaves already", "leaves", ["s3-goal"]),
    "3 front gap": ("Step 3: the leaf waits at a diagonal corner, in the front star's gap", "leaves-the-elevator", ["s3-elevator"]),
    "3 left gap": ("Step 3: the leaf waits at a diagonal corner, in the left star's gap", "leaves-the-elevator", ["s3-elevator-2"]),
    "3 top gap": ("Step 3: the leaf is in the top star's gap: the source is twisted first", "leaves-ready", ["s3-ready"]),
    "3 target twist": ("Step 3: the place for the leaf isn't in the right star's gap: the target is twisted first", "leaves-ready", ["s3-ready"]),
    "3 own front": ("Step 3: the leaf is at its own corner, its place in the front star's gap", "leaves-a-leaf-at-its", ["s3-short"]),
    "3 own bottom": ("Step 3: the leaf is at its own corner, its place in the bottom star's gap", "leaves-a-leaf-at-its", ["s3-short-2"]),
    "3 own other hold": ("Step 3: the same, but the corner at the bottom back left is finished: another hold", "leaves-a-leaf-at-its", ["s3-hold"]),
    "3 last anticlockwise": ("Step 3: a last corner, its leaves must go anticlockwise", "leaves-up-twist-down-twist", ["s3-round"]),
    "3 last clockwise": ("Step 3: a last corner, its leaves must go clockwise", "leaves-up-twist-down-twist", ["s3-round-2"]),
    "4 closes right": ("The end: a corner closes with the right colours", "end", ["s4-close"]),
    "4 closes wrong": ("The end: a corner closes with the wrong colours", "end", ["s4-wrong"]),
}


def hold(s, at):
    """The puzzle held so that the corner at place a is at place b, for each a: b in `at`."""
    good = [r for r in M.ROTATIONS if all(r(corner(a)) == corner(b) for a, b in at.items())]
    assert len(good) == 1, at
    return whole(s, good[0])


home = M.home_or_none


def step1(s, seen):
    if home(s):
        seen.add("1 in place")
        return home(s)
    names = [piece_at(M.white_down(), corner(c)) for c in ORDER]
    first = random.randrange(4)
    names = names[first:] + names[:first]                    # any white corner may be the first
    s = random.choice([t for t in (whole(s, r) for r in M.ROTATIONS) if piece_at(t, DRF) == names[0]])
    for k in (1, 2, 3):
        s = play("y", s)
        place = UNDER[next(cname(c) if cname(c) in UNDER else next(n for n in UNDER if corner(n) == c) for c in CORNERS if piece_at(s, c) == names[k])]
        seen.add("1 " + place)
        assert place != "hidden" or k == 1, "only corner 2 hides"
        s = play({"Left": "R'", "Back": "R", "Down": "", "hidden": M.STEP1_HIDDEN}[place], s)
        assert piece_at(s, DRF) == names[k] and piece_at(s, corner("DLF")) == names[k - 1]
    if any(M.shows(s, corner(c), AXIS["D"]) != M.WHITE for c in ORDER):
        seen.add("1 twisted")
    assert home(s), "four white corners are in, but not all eight"
    return home(s)


def step2(s, seen):
    times, st = 0, M.star_places(s)
    placed = [f for f in st if st[f] == f]
    first = random.choice(placed) if placed else None        # any star in place may be the first
    seen.add("2 all home" if len(placed) == 6 else "2 in place" if placed else "2 none")
    while True:
        st = M.star_places(s)
        case, holds, safe = M.star_next(st, first)
        if len(safe) > 1 or case == "done":
            if times == (0 if placed else 1) and len(placed) < 6:
                seen.add("2 opposite there")
        if case == "done":
            break
        seen.add("2 " + case)
        top, back = random.choice(holds)
        if case == "one of four" and random.random() < 0.5:   # the reader holds the finished one at the bottom, the other way round
            seen.add("2 half round")
            assert st[OPP[back]] != top
        s, times, first = run(M.in_hold(M.STAR_ALG, top, back), s), times + 1, first or M.FIRST_STAR
        assert times <= 4
    seen.discard("2 none")
    return s


def right(s, c):
    """{side: is the leaf in this gap of the corner the right one?} It lies as on the solved corner, however that is twisted."""
    return {f: s[("leaf", c, f)][5:] == s[(c, f)][7:] for f in faces_of(c)}


def step3(s, seen):
    left, right_ = AXIS["L"], AXIS["R"]
    d, src, b = DRF, corner("ULF"), corner("DLB")
    n = 0
    finished = lambda t, c: all(right(t, c).values())        # noqa: E731
    while any(not finished(s, c) for c in CORNERS):
        n += 1
        assert n < 60
        c = random.choice([c for c in CORNERS if not finished(s, c)])
        diagonal = [q for q in CORNERS if dot(q, c) == -1]
        f = random.choice([f for f, ok in right(s, c).items() if not ok])      # the place, and the leaf that belongs there
        leaf = "leaf " + s[(c, f)][7:]
        at = next(q for q in s if q[0] == "leaf" and s[q] == leaf)
        assert at[1] == c or at[1] in diagonal, "the leaf is at no diagonal corner"
        if at[1] != c:
            s = hold(s, {cname_(at[1]): "ULF", cname_(c): "DRF"})
            gap = lambda: next(q[2] for q in s if q[0] == "leaf" and s[q] == leaf)      # noqa: E731,B023
            if gap() == AXIS["U"]:
                seen.add("3 top gap")
                s = play(random.choice(("l", "l'")), s)
            want = lambda: next(k for k in faces_of(d) if s[(d, k)][7:] == leaf[5:])     # noqa: E731,B023
            if want() != right_:
                seen.add("3 target twist")
                s = play("d", s)
                s = play("d", s) if want() != right_ else s
            seen.add("3 left gap" if gap() == left else "3 front gap")
            keep = {k: s[("leaf", d, k)] for k in faces_of(d) if k != right_}
            s = play("B l B'" if gap() == left else "B l' B'", s)
            assert s[("leaf", d, right_)] == leaf and all(s[("leaf", d, k)] == v for k, v in keep.items())
        elif any(not finished(s, q) for q in diagonal):
            holds = [t for t in (whole(s, r) for r in M.ROTATIONS) if piece_at(t, d) == piece_at(s, c)]
            free = [t for t in holds if not finished(t, b)]
            if len(free) < len(holds):
                seen.add("3 own other hold")
            s = random.choice(free)
            while s[("leaf", d, right_)] != leaf:
                s = play("d", s)
            want = next(k for k in faces_of(d) if s[(d, k)][7:] == leaf[5:])
            seen.add("3 own front" if want == AXIS["F"] else "3 own bottom")
            done = {piece_at(s, q) for q in CORNERS if finished(s, q)}
            s = play("B d B'" if want == AXIS["F"] else "B d' B'", s)
            assert next(ok for k, ok in right(s, d).items() if s[(d, k)][7:] == leaf[5:])
            assert done <= {piece_at(s, q) for q in CORNERS if finished(s, q)}, "a finished corner was mixed up"
        else:
            r = next(r for r in M.ROTATIONS if r(c) == src)
            s = whole(s, r)
            assert {x[5:8] for x in (s[("leaf", src, k)] for k in faces_of(src))} == {piece_at(s, src)}, "not its own three leaves"
            # which way: where a leaf is, and where its place is, both seen straight at the corner
            k0 = faces_of(src)[0]
            want = next(k for k in faces_of(src) if s[(src, k)][7:] == s[("leaf", src, k0)][5:])
            clock = want == M.rot(src, k0)
            seen.add("3 last clockwise" if clock else "3 last anticlockwise")
            others = {q: v for q, v in s.items() if q[0] != src and q[1] != src}
            s = play("B l' B' l' B l' B'" if clock else "B l B' l B l B'", s)
            assert finished(s, src) and all(s[q] == v for q, v in others.items())
    if n < 24:
        seen.add("3 all right")
    return s, n


def cname_(c):
    """The name of a corner place as the page's tables have it."""
    return next(n for n in ("ULF", "URF", "URB", "ULB", "DLF", "DRF", "DRB", "DLB") if corner(n) == c)


def end(s, seen):
    s = home(s)
    for c in CORNERS:
        k = 0
        while s[(c, faces_of(c)[0])] != M.START[(c, faces_of(c)[0])]:
            s, k = M.twist(s, cname(c)), k + 1
        seen.add("4 closes wrong" if k else "4 closes right")
    assert s == M.START, "not solved"


def solve_all(n, seed):
    random.seed(seed)
    moves = [cname(c) for c in CORNERS] + [cname(c).lower() for c in CORNERS]
    count, most = Counter(), 0
    for i in range(n):
        s = run(" ".join(random.choice(moves) + random.choice(("", "'")) for _ in range(60 if i % 10 else random.randrange(1, 4))))
        seen = set()
        s = step2(step1(s, seen), seen)
        s, elevators = step3(s, seen)
        end(s, seen)
        count.update(seen)
        most = max(most, elevators)
    return count, most


def stars_exactly():
    """How many of the 360 arrangements of the stars are of each kind, before anything is done."""
    kind = Counter()
    for st in M.star_arrangements().values():
        placed = [f for f in st if st[f] == f]
        kind["2 all home" if len(placed) == 6 else "2 in place" if placed else "2 " + M.star_next(st)[0]] += 1
    return kind


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    count, most = solve_all(n, int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    exact = stars_exactly()
    page = open(os.path.join(GUIDE, "index.html"), encoding="utf-8").read()
    figures = re.findall(r"<figure.*?</figure>", page, re.S)
    bad = [f"the solver met a case that PAGE doesn't know: {c}" for c in count if c not in PAGE]
    print(f"{n} scrambles, all solved with the page's rules alone; at most {most} sequences in Step 3\n")
    print("| Case | Met in | On the page |\n|---|---|---|")
    for key, (what, section, pictures) in PAGE.items():
        where = [i + 1 for p in pictures for i, f in enumerate(figures) if f'img/{p}.webp' in f]
        if f'id="{section}"' not in page:
            bad.append(f"{key}: no section #{section}")
        if len(where) < len(pictures) or not pictures:
            bad.append(f"{key}: a picture is missing: {pictures}")
        often = f"{100 * count[key] / n:.0f} % of the puzzles" if count[key] else "not met here"
        if key in exact:
            often += f"; {exact[key]} of the 360 arrangements at the start"
        print(f"| {what} | {often} | #{section}, " + (f"figure {', '.join(map(str, where))}" if where else "text") + " |")
    del figures
    print("\n" + ("\n".join(bad) if bad else "ok: every case is on the page"))
    return 1 if bad else 0


if __name__ == "__main__":
    assert FACE and AXIS
    sys.exit(main())
