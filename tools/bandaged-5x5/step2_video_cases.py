"""Real scrambled cubes for the step 2 video: several for each of the 22 pictures, and whole steps told loop by loop.

    python3 tools/bandaged-5x5/step2_video_cases.py 800            # scrambles full:1:0 ... full:1:799, about 10 s
    python3 tools/bandaged-5x5/step2_video_cases.py 800 800        # the next 800 are added to what is there
    python3 tools/bandaged-5x5/step2_video_cases.py tell 12        # one whole step 2 told as the recipe goes, to choose an example
    python3 tools/bandaged-5x5/step2_video_cases.py check          # plays every line again on the model

Writes step2_video_cubes.txt beside this file. A line, as in the video's own step2_cubes.txt:
    1-R 2 full:1:17 y Fw ...      case 1, slot right of the centre; 2 tiles down; the scramble; all moves up to the picture
    red-1-R 3 full:1:40 ...       looks like case 1, but a long tile lies in a red outline; after the ; the name of that spot
    whole-4 4 full:1:93 ...       a whole step 2 with 4 cases; after the ; every hold and case: "y Dw2 : 6-L : Lw' f Lw | ..."
Follows the page's recipe with the site's own data (model.STEP2_LIST, conditions.py): colour, side in front (y), Dw, source
in front. Every cube is the solved cube, scrambled, with step 1 done by the beginner guide, so every cube is real."""
import multiprocessing as mp
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "guides", "bandaged-5x5"))
ARGS, sys.argv = sys.argv[1:], sys.argv[:1]
import model as M  # noqa: E402
import solve_test as T  # noqa: E402

OUT = os.path.join(HERE, "step2_video_cubes.txt")
KEEP = 4                                                    # cubes for each picture
CASES = [(f"{num}-{cid[-1]}", colour, mv, T.BY_ID[cid]["conditions"]["check"])
         for num, colour, _, algs in M.STEP2_LIST for cid, mv, _ in algs]
HOLDS = [(y, d) for y in ("", "y", "y2", "y'") for d in ("", "Dw", "Dw2", "Dw'")]


def tidy(seq):
    """Join turns of one layer that follow each other (y y2 -> y', Dw Dw -> Dw2)."""
    out = []
    for t in seq.split():
        base = t.rstrip("'2")
        n = {"": 1, "2": 2, "'": 3}[t[len(base):]]
        if out and out[-1][0] == base:
            n = (n + out.pop()[1]) % 4
        if n:
            out.append((base, n))
    return " ".join(b + ["", "", "2", "'"][n] for b, n in out)


def start(i, seed=1):
    """(cube after step 1, the moves to it from the scramble full:SEED:i)."""
    r = T.Run(T.make("full", seed, i))
    log = []
    turn = lambda s: (log.append(s), T.Run.turn(r, s)) if s else None  # noqa: E731
    for w in M.WHOLE_TURNS:
        if T.centres_home(M.run(w, r.st) if w else r.st):
            turn(w)
            break
    seq = T.beginner_moves(r.st, ["cross", "corners"])
    r.st = M.run(seq, r.st, M.BARS, check=True)
    log.append(seq)
    turn(next(w for w in M.WHOLE_TURNS if T.yellow_ok(M.run(w, r.st) if w else r.st)))
    return r.st, tidy(" ".join(log))


def why_not(st, check):
    """The conditions of a picture that this cube breaks."""
    cache = {}
    return [p for p in check if not T.test(st, p, cache)]


def recipe(st):
    """The next case as the recipe finds it: (side, Dw, key, moves), and what was in front but didn't fit before it."""
    passed = []
    for colour in ("green", "blue", "grey"):
        for y, d in HOLDS:
            s1 = M.run(T.join(y, d), st) if y or d else st
            for key, c, mv, check in CASES:
                if c != colour:
                    continue
                bad = why_not(s1, check)
                if not bad:
                    return (y, d, key, mv), passed
                if not any(b.startswith("tile") for b in bad):
                    passed.append((colour, y, d, key, bad))
    raise SystemExit("no case fits")


