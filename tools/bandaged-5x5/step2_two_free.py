"""Step 2: is a side with two free places easier than a side with one (Boaz, 2026-12-22)? Pictures 1 to 3 (S, W, L of
step2_five_places.py) are looked at per side the tile goes to, on every cube met while the start cubes are solved.
  1. a side with two / one free: does a picture fit, does one go, how many tries are blocked before one goes;
  2. the same by how many tiles are still down on the whole cube;
  3. three readers (two-free sides first, one-free sides first, no care): pictures and blocked tries a cube.
    python3 tools/bandaged-5x5/step2_two_free.py CACHE.json          (CUBES=100: fewer; CACHE from step2_human_list.py)
    python3 tools/bandaged-5x5/step2_two_free.py CACHE.json other    each picture, by whether the slot next to the free one
                                                                     is free or full: how often it goes, does that slot change
    python3 tools/bandaged-5x5/step2_two_free.py CACHE.json across   the same for the slot straight across the cube (same
                                                                     layer, opposite side), and tiles up won or lost
    python3 tools/bandaged-5x5/step2_two_free.py CACHE.json cases    a reader who first looks for a free slot whose opposite
                                                                     (back) is free too: short moves S2, W2; else S, W, L
    python3 tools/bandaged-5x5/step2_two_free.py CACHE.json page     the page of step2_human_page.py with two groups, followed as written
    python3 tools/bandaged-5x5/step2_two_free.py CACHE.json labels   one flat list with labels, in several orders
Design tool; run from anywhere."""
import json
import multiprocessing as mp
import os
import random
import sys
from collections import Counter, defaultdict

