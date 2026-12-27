"""Can step 6c (the last centres) come before 6a and 6b (the edge halves)? Boaz's question, 2026-12-26. Whole solves from real
scrambles (kind "full" of guides/bandaged-5x5/solve_test.py, page algs only), the same cubes in two orders:
  1. the guide's order: 1-5, hold, 6a, 6b, 6c;
  2. 6c first: 1-5, hold, 6c, 6a, 6b, and 6c a second time only when the cube isn't solved then (parity's u moves centres).
The guide's own steps are used as they are; nothing in solve_test.py changes. In order 2 what each step keeps is checked as it
really is, not switched off: 6c first must leave every non-centre piece where it was (up to a turn of the top); 6a and 6b must
also leave every centre's colour as it was (after parity's u: as u left them).

    python3 tools/bandaged-5x5/order_6c_first.py N [SEED] [--progress FILE]

Prints, for each order: solved, stuck (which step), FAIL, cubes with parity in 6b, mean turns; for order 2 also how many cubes need
6c twice and what the second 6c costs. Stuck and failed cubes are listed as full:SEED:i (replay with solve_test.py --replay).
"""
import multiprocessing as mp
import os
import sys
from collections import Counter

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5")
sys.path.insert(0, os.path.abspath(HERE))
import solve_test as T  # noqa: E402
m = T.m

LOCK = None                                   # centre colours that 6a and 6b must keep (order 2 only)


def colours(st):
    return [m.STICKERS[st[i]][1] for i in T.CENTRE_ST]


def locked(st):
    return LOCK is None or colours(st) == LOCK


_keep_except, _keep5c, _play = T.keep_except, T.keep5c, T.Run.play
T.keep_except = lambda st, free: _keep_except(st, free) and locked(st)
T.keep5c = lambda st: _keep5c(st) and locked(st)


def play(self, seq, step, ids=None, trailing=()):
    global LOCK
    _play(self, seq, step, ids, trailing)
    if LOCK is not None and ids and "s6b-parity" in ids:
        LOCK = colours(self.st)               # u moved centres on purpose: from here on keep them as they are now


T.Run.play = play


def centres_first(r):
    """6c before the edge halves: the page's 6c algs, keeping every non-centre piece where it is (up to U) and yellow centres."""
    start = r.st
    near = [m.run(u, start) if u else start for u in T.UT]
    keep = lambda st: T.yellow_centres_ok(st) and any(all(st[i] == s[i] for i in T.OTHER_ST) for s in near)  # noqa: E731
    score = lambda st: sum(m.STICKERS[st[i]][1] == m.STICKERS[T.S0[i]][1] for i in T.SIDE_CENTRE_ST)  # noqa: E731
    T.greedy(r, "6c", score, keep, len(T.SIDE_CENTRE_ST), limit=80)


def solve(a):
    global LOCK
    order, seed, i = a
    LOCK = None
    r, info = T.Run(T.make("full", seed, i)), {"twice": False, "extra": 0, "parity": False}
    step = ""
    try:
        for step, f in T.STEPS[:6]:
            f(r)
        if order == 1:
            for step, f in T.STEPS[6:]:
                f(r)
        else:
            step = "6c"
            centres_first(r)
            LOCK = colours(r.st)
            for step, f in T.STEPS[6:8]:
                f(r)
            LOCK = None
            u = T.aligned(r.st, T.UT, m.solved)
            if u is not None:
                r.play(u, "6c", trailing=("U",))
            else:
                step, n0 = "6c again", r.n
                info["twice"] = True
                T.step5d(r)
                info["extra"] = r.n - n0
        if not m.solved(r.st):
            raise T.Fail("not solved at the end")
        end = "solved"
    except T.Stuck as e:
        end = f"stuck in {step}: {e}"
    except T.Fail as e:
        end = f"FAIL in {step}: {e}"
    except Exception as e:
        end = f"FAIL in {step}: {type(e).__name__}: {e}"
    info["parity"] = "s6b-parity" in r.used
    return order, i, end, r.n, info


def report(order, seed, rows):
    ends = Counter(e.split(":")[0] for _, _, e, _, _ in rows)
    solved = [n for _, _, e, n, _ in rows if e == "solved"]
    par = [x for x in rows if x[4]["parity"]]
    out = [f"order {order} ({'6a, 6b, 6c' if order == 1 else '6c, 6a, 6b (+ 6c again)'}): {len(rows)} cubes: " + ", ".join(f"{k} {v}" for k, v in sorted(ends.items()))
           + (f" | turns mean {sum(solved) / len(solved):.1f}" if solved else "") + f" | parity in 6b: {len(par)}"]
    if order == 2:
        tw = [x for x in rows if x[4]["twice"]]
        out.append(f"   6c twice: {len(tw)} cubes ({sum(x[4]['parity'] for x in tw)} of them with parity); the second 6c costs {sum(x[4]['extra'] for x in tw) / max(1, len(tw)):.1f} "
                   f"turns on those cubes = {sum(x[4]['extra'] for x in rows) / len(rows):.1f} a cube over all cubes, "
                   f"{sum(x[4]['extra'] for x in par) / max(1, len(par)):.1f} a cube over the parity cubes")
    for _, i, e, _, _ in [x for x in rows if x[2] != "solved"][:40]:
        out.append(f"   full:{seed}:{i}  {e}")
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--progress" in args:
        T.PROGRESS_FILE = args[args.index("--progress") + 1]
    n, seed = int(args[0]), int(args[1]) if len(args) > 1 and args[1].isdigit() else 1
    out = []
    with mp.Pool() as pool:
        for order in (1, 2):
            rows, bar = [], T.Progress(f"order {order}, {n} cubes", n)
            for row in pool.imap(solve, [(order, seed, i) for i in range(n)], chunksize=4):
                rows.append(row)
                bar.step()
            bar.done()
            out += report(order, seed, rows)
            print("\n".join(report(order, seed, rows)), flush=True)
            if order == 1:
                ORDER1 = {i: (e, k, x) for _, i, e, k, x in rows}
            else:
                both = [(ORDER1[i][1], k) for _, i, e, k, _ in rows if e == "solved" and ORDER1[i][0] == "solved"]
                if both:
                    print(f"   cubes solved in both orders ({len(both)}): turns mean {sum(a for a, _ in both) / len(both):.1f} (order 1) "
                          f"vs {sum(b for _, b in both) / len(both):.1f} (order 2)")
