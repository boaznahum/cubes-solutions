"""Yellow centres (5a) before finishing the 3x3? (Boaz, 2026-12-21: "I want to finish the yellow layer
before doing 3x3".)

Each real scramble goes through steps 1-3 (solve_test.py's, page algs only), then twice:
  A (the page now): finish the 3x3 (solve_test.step4), then the yellow centres (solve_test.step5a)
  B (Boaz's idea):  the yellow centres first (the 5a cases, keeping the yellow layer and the tiles home,
                    not the whole 3x3), then finish the 3x3
Every turn is checked against the long tiles and against the page's algs. Reports blocked turns, stuck
cubes, whether finishing the 3x3 keeps the yellow centres, and the turns of the two steps in each order.

Usage (from the repository root): python3 tools/bandaged-5x5/yellow_centres_first.py [n] [seed]
"""
import multiprocessing as mp
import os
import sys

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5")
sys.path.insert(0, DIR)
os.chdir(DIR)
import model as m  # noqa: E402
import solve_test as T  # noqa: E402


def top_ok(st):
    return sum(m.on_top(st, p) for p in m.TOP_CENTRES)


def base(st):
    """The yellow layer and the 8 tiles home (the 3x3 below not finished)."""
    return T.yellow_ok(st) and T.tiles_home(st) == 8


def centres_first(r):
    keep = lambda st: T.aligned(st, T.UWT, base) is not None  # noqa: E731
    T.greedy(r, "5a", top_ok, keep, len(m.TOP_CENTRES))
    r.play(T.aligned(r.st, T.UWT, base), "5a", trailing=("Uw",))


def finish(r):
    T.step4(r)
    if top_ok(r.st) < len(m.TOP_CENTRES):
        raise T.Fail("finishing the 3x3 moved a yellow centre")


def one(a):
    seed, i = a
    r = T.Run(T.make("full", seed, i))
    try:
        for f in (T.step1, T.step2, T.step3):
            f(r)
    except (T.Stuck, T.Fail) as e:
        return i, "before", str(e), None
    st3 = r.st
    out = {}
    for label, steps in (("A", [("3x3", T.step4), ("centres", T.step5a)]),
                         ("B", [("centres", centres_first), ("3x3", finish)])):
        rr = T.Run(st3)
        counts = {}
        try:
            for name, f in steps:
                n0 = rr.n
                f(rr)
                counts[name] = rr.n - n0
        except (T.Stuck, T.Fail) as e:
            return i, label, str(e), None
        ok = m.frame_ok(rr.st) and T.tiles_home(rr.st) == 8 and top_ok(rr.st) == len(m.TOP_CENTRES)
        if not ok:
            return i, label, "not finished", None
        out[label] = counts
    return i, "ok", "", out


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    with mp.Pool() as pool:
        res = pool.map(one, [(seed, i) for i in range(n)])
    ok = [x[3] for x in res if x[1] == "ok"]
    for i, kind, info, _ in res:
        if kind != "ok":
            print(f"  cube {i}: {kind}: {info}")
    if not ok:
        return
    for label, name in (("A", "page now: 3x3, then yellow centres"), ("B", "yellow centres first, then 3x3")):
        c = [sum(o[label].values()) for o in ok]
        cen = [o[label]["centres"] for o in ok]
        fin = [o[label]["3x3"] for o in ok]
        print(f"  {name:38}: both {sum(c) / len(c):.1f} turns (centres {sum(cen) / len(cen):.1f}, 3x3 {sum(fin) / len(fin):.1f})")
    print(f"{len(ok)} of {n} real scrambles (seed {seed}) done both ways; finishing the 3x3 kept the yellow centres in all of B")


if __name__ == "__main__":
    main()
