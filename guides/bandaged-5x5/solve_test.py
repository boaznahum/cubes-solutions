"""Solve random bandaged 5x5s from start to finish using only the page's cases.

    python3 solve_test.py                 # 10, 100, 1000 mixes of each kind
    python3 solve_test.py 5000            # 5000 of each kind
    python3 solve_test.py 10 100 --seed 3 --no-cache

Two kinds of mix:
  full     a real scramble (any turn the tiles allow). Tests step 1, then how often step 2's
           cases on the page cover the cube (one tile down, or the two-tile case), and the rest.
  tiles-up a mix that keeps the 8 edge-half tiles up (whatever the 3x3 and the small pieces):
           every step from 1 to 5d, end to end, as a reader would.

Each mix ends as one of
  solved   followed the page to a solved cube, no turn blocked
  gap      step 2 with tiles down in a way the page has no case for yet (counted, not a failure)
  FAIL     anything else: a blocked turn, a step that doesn't reach its goal, no case fits,
           or not solved at the end. Exit code 1, with the mix's number to replay it:
           python3 solve_test.py --replay full:7:123     (kind:seed:number)

How each step is followed
  1, 3     the 3x3 beginner guide's solver (yellow where it says white), every letter two-layer
  2, 4, 5a, 5b   model.py's functions that do what the page says (step2_one, step4_solve, ...)
  2        model.step2_phase1 then step2_phase2 (the page's phases); every turn replayed
  2 (older model, no phases)   the one-tile cases; two down: the page's case Dw2 l Dw l, tried in every hold (y, Dw), kept if it leaves at
                 most one tile down and yellow whole
  5c, 5d   any of the page's cases (from algs.json), in any hold, each one bringing the step
           closer; if none does, two in a row. 5c parity: u, then 5b and 5c again.

Results are cached in .solve-cache.json by the secret ids of algs.json and the code of
model.py and this file: if none changed, a run is not done again.
"""
import hashlib
import json
import multiprocessing as mp
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import model as m  # noqa: E402

CACHE = os.path.join(HERE, ".solve-cache.json")
YT = ["", "y", "y2", "y'"]
UT = ["", "U", "U2", "U'"]
S0 = m.run(m.HOLD5B)            # solved, held turned over (white on top), as in 5b-5d


class Fail(Exception):
    pass


def algs():
    with open(os.path.join(HERE, "algs.json"), encoding="utf-8") as f:
        return json.load(f)


ALGS = algs()
CASES = {c["id"]: c["moves"] for c in ALGS["cases"]}


def by_step(step):
    return [(c["id"], c["moves"]) for c in ALGS["cases"] if c["step"] == step]


def join(*parts):
    return " ".join(p for p in parts if p)


def inv(s):
    return m.invert(s) if s else ""


class Run:
    def __init__(self, st):
        self.st = st
        self.n = 0

    def play(self, seq, step):
        if not seq:
            return
        try:
            self.st = m.run(seq, self.st, m.BARS, check=True)
        except m.Blocked as e:
            raise Fail(f"step {step}: turn {e} blocked in {seq}")
        self.n += len(seq.split())

    def hold(self, ok, step):
        for r in m.WHOLE_TURNS:
            if ok(m.run(r, self.st) if r else self.st):
                self.st = m.run(r, self.st) if r else self.st
                return
        raise Fail(f"step {step}: no way to hold the cube")


def centres_home(st):
    return all(st[m.PIECE_ST[c][0]] == m.PIECE_ST[c][0] for c in m.POSITIONS if m.kind(c) == "centre")


def beginner():
    bg = m._beginner()
    bg.COLOUR = {**bg.COLOUR, "U": "white", "D": "yellow"}     # yellow where it says white
    return bg


YELLOW_LAYER = [p for p in m.POSITIONS if p[1] == 2 and m.kind(p) in ("corner", "midge")]


def step1(r):
    r.hold(centres_home, "1")
    bg = beginner()
    s = bg.Solver(m.to_3x3(r.st, bg))
    s.cross()
    s.corners()
    r.play(m.wide(" ".join(s.moves)), "1")
    r.hold(centres_home, "1")
    if not all(r.st[i] == i for p in YELLOW_LAYER for i in m.PIECE_ST[p]):
        raise Fail("step 1: the yellow layer is not done")


def yellow_ok(st):
    return centres_home(st) and all(st[i] == i for p in YELLOW_LAYER for i in m.PIECE_ST[p])


def down(st):
    return [h for h, at in m.tile_places(st).items() if at is None]