def one(i):
    """Every picture met on scramble i, as (key, tiles down, i, moves, more)."""
    st, log = start(i)
    met, told, n0 = [], [], len(T.down(st))
    log0 = log
    while T.down(st):
        n = len(T.down(st))
        (y, d, key, mv), passed = recipe(st)
        for c, y1, d1, k1, bad in passed:
            if c == "green" and len(bad) == 1 and bad[0].startswith("not tile"):       # only one red outline is taken
                met.append(("red-" + k1, n, i, tidy(T.join(log, y1, d1)), bad[0][9:]))
        pre = T.join(y, d)
        met.append((key, n, i, tidy(T.join(log, pre)), ""))
        told.append(f"{pre or '-'} : {key} : {mv}")
        st = M.run(T.join(pre, mv), st, M.BARS, check=True)
        log = T.join(log, pre, mv)
    met.append((f"whole-{len(told)}", n0, i, log0, " | ".join(told)))
    return met


def read():
    rows = []
    if os.path.exists(OUT):
        for line in open(OUT, encoding="utf-8"):
            if line.strip() and line[0] != "#":
                a, _, more = line.strip().partition(" ; ")
                key, n, scr, moves = (a.split(" ", 3) + [""])[:4]
                rows.append((key, int(n), int(scr.split(":")[2]), moves, more))
    return rows


def rank(row):
    """Easy to look at first: few tiles down, then a short way to it. A whole step: the most different cases."""
    if row[0].startswith("whole"):
        keys = [t.split(" : ")[1].split("-")[0] for t in row[4].split(" | ")]
        return (len(keys) - len(set(keys)), sum(k in ("5", "10", "11") for k in keys), len(row[4]))
    return (row[1], len(row[3].split()), row[2])


def write(rows):
    by = {}
    for r in set(rows):
        by.setdefault(r[0], []).append(r)
    order = [c[0] for c in CASES] + ["red-" + c[0] for c in CASES] + [f"whole-{k}" for k in range(1, 20)]
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("# Written by step2_video_cases.py (what a line says: see there). Every cube is real: scrambled, step 1 done.\n")
        for key in order:
            for k, n, i, moves, more in sorted(by.get(key, []), key=rank)[:KEEP]:
                f.write(f"{k} {n} full:1:{i} {moves}" + (f" ; {more}" if more else "") + "\n")
    return {k: min(len(by.get(k, [])), KEEP) for k in order}


def check():
    rows, checks = read(), {c[0]: c for c in CASES}
    for key, n, i, moves, more in rows:
        st = M.run(moves, T.make("full", 1, i), M.BARS, check=True)
        assert any(T.yellow_ok(M.run(y, st) if y else st) for y in ("", "y", "y2", "y'")), (key, i, "yellow layer")
        assert len(T.down(st)) == n, (key, i)
        if key.startswith("whole"):
            for part in more.split(" | "):
                pre, k, mv = part.split(" : ")
                st = M.run("" if pre == "-" else pre, st, M.BARS, check=True)
                assert not why_not(st, checks[k][3]) and mv == checks[k][2], (key, i, part)
                st = M.run(mv, st, M.BARS, check=True)
            assert not T.down(st), (key, i)
        else:
            bad = why_not(st, checks[key.replace("red-", "")][3])
            assert bad == (["not tile " + more] if key.startswith("red-") else []), (key, i, bad)
            if not bad:
                M.run(checks[key][2], st, M.BARS, check=True)
    print(f"ok  {len(rows)} lines play as they say")


def tell(i):
    st, _ = start(i)
    print(f"scramble full:1:{i}: {len(T.down(st))} tiles down")
    while T.down(st):
        (y, d, key, mv), passed = recipe(st)
        for c, y1, d1, k1, bad in passed:
            print(f"    {c}, side {y1 or 'as it is'}, {d1 or 'no Dw'}: looks like {k1}, but {', '.join(b.replace('not tile', 'red taken') for b in bad)}")
        print(f"  {y or '-'} {d or '-'}: case {key}: {mv}")
        st = M.run(T.join(y, d, mv), st, M.BARS, check=True)


if __name__ == "__main__":
    if ARGS[0] == "check":
        check()
    elif ARGS[0] == "tell":
        tell(int(ARGS[1]))
    else:
        count, first = int(ARGS[0]), int(ARGS[1]) if len(ARGS) > 1 else 0
        rows = read() if first else []
        with mp.Pool() as pool:
            for met in pool.imap_unordered(one, range(first, first + count), chunksize=10):
                rows += met
        got = write(rows)
        print("cubes for each picture:", " ".join(f"{k}:{v}" for k, v in got.items() if not k.startswith(("red", "whole"))))