CACHE, MODE = os.path.abspath(sys.argv[1]), (sys.argv[2:] or [""])[0]
sys.argv = [sys.argv[0], "none"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_five_places as F  # noqa: E402
M, T = F.M, F.T
FACE_AFTER = {"": "FRBL", "y": "RBLF", "y2": "BLFR", "y'": "LFRB"}      # faces F R B L of the held cube, by first names
TURN_OF = {"F": 0, "R": 1, "B": 2, "L": 3}


def free(st):
    """{side: number of free places} of the four sides, as the cube is held now."""
    full = Counter(v[0] for v in M.tile_places(st).values() if v)
    return {f: 2 - full[f] for f in "FRBL"}


def tries(st, names):
    """{side the tile goes to: [(picture, held cube, moves, goes)]}, in the page's order."""
    out = defaultdict(list)
    for n in names:
        for y, _ in F.HOLDS:
            for d in ("", "Dw", "Dw2", "Dw'"):
                if n == "Y" and d:
                    continue
                s = M.run(f"{y} {d}".strip(), st) if y or d else st
                for see, mv in F.PLACES[n]:
                    if T.holds(s, see):
                        out[FACE_AFTER[y][TURN_OF[see[0].split()[1]]]].append((n, s, mv, M.legal(mv, s, M.BARS)))
    return out


def solve(st, prefer, rng, stat=None, limit=60):
    """prefer: 2 / 1 (sides with that many free places first) or 0."""
    pics = blocked = 0
    last = None
    for _ in range(limit):
        down = len(T.down(st))
        if not down:
            return "finished", pics, blocked
        fr, t = free(st), tries(st, ("S", "W", "L"))
        if stat is not None:
            for f in "FRBL":
                if fr[f]:
                    goes = [x[3] for x in t[f]]
                    for k in (("free", fr[f]), ("down", min(down, 6), fr[f])):
                        stat[k, "n"] += 1
                        stat[k, "fits"] += bool(goes)
                        stat[k, "goes"] += any(goes)
                        stat[k, "tries"] += len(goes)
                        stat[k, "good"] += sum(goes)
        sides = [f for f in "FRBL" if fr[f]]
        rng.shuffle(sides)
        if prefer:
            sides.sort(key=lambda f: fr[f] != prefer)
        go = None
        for f in sides:
            for n, s, mv, ok in t[f]:
                if ok:
                    go = (n, s, mv)
                    break
                blocked += 1
            if go:
                break
        if not go:
            t2 = [x for v in tries(st, ("L2", "W2", "U", "S2", "Y")).values() for x in v if x[3]]
            t2 = [x for x in t2 if x[0] != last] or t2
            if not t2:
                return "stuck", pics, blocked
            go = t2[0][:3]
            last = go[0]
        st = M.run(go[2], go[1])
        pics += 1
    return "over", pics, blocked


def other(a):
    """Every picture that fits on the cubes met on the way: (picture, other slot) -> fits, goes, other slot left as it was."""
    i, st = a
    c, rng = Counter(), random.Random(f"o{i}")
    for _ in range(30):
        if not T.down(st):
            break
        t = [x for v in tries(st, list(F.PLACES)).values() for x in v]
        for n, s, mv, ok in t:
            see = next(see for see, m in F.PLACES[n] if m == mv)
            _, f, side = see[0].split()
            across = {"F": "B", "B": "F", "L": "R", "R": "L"}[f]     # the same layer: the other letter, seen from there
            slot = (f if MODE == "other" else across, "L" if side == "R" else "R")
            was = {v: k for k, v in M.tile_places(s).items() if v}.get(slot)
            k = (n, "full" if was else "free")
            c[k, "fits"] += 1
            if ok:
                now = {v: k for k, v in M.tile_places(M.run(mv, s)).items() if v}
                c[k, "goes"] += 1
                c[k, "same"] += now.get(slot) == was
                c[k, "filled"] += (f, side) in now
                c[k, "up", len(now) - (8 - len(T.down(s)))] += 1
        good = [x for x in t if x[3] and x[0] in ("S", "W", "L")] or [x for x in t if x[3]]
        if not good:
            break
        _, s, mv, _ = rng.choice(good)
        st = M.run(mv, s)
    return c


def cases(a):
    """[with the cases, without]: (how it ended, pictures, blocked tries), each picture tried at one place, then the rest."""
    i, st0 = a
    res = []
    for split in (True, False):
        st, pics, blocked, last = st0, 0, 0, None
        for _ in range(60):
            if not T.down(st):
                break
            t = {n: [x for v in tries(st, [n]).values() for x in v] for n in F.PLACES}
            def opp_free(n, s, mv):
                _, f, side = next(see for see, m in F.PLACES[n] if m == mv)[0].split()
                return ({"F": "B", "B": "F", "L": "R", "R": "L"}[f], "L" if side == "R" else "R") not in M.tile_places(s).values()
            first = ([("short", n, [x for x in t[n] if opp_free(x[0], x[1], x[2])]) for n in ("S2", "W2")] if split else []) + \
                    [("long", n, t[n]) for n in ("S", "W", "L")]
            second = [("second", n, t[n]) for n in sorted(("L2", "W2", "U", "S2", "Y"), key=lambda n: n == last)]
            go = None
            for cut in (1, None):                 # each picture at one place; if nothing goes, at the others too
                for g, n, xs in first + second:
                    for x in xs[:cut] if cut else xs[1:]:
                        if x[3]:
                            go = (g, n, x)
                            break
                        blocked += 1
                    if go:
                        break
                if go:
                    break
            if not go:
                break
            g, n, x = go
            last = n if g == "second" else None if g == "short" else last
            up = len(T.down(st))
            st = M.run(x[2], x[1])
            held = [M.run(y, st) if y else st for y, _ in F.HOLDS]           # yellow_ok wants the page's hold
            assert any(T.yellow_ok(h) for h in held), ("yellow broken", n)
            assert g == "second" or len(T.down(st)) < up, ("no tile won", g, n)
            pics += 1
        res.append(("finished" if not T.down(st) else "not finished", pics, blocked))
    return res


def page(a):
    """The page of step2_human_page.py as written: free slots with a free opposite first (Pictures 1, 2), then the others (3, 4),
    then 5, then the first of 6 to 10 that goes, not the same as last time while another one goes."""
    i, st = a
    pics = blocked = 0
    last = None
    used = Counter()
    for _ in range(60):
        if not T.down(st):
            return "finished", pics, blocked, used
        full = {v for v in M.tile_places(st).values() if v}
        slots = [(f, c) for f in "FRBL" for c in "RL" if (f, c) not in full]
        across = lambda f, c: ({"F": "B", "B": "F", "L": "R", "R": "L"}[f], "L" if c == "R" else "R")  # noqa: E731
        def at(n, slot):
            out = []
            for x in tries(st, [n]).get(slot[0], []):
                see = next(see for see, m in F.PLACES[n] if m == x[2])
                out += [x] if see[0].split()[2] == slot[1] else []
            return out
        a_slots = [q for q in slots if across(*q) not in full]
        b_slots = [q for q in slots if across(*q) in full]
        plan = [(num, at(n, q)) for q in a_slots for num, n in ((1, "W2"), (2, "S2"))] + \
               [(num, at(n, q)) for q in b_slots for num, n in ((3, "W"), (4, "S"))] + [(5, at("L", q)) for q in slots]
        more = [(6, "L2", slots), (7, "W2", b_slots), (8, "U", slots), (9, "S2", b_slots), (10, "Y", slots)]
        plan += [(num, [x for q in qs for x in at(n, q)]) for num, n, qs in sorted(more, key=lambda m: m[0] == last)]
        go = None
        for num, xs in plan:
            for x in xs:
                if x[3]:
                    go = (num, x)
                    break
                blocked += 1
            if go:
                break
        if not go:
            return "stuck", pics, blocked, used
        num, x = go
        up = len(T.down(st))
        st = M.run(x[2], x[1])
        assert any(T.yellow_ok(M.run(y, st) if y else st) for y, _ in F.HOLDS), ("yellow broken", num)
        assert len(T.down(st)) < up or num > 5 and len(T.down(st)) == up, ("tiles lost", num)
        last = num if num > 5 else last
        used[num] += 1
        pics += 1
    return "circle", pics, blocked, used


# one flat list, the old numbers, each picture labelled with what the opposite slot must be (Boaz: "just add to each picture")
LABEL = {1: ("S", "occupied"), 2: ("W", "occupied"), 3: ("L", ""), 4: ("L2", ""), 5: ("W2", "free"), 6: ("U", ""), 7: ("S2", "free"),
         8: ("Y", "")}
LABEL |= {50 + n: (LABEL[n][0], "occupied") for n in (5, 7)}      # 55, 57: Pictures 5 and 7 although the opposite is occupied
ORDERS = ["5 7 1 2 3 4 6 8", "1 2 3 4 5 6 7 8 55 57", "5 7 1 2 3 4 6 8 55 57", "5 7 1 2 3 4 55 57 6 8", "1 2 3 5 7 4 6 8 55 57",
          "3 4 5 7 1 2 6 8 55 57", "5 7 3 4 1 2 6 8 55 57"]       # Picture 4 as soon as Picture 3 is blocked


def labels(a):
    """Each order of ORDERS: the first picture in it that fits (its label too) and goes; 4, 6, 8, 55, 57 never twice in a row
    while another one goes. (Without 55 and 57, 10 to 16 of 400 cubes stay stuck.)"""
    i, st0 = a
    res = []
    for order in ORDERS:
        st, pics, blocked, last, used = st0, 0, 0, None, Counter()
        nums = [int(n) for n in order.split()]
        how = "circle"
        for _ in range(60):
            if not T.down(st):
                how = "finished"
                break
            full = {v for v in M.tile_places(st).values() if v}
            go = None
            for num in sorted(nums, key=lambda n: n == last):
                n, want = LABEL[num]
                for f, xs in tries(st, [n]).items():
                    for x in xs:
                        c = next(see for see, m in F.PLACES[n] if m == x[2])[0].split()[2]
                        opp = ({"F": "B", "B": "F", "L": "R", "R": "L"}[f], "L" if c == "R" else "R")
                        if want and (opp in full) != (want == "occupied"):
                            continue
                        if x[3]:
                            go = go or (num, x)
                        elif not go:
                            blocked += 1
                if go:
                    break
            if not go:
                how = "stuck"
                break
            last = go[0] if go[0] in (4, 6, 8, 55, 57) else last
            up = len(T.down(st))
            st = M.run(go[1][2], go[1][1])
            assert any(T.yellow_ok(M.run(y, st) if y else st) for y, _ in F.HOLDS), ("yellow broken", go[0])
            assert len(T.down(st)) < up or go[0] in (4, 6, 8, 55, 57) and len(T.down(st)) == up, ("no tile won", go[0])
            used[go[0]] += 1
            pics += 1
        res.append((how, pics, blocked, used))
    return res


def job(a):
    i, st = a
    stat = Counter()
    res = [solve(st, p, random.Random(f"{i}"), stat if p == 0 else None) for p in (2, 1, 0)]
    return res, stat


if __name__ == "__main__":
    cubes = [tuple(s) for s in json.load(open(CACHE))][:int(os.environ.get("CUBES", 400))]
    if MODE == "labels":
        with mp.Pool() as p:
            out = p.map(labels, list(enumerate(cubes)), chunksize=5)
        for j, order in enumerate(ORDERS):
            r = [x[j] for x in out]
            print(f"{order:24}", dict(Counter(x[0] for x in r)), f"pictures {sum(x[1] for x in r) / len(r):.1f} (most {max(x[1] for x in r)}), blocked "
                  f"{sum(x[2] for x in r) / len(r):.1f}; played", dict(sorted(sum((x[3] for x in r), Counter()).items())))
        sys.exit()
    if MODE == "page":
        with mp.Pool() as p:
            r = p.map(page, list(enumerate(cubes)), chunksize=5)
        print(dict(Counter(x[0] for x in r)), f"pictures {sum(x[1] for x in r) / len(r):.1f} (most {max(x[1] for x in r)}), blocked tries "
              f"{sum(x[2] for x in r) / len(r):.1f}; played:", dict(sorted(sum((x[3] for x in r), Counter()).items())))
        sys.exit()
    if MODE == "cases":
        with mp.Pool() as p:
            out = p.map(cases, list(enumerate(cubes)), chunksize=5)
        for j, name in enumerate(("opposite looked at", "not looked at")):
            r = [x[j] for x in out]
            print(f"{name:20} {dict(Counter(x[0] for x in r))}  pictures {sum(x[1] for x in r) / len(r):.1f} (most {max(x[1] for x in r)})"
                  f"  blocked tries {sum(x[2] for x in r) / len(r):.1f}")
        sys.exit()
    if MODE:
        with mp.Pool() as p:
            c = sum(p.map(other, list(enumerate(cubes)), chunksize=5), Counter())
        for n in F.PLACES:
            for o in ("free", "full"):
                k = (n, o)
                print(f"{n:3} {MODE} slot {o}: fits {c[k, 'fits']:5}  goes {100 * c[k, 'goes'] / max(1, c[k, 'fits']):3.0f}%  "
                      f"of these: slot filled {c[k, 'filled']}/{c[k, 'goes']}, that slot as it was {c[k, 'same']}/{c[k, 'goes']}, tiles up "
                      f"{ {d: c[k, 'up', d] for d in (-1, 0, 1, 2) if c[k, 'up', d]} }")
        sys.exit()
    with mp.Pool() as p:
        out = p.map(job, list(enumerate(cubes)), chunksize=5)
    stat = sum((x[1] for x in out), Counter())
    for k in sorted({k[0] for k in stat}, key=str):
        n = stat[k, "n"]
        name = f"side with {k[1]} free" if k[0] == "free" else f"{k[1]} tiles down, side with {k[2]} free"
        print(f"{name:36} seen {n:5}  a picture fits {100 * stat[k, 'fits'] / n:3.0f}%  one goes {100 * stat[k, 'goes'] / n:3.0f}%"
              f"  a try goes {100 * stat[k, 'good'] / max(1, stat[k, 'tries']):3.0f}%")
    for j, name in enumerate(("two free first", "one free first", "no care")):
        r = [x[0][j] for x in out]
        print(f"{name:16} {dict(Counter(x[0] for x in r))}  pictures {sum(x[1] for x in r) / len(r):.1f}  blocked tries {sum(x[2] for x in r) / len(r):.1f}")