def step2(r):
    if hasattr(m, "step2_page"):        # the page's moves only: what a reader can do
        st, moves, status = m.step2_page(r.st)[:3]
        if status != "done":
            return f"page moves stuck, {len(down(st))} down"
        r.play(" ".join(moves), "2")           # replayed: every turn checked against the tiles
        if r.st != st or down(r.st) or not yellow_ok(r.st):
            raise Fail("step 2: not all tiles up, or yellow broken")
        return None
    if hasattr(m, "step2_phase2"):      # the model's full search (not only page moves)      # the page's step 2: phase 1, then phase 2
        e1, mv1, s1 = m.step2_phase1(r.st)
        if s1 != "done":
            return f"phase 1 stuck, {len(down(e1))} down"
        e2, mv2, s2 = m.step2_phase2(e1)
        if s2 != "done":
            return f"phase 2 stuck, {len(down(e2))} down"
        r.play(" ".join(mv1 + mv2), "2")       # replayed: every turn checked against the tiles
        if r.st != e2 or down(r.st) or not yellow_ok(r.st):
            raise Fail("step 2: not all tiles up, or yellow broken")
        return None
    for _ in range(10):
        d = down(r.st)
        if not d:
            return None
        if len(d) == 1:
            st, moves = m.step2_one(r.st)
            r.play(moves, "2")
            if len(down(r.st)) != 0 or not yellow_ok(r.st):
                raise Fail("step 2: the one-tile case did not bring the tile up")
            continue
        if len(d) == 2:
            done = False
            for t in YT:
                for a in ("", "Dw", "Dw'", "Dw2"):
                    seq = join(t, a, CASES["s2-two"], inv(a), inv(t))
                    if not m.legal(seq, r.st, m.BARS):
                        continue
                    nx = m.run(seq, r.st)
                    nx_held = nx
                    for b in ("", "Dw", "Dw'", "Dw2"):     # the reader turns Dw back as needed
                        c = m.run(b, nx) if b else nx
                        if yellow_ok(c):
                            nx_held, seq = c, join(seq, b)
                            break
                    if yellow_ok(nx_held) and len(down(nx_held)) <= 1:
                        r.play(seq, "2")
                        done = True
                        break
                if done:
                    break
            if done:
                continue
        loc = m.where(r.st)
        kinds = sorted(m.down_kind(loc[p], loc[q]) or ("flat on yellow" if loc[p][1] == 2 and loc[q][1] == 2 else "other")
                       for p, q in m.EDGE_TILES if m.tile_places(r.st)[m.tile_place(p)] is None)
        return f"{len(d)} down ({', '.join(kinds)})"
    raise Fail("step 2 does not end")


def step3(r):
    bg = beginner()
    s = bg.Solver(m.to_3x3(r.st, bg))
    s.solve()
    r.play(m.wide(" ".join(s.moves)), "3")
    r.hold(m.frame_ok, "3")
    if down(r.st):
        raise Fail("step 3: a long tile came down")


def step4(r):
    try:
        st, names = m.step4_solve(r.st)
    except (AssertionError, IndexError) as e:
        raise Fail(f"step 4: {e}")
    r.st, r.n = st, r.n + sum(len(CASES["s4-" + n.replace(": ", "-").replace(" ", "-")].split()) for n in names)
    if not all(r.st[i] == i for p, q in m.EDGE_TILES for x in (p, q) for i in m.PIECE_ST[x]) or not m.frame_ok(r.st):
        raise Fail("step 4: tiles not home")


def step5a(r):
    for _ in range(40):
        try:
            nx = m.step5a_one(r.st)
        except AssertionError as e:
            raise Fail(f"step 5a: {e}")
        if nx is None:
            break
        r.st, r.n = nx, r.n + 8
    else:
        raise Fail("step 5a does not end")
    for u in ("", "Uw", "Uw2", "Uw'"):     # one Uw turn lines the sides up
        if m.frame_ok(m.run(u, r.st) if u else r.st):
            r.play(u, "5a")
            break
    else:
        raise Fail("step 5a: no Uw turn lines the sides up")
    if not all(m.on_top(r.st, p) for p in m.TOP_CENTRES):
        raise Fail("step 5a: yellow centres not done")


def step5b(r):
    for _ in range(40):
        try:
            nx = m.step5b_one(r.st)
        except AssertionError as e:
            raise Fail(f"step 5b: {e}")
        if nx is None:
            break
        r.st, r.n = nx, r.n + 8
    else:
        raise Fail("step 5b does not end")
    for u in UT:                            # turn U until the white layer lines up
        if keep5c(m.run(u, r.st) if u else r.st):
            r.play(u, "5b")
            return
    raise Fail("step 5b: the cube is not as 5c starts (after any U turn)")


