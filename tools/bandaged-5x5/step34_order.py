"""Would swapping steps 3 and 4 save turns? (Boaz's open question, 2026-12-21.)

Each real scramble is solved through steps 1 and 2 (solve_test.py's, page algs only), then twice:
  A (the page):   step 3 (finish the 3x3), then step 4 (tiles home)
  B (swapped):    step 4 first (keeping the yellow layer and the 8 tiles up), then step 3
Every turn is checked against the long tiles and against the page's algs (solve_test.Run.play).
Prints turns of steps 3 + 4 in each order, any blocked turn or stuck cube, and whether the
3x3 (frame) and the tile places come out the same.

Usage: python3 tools/bandaged-5x5/step34_order.py [n] [seed]
"""
import multiprocessing as mp
import os
import sys

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5")
sys.path.insert(0, DIR)
os.chdir(DIR)
import model as m  # noqa: E402
import solve_test as T  # noqa: E402


def home(st):
    return sum(all(st[i] == i for x in (p, q) for i in m.PIECE_ST[x]) for p, q in m.EDGE_TILES)


def step4_first(r):
    """Step 4 before step 3: same swaps; keep the yellow layer and the tiles up (the 3x3 isn't done)."""
    T.greedy(r, "4", home, lambda st: T.yellow_ok(st) and not T.down(st), 8)


def run(r, steps):
    counts = {}
    for name, f in steps:
        n0 = r.n
        f(r)
        counts[name] = r.n - n0
    return counts


def one(a):
    seed, i = a
    r = T.Run(T.make("full", seed, i))
    try:
        T.step1(r)
        T.step2(r)
    except (T.Stuck, T.Fail) as e:
        return i, "before", str(e), None, None, None
    st2 = r.st
    out = {}
    for label, steps in (("A", [("3", T.step3), ("4", T.step4)]),
                         ("B", [("4", step4_first), ("3", T.step3)])):
        rr = T.Run(st2)
        try:
            out[label] = (run(rr, steps), rr.st)
        except T.Stuck as e:
            return i, "stuck " + label, str(e), None, None, None
        except T.Fail as e:
            return i, "FAIL " + label, str(e), None, None, None
    (ca, sa), (cb, sb) = out["A"], out["B"]
    same_frame = m.frame_ok(sa) and m.frame_ok(sb) and home(sa) == 8 and home(sb) == 8
    return i, "ok", "", ca, cb, same_frame


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 50
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    with mp.Pool() as pool:
        res = pool.map(one, [(seed, i) for i in range(n)])
    ok = [x for x in res if x[1] == "ok"]
    bad = [x for x in res if x[1] != "ok"]
    for i, kind, info, *_ in bad:
        print(f"  cube {i}: {kind}: {info}")
    if not ok:
        return
    tot = lambda c: c["3"] + c["4"]
    a = [tot(x[3]) for x in ok]
    b = [tot(x[4]) for x in ok]
    s3 = sum(x[3]["3"] == x[4]["3"] for x in ok)
    s4 = sum(x[3]["4"] == x[4]["4"] for x in ok)
    print(f"{len(ok)} of {n} real scrambles (seed {seed}) done both ways, {len(bad)} not")
    print(f"  steps 3 + 4, page order (3 then 4): mean {sum(a) / len(a):.1f} turns, {min(a)}-{max(a)}")
    print(f"  steps 3 + 4, swapped (4 then 3):    mean {sum(b) / len(b):.1f} turns, {min(b)}-{max(b)}")
    print(f"  step 3 same number of turns both ways: {s3} of {len(ok)}; step 4: {s4} of {len(ok)}")
    print(f"  fewer with the swap: {sum(y < x for x, y in zip(a, b))}, more: {sum(y > x for x, y in zip(a, b))}")
    print(f"  3x3 solved and all 8 tiles home at the end, both ways: {sum(x[5] for x in ok)} of {len(ok)}")


if __name__ == "__main__":
    main()
