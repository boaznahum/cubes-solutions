"""Step 2 for a person: in what order should the pictures be tried? (The blind reader of 2026-12-22 finished a cube with 21
pictures, 13 blocked, and could go round in a circle.) A reader who always searches the same way: pictures in a fixed
order, sides from the one in front, bottom turns one by one; every blocked try counts. Second moves: the first that goes
in the list ("first"), or never the same picture as last time while another one goes ("other"). "other-1": each picture is tried at one place only
(the first where it fits); only if all are blocked the reader searches on.
    python3 tools/bandaged-5x5/step2_try_order.py CACHE.json rates                      # how often each picture is blocked
    python3 tools/bandaged-5x5/step2_try_order.py CACHE.json all [first|other] ["S W L | L2 W2 U Y S2" ...]   # every order, best first
CUBES=100: fewer cubes. Design tool; run from anywhere."""
import itertools
import json
import multiprocessing as mp
import os
import sys
from collections import Counter

CACHE, REST = os.path.abspath(sys.argv[1]), sys.argv[2:]
sys.argv = [sys.argv[0], "none"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_five_places as F  # noqa: E402
M, T = F.M, F.T
FIRST = list(itertools.permutations(["S", "W", "L"]))
SECOND = list(itertools.permutations(["S2", "W2", "L2", "U", "Y"]))


def matches(st):
    """{place: [(moves with the hold, does it go)]} in the order a person turns the cube: sides, then the bottom."""
    out = {n: [] for n in F.PLACES}
    for y, _ in F.HOLDS:
        for d in ("", "Dw", "Dw2", "Dw'"):
            s = M.run(f"{y} {d}".strip(), st) if y or d else st
            for n in F.PLACES:
                if n == "Y" and d:
                    continue
                for see, mv in F.PLACES[n]:
                    if T.holds(s, see):
                        out[n].append((s, mv, M.legal(mv, s, M.BARS)))
    return out


def read(st, first, second, how, memo, limit=60):
    blocked, last, did = 0, None, []
    how, _, once = how.partition("-")                 # "other-1": only the first k places where a picture fits are tried
    for _ in range(limit):
        if up8(st):
            return "finished", blocked, did
        if st not in memo:
            memo[st] = matches(st)
        full, go = memo[st], None
        m = {n: x[:int(once)] for n, x in full.items()} if once else full
        for n in first:
            for s, mv, ok in m[n]:
                if ok:
                    go = (n, s, mv)
                    break
                blocked += 1
            if go:
                break
        if not go:
            order = second if how == "first" else [n for n in second if n != last] + [n for n in second if n == last]
            for n in order:
                hit = next(((n, s, mv) for s, mv, ok in m[n] if ok), None)
                blocked += sum(1 for s, mv, ok in m[n] if not ok) if not hit else 0
                if hit:
                    go, last = hit, n
                    break
        if not go and once:                               # every one tried and blocked: search on
            for n in list(first) + list(second):
                hit = next(((n, s, mv) for s, mv, ok in full[n] if ok), None)
                blocked += next((i for i, x in enumerate(full[n]) if x[2]), len(full[n])) - len(m[n])
                if hit:
                    go, last, more = hit, n, True
                    did.append("+")
                    break
        if not go:
            return "stuck", blocked, did
        st = M.run(go[2], go[1])
        did.append(go[0])
    return "circle", blocked, did


def up8(st):
    return not [1 for v in M.tile_places(st).values() if not v]


def job(a):
    st, specs = a
    memo = {}
    return [(w, b, len(d) - d.count("+"), d.count("+")) for w, b, d in (read(st, f, s, how, memo) for f, s, how in specs)]


def rate(st):
    c, memo = Counter(), {}
    for _ in range(40):
        if up8(st):
            break
        m = matches(st)
        for n in m:
            for x, mv, ok in m[n]:
                c[n, ok] += 1
                if not ok:                       # at which turn it is felt
                    for i, t in enumerate(mv.split(), 1):
                        if not M.legal(t, x, M.BARS):
                            c[n, "at", i] += 1
                            break
                        x = M.run(t, x)
        ok = [(s, mv) for n in ("L", "S", "W", "L2", "Y", "U", "W2", "S2") for s, mv, g in m[n] if g]
        if not ok:
            break
        st = M.run(ok[0][1], ok[0][0])
    return c


if __name__ == "__main__":
    cubes = [tuple(s) for s in json.load(open(CACHE))][:int(os.environ.get("CUBES", 400))]
    with mp.Pool() as p:
        if REST[0] == "rates":
            c = sum(p.map(rate, cubes, chunksize=5), Counter())
            for n in F.PLACES:
                print(n, "goes", c[n, True], "blocked", c[n, False], f"{100 * c[n, True] / max(1, c[n, True] + c[n, False]):.0f}% go;",
                      "felt at turn", {i: c[n, "at", i] for i in range(1, 6) if c[n, "at", i]})
        else:
            specs = [(f, s, REST[1] if len(REST) > 1 else "other") for f in FIRST for s in SECOND]
            if len(REST) > 2:                    # only these orders: "S W L | L2 W2 U Y S2"
                specs = [tuple(tuple(g.split()) for g in r.split("|")) + (REST[1],) for r in REST[2:]]
            res = p.map(job, [(s, specs) for s in cubes], chunksize=2)
            rows = []
            for k, sp in enumerate(specs):
                r = [x[k] for x in res]
                rows.append((sum(x[0] != "finished" for x in r), sum(x[1] for x in r) / len(r), sum(x[2] for x in r) / len(r),
                             max(x[2] for x in r), f"{sum(x[3] > 0 for x in r)} had to search on", " ".join(sp[0]), " ".join(sp[1])))
            rows.sort()
            print("not finished, blocked tries a cube, pictures a cube, most pictures, order")
            for x in rows[:6] + rows[-2:]:
                print(x[0], f"{x[1]:.1f}", f"{x[2]:.1f}", *x[3:], sep="  ")