def greedy(r, step, options, score, keep, goal, limit=30):
    """Play the option that raises score most (keeping keep); if none, the best pair."""
    cur = score(r.st)
    for _ in range(limit):
        if cur >= goal:
            return True
        best = None
        for name, seq in options:
            if not m.legal(seq, r.st, m.BARS):
                continue
            nx = m.run(seq, r.st)
            if keep(nx):
                s = score(nx)
                if s > cur and (best is None or s > best[0]):
                    best = (s, seq)
        if best is None:
            firsts = []
            for name, seq in options:
                if m.legal(seq, r.st, m.BARS):
                    nx = m.run(seq, r.st)
                    if keep(nx):
                        firsts.append((seq, nx))
            for seq1, st1 in firsts:
                for name, seq in options:
                    if not m.legal(seq, st1, m.BARS):
                        continue
                    nx = m.run(seq, st1)
                    if keep(nx):
                        s = score(nx)
                        if s > cur and (best is None or s > best[0]):
                            best = (s, join(seq1, seq))
        if best is None:
            return False
        r.play(best[1], step)
        cur = best[0]
    return cur >= goal


SLOTS5C = list(m.SLOT5C.values())
SIDE_CENTRES = [p for p in m.POSITIONS if m.kind(p) in ("x", "t") and p[1] != -2]   # held turned over: yellow at y = -2
KEEP5C = [i for p in m.POSITIONS if p not in SLOTS5C and m.kind(p) not in ("x", "t") for i in m.PIECE_ST[p]]
YELLOW_CENTRE_ST = [i for p in m.POSITIONS if m.kind(p) in ("x", "t") and p[1] == -2 for i in m.PIECE_ST[p]]
OPT5C = [(f"{t}{cid}", join(t, mv, inv(t))) for t in YT for cid, mv in by_step("5c") if cid != "s5c-parity"]


def score5c(st):
    return sum(all(st[i] == S0[i] for i in m.PIECE_ST[p]) for p in SLOTS5C)


def keep5c(st):
    """Everything but the white edge halves and the side centres stays; yellow centres by colour."""
    return all(st[i] == S0[i] for i in KEEP5C) and all(m.STICKERS[st[i]][1] == m.STICKERS[S0[i]][1] for i in YELLOW_CENTRE_ST)


def step5c(r, parity_done=False):
    if greedy(r, "5c", OPT5C, score5c, keep5c, 8):
        return
    if not parity_done and score5c(r.st) == 6 and m.white_parity(r.st, S0):
        r.play(CASES["s5c-parity"], "5c parity")
        step5b(r)
        return step5c(r, True)
    raise Fail(f"step 5c: stuck with {score5c(r.st)} of 8 halves home"
               + (" after the parity fix" if parity_done else ""))


CENTRES = [p for p in m.POSITIONS if m.kind(p) in ("x", "t")]
CENTRE_ST = [i for p in CENTRES for i in m.PIECE_ST[p]]
OTHER_ST = [i for p in m.POSITIONS if m.kind(p) not in ("x", "t") for i in m.PIECE_ST[p]]
S0U = [m.run(u, S0) if u else S0 for u in UT]
OPT5D = [(f"{t}{u}{cid}", join(t, u, mv, inv(t))) for t in YT for u in UT for cid, mv in by_step("5d")]


SIDE_CENTRE_ST = [i for i in CENTRE_ST if m.STICKERS[i][0][1] != 2]     # white top is the store


def score5d(st):
    """Side centre stickers showing their face's colour (same-colour centres look alike).
    The white top doesn't count: it is the store, and comes out white when the sides are done."""
    return sum(m.STICKERS[st[i]][1] == m.STICKERS[S0[i]][1] for i in SIDE_CENTRE_ST)


def keep5d(st):
    return any(all(st[i] == s[i] for i in OTHER_ST) for s in S0U)


def step5d(r):
    if not greedy(r, "5d", OPT5D, score5d, keep5d, len(SIDE_CENTRE_ST), limit=80):
        raise Fail(f"step 5d: stuck with {len(SIDE_CENTRE_ST) - score5d(r.st)} side centre stickers wrong")
    for u in UT:
        st = m.run(u, r.st) if u else r.st
        if m.solved(st):
            r.st = st
            return
    raise Fail("5d: not solved after any U turn")


def follow(st):
    """('solved', turns) or ('gap', what) or ('FAIL', why)."""
    r = Run(st)
    try:
        step1(r)
        gap = step2(r)
        if gap:
            return "gap", "step 2: " + gap
        step3(r)
        step4(r)
        step5a(r)
        r.st = m.run(m.HOLD5B, r.st)
        step5b(r)
        step5c(r)
        step5d(r)
        return "solved", r.n
    except Fail as e:
        return "FAIL", str(e)
    except Exception as e:      # a bug in a rule function counts as a failure too
        return "FAIL", f"{type(e).__name__}: {e}"


