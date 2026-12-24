"""After a blue or grey case of step 2: which tile can go up next (Boaz, 2026-12-23: "it is important to mention that the
tile is moved but also other, so the case is unlocked by this or this, is it true?")? For every cube of the watcher's runs on
which a grey case came up (and the first N with a blue one), the cube is made again and played up to that case as the
run's file says; after its moves every green case that fits, in all 16 holds, is found, and whether its source is the tile that
the case marked orange, the tile it marked purple (case 10) or another one.
    python3 tools/bandaged-5x5/step2_what_unlocks.py [RUNDIR] [N]      # default: step2-recipe-021f103, 200 blue; a few seconds
    python3 tools/bandaged-5x5/step2_what_unlocks.py every             # the same for EVERY way the tiles can lie on a real cube
                                     # with no green case (step2_every_way.py), and which green case, in which hold, always fits next"""
import glob
import multiprocessing as mp
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.join(HERE, "..", "..", "guides", "bandaged-5x5")
ARGS, sys.argv = sys.argv[1:], sys.argv[:1]
sys.path.insert(0, HERE)
import step2_video_cases as V  # noqa: E402
M, T = V.M, V.T
EVERY = ARGS[:1] == ["every"]
if EVERY:
    sys.argv = [sys.argv[0], os.path.join(GUIDE, "index.html")]
    import step2_every_way as E  # noqa: E402  (reads the page's cases)
RUN = os.path.join(GUIDE, "test-runs", ARGS[0] if ARGS else "step2-recipe-021f103")
N = int(ARGS[1]) if len(ARGS) > 1 else 200


def at(st, cells):
    """The long tile (its two home places) that covers these two squares."""
    spot = {M.grid_sticker(c[0], int(c[1]), int(c[2]))[0] for c in cells}
    loc = M.where(st)
    return next(t for t in M.EDGE_TILES if {loc[p] for p in t} == spot)


def ups(st):
    return {h for h, v in M.tile_places(st).items() if v}


def next_green(state):
    """[(case, {(turns, green case): which tile it takes})] for each case of the first colour that fits, in each hold."""
    name = lambda n: f"{n.rstrip('m')}-{'L' if n.endswith('m') else 'R'}"  # noqa: E731
    tile = {k: E.bit(" ".join(next(c for c in chk if c.startswith("tile")).split()[1:])) for k, _, _, chk in V.CASES}
    out = []
    for colour in ("blue", "grey"):
        for n, c, need, no, moves in E.CASES:
            for to in E.HOLD.values():
                s = E.move(state, to)
                if c != colour or s & need != need or s & no:
                    continue
                go = E.CARRY[moves]
                orange, purple = (go[b.bit_length() - 1] if b else 0 for b in (tile[name(n)], need & ~tile[name(n)]))
                s, fit = E.move(s, go), {}
                for h, turn in E.HOLD.items():
                    q = E.move(s, turn)
                    for g, gc, gneed, gno, _ in E.CASES:
                        if gc == "green" and q & gneed == gneed and not q & gno:
                            it = tile[name(g)]
                            fit[h, g] = "orange" if it == E.move(orange, turn) else "purple" if purple and it == E.move(purple, turn) else "another"
                out.append((n, fit))
        if out:
            break
    return out


def after(a):
    seed, i, steps, k = a
    run = T.Run(T.make("full", seed, i))
    T.step1(run)
    st = run.st
    for n, (y, d, colour, num, mv) in enumerate(steps[:k + 1]):
        hold = " ".join(["y"] * int(y) + ["Dw"] * int(d))
        st = M.run(hold, st) if hold else st
        if n == k:
            key = f"{num.rstrip('m')}-{'L' if num.endswith('m') else 'R'}"
            chk = next(c for c4, _, _, c in V.CASES if c4 == key)
            assert T.holds(st, chk), (a, key)
            orange = at(st, next(c for c in chk if c.startswith("tile")).split()[1:])
            was = {t: M.where(st)[t[0]] for t in M.EDGE_TILES}
            up = {t for t in M.EDGE_TILES if M.tile_places(st)[M.tile_place(t[0])]}
        st = M.run(mv, st, M.BARS, check=True)
    now = {t for t in M.EDGE_TILES if M.tile_places(st)[M.tile_place(t[0])]}
    fell = up - now
    other = any(M.where(st)[t[0]] != was[t] for t in M.EDGE_TILES if t not in up and t != orange)
    src = set()
    for h in V.HOLDS:
        q = " ".join(x for x in h if x)
        s = M.run(q, st) if q else st
        for _, c, _, chk in V.CASES:
            if c == "green" and T.holds(s, chk):
                t = at(s, next(x for x in chk if x.startswith("tile")).split()[1:])
                src.add("orange" if t == orange else "purple" if t in fell else "another")
    return num.rstrip("m"), " or ".join(sorted(src, key=["orange", "purple", "another"].index)) or "no green yet", other


if __name__ == "__main__" and EVERY:
    with mp.Pool() as p:
        ways, n = E.hard_ways(p)
        got = [x for r in p.map(next_green, ways, chunksize=10) for x in r]
    print(f"{len(ways)} real ways with no green case, of {n}")
    for c in sorted({x[0] for x in got}, key=lambda c: (int(c.rstrip("m")), c)):
        mine = [f for x, f in got if x == c]
        print(f"case {c}: fits {len(mine)} times")
        for what, k in Counter(" or ".join(sorted(set(f.values()), key=["orange", "purple", "another"].index)) or "no green yet" for f in mine).most_common():
            print(f"    next green can take: {what}: {k}")
        for who in ("orange", "purple", "another"):         # by the kind of green case, the hold left out
            print(f"    {who}:", dict(Counter(", ".join(sorted({g.rstrip('m') for (_, g), w in f.items() if w == who}, key=int)) or "-" for f in mine).most_common(8)))
        same = Counter(tuple(sorted(x for x in f if "y" not in x[0])) for f in mine)
        print("    the same side stays in front:", {" / ".join(f"{h or 'no Dw'}: {g}" for h, g in k) or "nothing": n for k, n in same.most_common(3)})
        for (h, g), k in Counter(x for f in mine for x in f).most_common(4):
            print(f"    then {h or 'no turn'}, green case {g} fits: {k} ({dict(Counter(f[h, g] for f in mine if (h, g) in f))})")
elif __name__ == "__main__":
    jobs, blue = [], 0
    for name in sorted(glob.glob(os.path.join(RUN, "*.txt"))):
        for line in open(name, encoding="utf-8"):
            m = re.match(r"cube (\w+):(\d+) \|", line)
            steps = re.findall(r"after (\d) y, (\d) Dw: (\w+) (\d+m?): ([^;|\n]+)", line)
            for k, s in enumerate(steps if m else []):
                if s[2] == "grey" or s[2] == "blue" and blue < N:
                    blue += s[2] == "blue"
                    jobs.append((m[1], int(m[2]), [(*x[:4], x[4].strip()) for x in steps], k))
    with mp.Pool() as p:
        got = p.map(after, jobs, chunksize=4)
    for num in ("9", "10", "11"):
        mine = [g for g in got if g[0] == num]
        print(f"case {num}: {len(mine)} times; another tile that was down moved too: {sum(g[2] for g in mine)}")
        for what, n in Counter(g[1] for g in mine).most_common():
            print(f"    next green can take: {what}: {n}")