def tiles_up_mix(rng):
    """A cube with the 8 edge-half tiles up: the later steps' sequences in random holds
    (they move the tiles round and mix the small pieces, parity too), then two-layer and
    middle turns (they mix the 3x3; each tile rides inside its corner chunk)."""
    st = m.SOLVED
    later = [c for c in ALGS["cases"] if c["step"] in ("4", "5a", "5b", "5c", "5d")]
    for _ in range(30):
        c = rng.choice(later)
        hold = "" if c["step"] in ("4", "5a") else m.HOLD5B
        t, u = rng.choice(YT), rng.choice(UT if c["step"] in ("5b", "5c", "5d") else [""])
        seq = join(hold, t, u, c["moves"], inv(t), inv(hold))
        if m.legal(seq, st, m.BARS):
            st = m.run(seq, st)
    if rng.random() < 0.5:
        st = m.run(join(m.HOLD5B, CASES["s5c-parity"], inv(m.HOLD5B)), st)
    turns = [f + "w" + s for f in "UDRLFB" for s in ("", "'", "2")] + [x + s for x in "MES" for s in ("", "'", "2")]
    st = m.run(" ".join(rng.choice(turns) for _ in range(40)), st)
    w = rng.choice(m.WHOLE_TURNS)
    return m.run(w, st) if w else st


def make(kind, seed, i):
    rng = random.Random(f"{kind}:{seed}:{i}")
    if kind == "full":
        return m.scramble(rng, bars=m.BARS)
    return tiles_up_mix(rng)


def one(args):
    kind, seed, i = args
    res, info = follow(make(kind, seed, i))
    return kind, i, res, info


def code_key():
    h = hashlib.sha1(ALGS["version"].encode())
    for f in ("model.py", "solve_test.py", os.path.join("..", "beginner-3x3", "model.py")):
        with open(os.path.join(HERE, f), "rb") as fh:
            h.update(fh.read())
    return h.hexdigest()[:12]


def report(kind, n, seed, rows):
    solved = [x for _, _, r, x in rows if r == "solved"]
    gaps = {}
    for _, _, r, x in rows:
        if r == "gap":
            gaps[x] = gaps.get(x, 0) + 1
    fails = [(i, x) for _, i, r, x in rows if r == "FAIL"]
    line = f"{kind:8} {n:5}: {len(solved)} solved"
    if solved:
        line += f" ({min(solved)}-{max(solved)} turns, mean {sum(solved) // len(solved)})"
    if gaps:
        line += f", {sum(gaps.values())} stop at a step 2 gap"
    line += f", {len(fails)} FAIL"
    out = [line]
    for g, k in sorted(gaps.items(), key=lambda z: -z[1])[:6]:
        out.append(f"           gap x{k}: {g}")
    for i, x in fails[:10]:
        out.append(f"   FAIL {kind}:{seed}:{i}  {x}")
    return out, len(fails)


def main():
    args = sys.argv[1:]
    if "--replay" in args:
        kind, seed, i = args[args.index("--replay") + 1].split(":")
        print(follow(make(kind, int(seed), int(i))))
        return
    seed = int(args[args.index("--seed") + 1]) if "--seed" in args else 1
    use_cache = "--no-cache" not in args
    sizes = [int(a) for a in args if a.isdigit() and not (args.index(a) > 0 and args[args.index(a) - 1] == "--seed")] or [10, 100, 1000]
    key = code_key()
    cache = {}
    if use_cache and os.path.exists(CACHE):
        with open(CACHE) as f:
            cache = json.load(f)
    print(f"cases version {ALGS['version']}, code {key}")
    total_fail = 0
    with mp.Pool() as pool:
        for n in sizes:
            for kind in ("tiles-up", "full"):
                ck = f"{key}:{kind}:{n}:{seed}"
                if ck in cache:
                    lines, nf = cache[ck]
                    print("\n".join(lines) + "   (cached)")
                else:
                    rows = pool.map(one, [(kind, seed, i) for i in range(n)], chunksize=4)
                    lines, nf = report(kind, n, seed, rows)
                    print("\n".join(lines))
                    cache[ck] = [lines, nf]
                total_fail += nf
                sys.stdout.flush()
    if use_cache:
        with open(CACHE, "w") as f:
            json.dump(cache, f, indent=0)
    if total_fail:
        print(f"FAIL: {total_fail} mixes failed")
        sys.exit(1)
    print("ok  no failures")


if __name__ == "__main__":
    main()
