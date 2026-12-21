"""Solve random bandaged 5x5s with the page's algs only (ALG-RULES.md, rule 4).

    python3 solve_test.py                 # 10, 100, 1000 cubes of each kind
    python3 solve_test.py 5000 --progress progress.txt   # the bar also in a file, open it while it runs
    python3 solve_test.py 10 100 --seed 3 --no-cache
    python3 solve_test.py --replay full:1:7          # one cube, with the ids it used

What the solver may do. Only algs that are both on the page (a data-alg stamp in index.html with
the current secret id) and in algs.json, with conditions. Every move is
    a whole-cube turn (the hold), the set-up turns the alg's conditions allow, the alg's moves,
    and the hold undone
and every move the solver plays is checked against that (verify()), and its ids are recorded.
No search function of model.py is used (step2_phase1, step2_phase2, STEP2_UNBLOCK, STEP2_WIDE ...).
At the end of a step, turns of the step's set-up families line the cube up (the page's "turn Uw
until the sides line up").

How each step picks its alg: it tries every allowed alg in every hold and set-up the conditions
allow, and plays one that brings the step closer to its goal (if none does, two in a row). That
tests whether the page's algs can finish each cube; it doesn't test the page's order of cases
(model.py's checks do that). The 'when' words of the conditions are for people: the test doesn't
read them.

Steps 1 and 4 are the 3x3 beginner guide's solver (yellow where it says white), every letter
two-layer. Step 4's moves are checked against the page's step 4 algs. (Page order since
2026-12-21: step 3 = the long tiles home, step 4 = finish the 3x3.) Step 1 is the linked
beginner guide's steps 1 and 2, which counts as the page for step 1 (Boaz, 2026-12-21): its
moves are the beginner guide's own, checked by that guide's model.py, not by algs.json.

Two kinds of cube:
  full      a real scramble (any turn the tiles allow)
  tiles-up  a cube with the 8 edge-half tiles up: random page algs of steps 4-5 in random holds,
            then two-layer and middle turns
Each cube ends as
  solved    page algs only, solved
  stuck     the page's algs can't go on (a gap in the guide), with the step
  FAIL      a check broke: a move that isn't hold + set-up + alg, a turn blocked, a step that
            broke what an earlier step did, or not solved at the end (a bug: exit code 1)
"""
import hashlib
import json
import time
import multiprocessing as mp
import os
import random
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import model as m  # noqa: E402

CACHE = os.path.join(HERE, ".solve-cache.json")
YT = ["", "y", "y2", "y'"]
UT = ["", "U", "U2", "U'"]
S0 = m.run(m.HOLD5B)            # solved, held turned over (white on top), as in 5b-5d
WHOLE = re.compile(r"[xyz][2']?$")


class Fail(Exception):
    pass


class Stuck(Exception):
    pass


# ---------------------------------------------------------------- the allowed algs
def load():
    with open(os.path.join(HERE, "algs.json"), encoding="utf-8") as f:
        db = json.load(f)
    with open(os.path.join(HERE, "index.html"), encoding="utf-8") as f:
        stamps = set(re.findall(r'data-alg="([^"]+)"', f.read()))
    allowed = [c for c in db["cases"] if f'{c["id"]}:{c["secret"]}' in stamps and c.get("conditions")]
    return db, allowed


DB, ALLOWED = load()
ALLOWED_IDS = {c["id"] for c in ALLOWED}
BY_ID = {c["id"]: c for c in ALLOWED}


def step_algs(step):
    return [c for c in ALLOWED if c["step"] == step]


def powers(fam):
    return [fam, fam + "'", fam + "2"]


def options(step):
    """(id, move) for every allowed alg of the step, in every hold and set-up its conditions allow."""
    out = []
    for c in step_algs(step):
        cd = c["conditions"]
        holds = YT if "y" in cd["turns"] else [""]
        setups = [""]
        for fam in cd["setup"]:
            setups = [join(s, p) for s in setups for p in [""] + powers(fam)]
        for t in holds:
            for s in setups:
                out.append((c["id"], join(t, s, c["moves"], inv(t))))
    return out


# ---------------------------------------------------------------- conditions as data
# A case's conditions may have "check": a list of tests on the cube as the reader holds it after
# the hold and the set-up turns (conditions.py gives the format). The solver plays a case only
# where all of them hold. A case without "check" may be played wherever it helps, and every
# result names those cases: their "when" isn't machine-checked yet.
CELL = re.compile(r"([UDFBRL])([1-5])([1-5])$")


def cell(st, name):
    f, r, c = CELL.match(name).groups()
    return m.facelet(st, f, int(r), int(c))


def centre(st, f):
    return m.facelet(st, f, 3, 3)


BAR_SET = {frozenset(b) for b in m.BARS}


def test(st, pred, loc_cache):
    w = pred.split()
    if w[0] == "not":
        return not test(st, " ".join(w[1:]), loc_cache)
    if w[0] == "home" and len(w) == 2:
        f, r, c_ = CELL.match(w[1]).groups()
        pos = m.grid_sticker(f, int(r), int(c_))[0]
        # every sticker of the piece there shows the colour of the centre of the face it is on
        return all(m.STICKERS[st[i]][1] == m.STICKERS[st[m.PIECE_ST[cpos][0]]][1]
                   for i in m.PIECE_ST[pos]
                   for cpos in [tuple(2 * k for k in m.STICKERS[i][1])])
    if w[0] == "place" and len(w) == 2:
        f, r, c_ = CELL.match(w[1]).groups()
        pos = m.grid_sticker(f, int(r), int(c_))[0]
        # the piece there has the colours of the centres of the faces it touches, in any twist
        centre_col = lambda i: m.STICKERS[st[m.PIECE_ST[tuple(2 * k for k in m.STICKERS[i][1])][0]]][1]
        return (sorted(m.STICKERS[st[i]][1] for i in m.PIECE_ST[pos])
                == sorted(centre_col(i) for i in m.PIECE_ST[pos]))
    if len(w) == 3 and w[1] in ("=", "!="):
        same = cell(st, w[0]) == centre(st, w[2])
        return same if w[1] == "=" else not same
    if w[0] == "tile" and len(w) == 3:
        if "inv" not in loc_cache:
            loc_cache["inv"] = {v: k for k, v in m.where(st).items()}    # place -> home piece
        a, b = (m.grid_sticker(*(lambda g: (g[0], int(g[1]), int(g[2])))(CELL.match(x).groups()))[0] for x in w[1:])
        return frozenset((loc_cache["inv"][a], loc_cache["inv"][b])) in BAR_SET
    if w[0] in ("empty", "full") and len(w) == 3:
        if "tp" not in loc_cache:
            loc_cache["tp"] = set(v for v in m.tile_places(st).values() if v)
        has = (w[1], w[2]) in loc_cache["tp"]
        return has if w[0] == "full" else not has
    raise ValueError(f"unknown condition test {pred!r}")


def holds(st, preds):
    """preds: a list of tests (all must hold), or a list of such lists (any one of them)."""
    cache = {}
    if preds and isinstance(preds[0], list):
        return any(all(test(st, p, cache) for p in alt) for alt in preds)
    return all(test(st, p, cache) for p in preds)


UNCHECKED = sorted(c["id"] for c in ALLOWED if not c["conditions"].get("check"))


def candidates(st, step):
    """(id, move) for each allowed case of the step, in each hold and set-up its conditions
    allow, where its check holds (cases without a check: everywhere)."""
    out = []
    groups = {}
    for c in step_algs(step):
        cd = c["conditions"]
        groups.setdefault(("y" in cd["turns"], tuple(cd["setup"])), []).append(c)
    for (ty, fams), cs in groups.items():
        setups = [""]
        for fam in fams:
            setups = [join(x, q) for x in setups for q in [""] + powers(fam)]
        for t in (YT if ty else [""]):
            for su in setups:
                pre = join(t, su)
                if su and not m.legal(su, m.run(t, st) if t else st, m.BARS):
                    continue
                s1 = m.run(pre, st) if pre else st
                for c in cs:
                    chk = c["conditions"].get("check")
                    if chk and not holds(s1, chk):
                        continue
                    out.append((c["id"], join(pre, c["moves"], inv(t))))
    return out


def verify(seq, step, trailing=(), st0=None):
    """The ids of the algs that make up seq (whole-cube turns anywhere, each alg after its allowed
    set-up turns), or None if it isn't made of the step's allowed algs. Turns of the families in
    `trailing` may end the step (lining up). Given the cube before seq (st0), each alg must also
    start where its conditions' check holds."""
    toks = seq.split()
    algs = [(c["id"], c["conditions"]["setup"], c["moves"].split(), c["conditions"].get("check"))
            for c in step_algs(step)]
    memo = {}
    states = {0: st0}

    def state(j):
        if j not in states:
            states[j] = m.run(" ".join(toks[:j]), st0)
        return states[j]

    def go(i):
        if i == len(toks):
            return []
        if i in memo:
            return memo[i]
        memo[i] = None
        if WHOLE.match(toks[i]):
            r = go(i + 1)
            if r is not None:
                memo[i] = r
                return r
        if all(WHOLE.match(t) or t.rstrip("2'") in trailing for t in toks[i:]):
            memo[i] = []
            return []
        for cid, fams, mv, chk in algs:
            starts = [i]
            for fam in fams:            # each family in order, turned as often as needed
                more = list(starts)
                for j in more:
                    if j < len(toks) and (toks[j].rstrip("2'") == fam or WHOLE.match(toks[j])) and j + 1 not in more:
                        more.append(j + 1)      # (whole-cube turns may come between: the hold)
                starts = more
            for j in set(starts):
                if toks[j:j + len(mv)] == mv and (st0 is None or not chk or holds(state(j), chk)):
                    r = go(j + len(mv))
                    if r is not None:
                        memo[i] = [cid] + r
                        return memo[i]
        return None
    return go(0)


def join(*parts):
    return " ".join(p for p in parts if p)


def inv(s):
    return m.invert(s) if s else ""


# ---------------------------------------------------------------- following the page
class Run:
    def __init__(self, st):
        self.st = st
        self.n = 0
        self.used = Counter()

    def play(self, seq, step, ids=None, trailing=()):
        if not seq:
            return
        got = verify(seq, step, trailing, self.st) if ids is None else ids
        if got is None:
            raise Fail(f"step {step}: {seq!r} is not hold + set-up + a page alg of step {step}")
        try:
            self.st = m.run(seq, self.st, m.BARS, check=True)
        except m.Blocked as e:
            raise Fail(f"step {step}: turn {e} blocked in {seq}")
        self.n += sum(1 for t in seq.split() if not WHOLE.match(t))
        self.used.update(got)

    def turn(self, seq):
        """Whole-cube turns only (the hold)."""
        if seq:
            assert all(WHOLE.match(t) for t in seq.split()), seq
            self.st = m.run(seq, self.st)


def centres_home(st):
    return all(st[m.PIECE_ST[c][0]] == m.PIECE_ST[c][0] for c in m.POSITIONS if m.kind(c) == "centre")


def hold_by_centres(r):
    for t in m.WHOLE_TURNS:
        if centres_home(m.run(t, r.st) if t else r.st):
            r.turn(t)
            return
    raise Fail("no hold with the centres home")


def beginner():
    bg = m._beginner()
    bg.COLOUR = {**bg.COLOUR, "U": "white", "D": "yellow"}     # yellow where it says white
    return bg


YELLOW_LAYER = [p for p in m.POSITIONS if p[1] == 2 and m.kind(p) in ("corner", "midge")]


def yellow_ok(st):
    return centres_home(st) and all(st[i] == i for p in YELLOW_LAYER for i in m.PIECE_ST[p])


def down(st):
    return [h for h, at in m.tile_places(st).items() if at is None]


STEP1_CHECKED = bool(step_algs("1"))


def beginner_moves(st, stages):
    """The beginner solver's moves (two-layer), one string per play()."""
    bg = beginner()
    s = bg.Solver(m.to_3x3(st, bg))
    segs = []
    orig = s.play

    def play(seq):
        if seq:
            segs.append(m.wide(seq))
        orig(seq)
    s.play = play
    for st_ in stages:
        getattr(s, st_)()
    return " ".join(segs)


def step1(r):
    hold_by_centres(r)
    seq = beginner_moves(r.st, ["cross", "corners"])
    if STEP1_CHECKED:
        r.play(seq, "1", trailing=("Uw", "Dw"))
    else:                                    # the linked beginner guide counts as step 1 (Boaz)
        r.st = m.run(seq, r.st, m.BARS, check=True)
        r.n += len(seq.split())
        r.used["(step 1: the linked beginner guide)"] += 1
    hold_by_centres(r)
    if not yellow_ok(r.st):
        raise Fail("step 1: the yellow layer is not done")


def greedy(r, step, score, keep, goal, limit=40, trailing=()):
    """Play allowed moves that raise score (keeping keep), one at a time; if none, two in a row."""
    cur = score(r.st)
    for _ in range(limit):
        if cur >= goal:
            return
        best = None
        firsts = []
        for cid, seq in candidates(r.st, step):
            if not m.legal(seq, r.st, m.BARS):
                continue
            nx = m.run(seq, r.st)
            if keep(nx):
                s = score(nx)
                firsts.append((cid, seq, nx))
                if s > cur and (best is None or s > best[0]):
                    best = (s, [cid], seq)
        if best is None:
            for cid1, seq1, st1 in firsts:
                for cid, seq in candidates(st1, step):
                    if not m.legal(seq, st1, m.BARS):
                        continue
                    nx = m.run(seq, st1)
                    if keep(nx):
                        s = score(nx)
                        if s > cur and (best is None or s > best[0]):
                            best = (s, [cid1, cid], join(seq1, seq))
        if best is None:
            raise Stuck(f"step {step}: no page alg goes on (score {cur} of {goal})")
        if verify(best[2], step) is None:
            raise Fail(f"step {step}: the solver's own move {best[2]!r} doesn't verify")
        r.play(best[2], step, best[1])
        cur = best[0]
    if cur < goal:
        raise Stuck(f"step {step}: does not end (score {cur} of {goal})")




def step2_order():
    """The page's step 2 list, top to bottom (model.STEP2_LIST; a mirror pair is one picture)."""
    out = []
    for _, _, _, opts in m.STEP2_LIST:
        out += [c for c, _, _ in opts if c not in out]
    return out


def step2(r, limit=60):
    """Step 2 as the page tells it (Boaz, 2026-12-21: one list): play the first picture from the
    top that matches (its check holds in some hold and set-up) with no turn blocked, then look again
    from Picture 1. Stuck if nothing matches, or if the cube comes back to a position (a loop)."""
    order = [c for c in step2_order() if c in ALLOWED_IDS]
    seen = {r.st}
    for _ in range(limit):
        if not down(r.st):
            return
        by = {}
        for cid, seq in candidates(r.st, "2"):
            by.setdefault(cid, []).append(seq)
        for cid in order:
            ok = [q for q in by.get(cid, ()) if m.legal(q, r.st, m.BARS)]
            if ok:
                r.play(ok[0], "2", [cid])
                if not yellow_ok(r.st):
                    raise Fail(f"step 2: {cid} broke the yellow layer")
                if r.st in seen:
                    raise Stuck(f"step 2: the list loops ({len(down(r.st))} tiles down)")
                seen.add(r.st)
                break
        else:
            raise Stuck(f"step 2: no picture of the list matches ({len(down(r.st))} tiles down)")
    raise Stuck("step 2: the list does not end")


def step4(r):
    """Page step 5 (since 2026-12-21): finish the 3x3; the tiles and the yellow centres must stay home."""
    seq = beginner_moves(r.st, ["solve"])
    r.play(seq, "5", trailing=("Uw", "Dw"))
    for t in m.WHOLE_TURNS:
        if m.frame_ok(m.run(t, r.st) if t else r.st):
            r.turn(t)
            break
    else:
        raise Fail("step 5: the 3x3 is not solved")
    if down(r.st) or tiles_home(r.st) < 8:
        raise Fail("step 5: a long tile left its home")
    if sum(m.on_top(r.st, p) for p in m.TOP_CENTRES) < len(m.TOP_CENTRES):
        raise Fail("step 5: a yellow centre left the yellow face")


TILE_ST = [i for p, q in m.EDGE_TILES for x in (p, q) for i in m.PIECE_ST[x]]


def tiles_home(st):
    return sum(all(st[i] == i for x in (p, q) for i in m.PIECE_ST[x]) for p, q in m.EDGE_TILES)


def step3(r):
    """Page step 3 (since 2026-12-21, Boaz: "swap step 3 and 4"): the long tiles home, right after
    step 2. Only the yellow layer must stay; the rest of the 3x3 is finished in step 4."""
    greedy(r, "3", tiles_home, lambda st: yellow_ok(st) and not down(st), 8)


UWT = ["", "Uw", "Uw2", "Uw'"]


def aligned(st, turns, ok):
    for u in turns:
        if ok(m.run(u, st) if u else st):
            return u
    return None


def step5a(r):
    """Page step 4 (since 2026-12-21): the yellow centres, before the 3x3 is finished: keep the yellow
    layer and the tiles home (lined up by a Uw turn)."""
    base = lambda s: yellow_ok(s) and all(s[i] == i for i in TILE_ST)  # noqa: E731
    def keep(st):
        return aligned(st, UWT, base) is not None
    greedy(r, "4", lambda st: sum(m.on_top(st, p) for p in m.TOP_CENTRES), keep, len(m.TOP_CENTRES))
    u = aligned(r.st, UWT, base)
    r.play(u, "4", trailing=("Uw",))


SLOTS5C = list(m.SLOT5C.values())
SIDE5B = [(-p[0], -p[1], p[2]) for p in m.SIDE_HALVES]           # held turned over
YELLOW_CENTRE_ST = [i for p in m.POSITIONS if m.kind(p) in ("x", "t") and p[1] == -2 for i in m.PIECE_ST[p]]
NONCENTRE = [p for p in m.POSITIONS if m.kind(p) not in ("x", "t")]
S0U = [m.run(u, S0) if u else S0 for u in UT]


def yellow_centres_ok(st):
    return all(m.STICKERS[st[i]][1] == m.STICKERS[S0[i]][1] for i in YELLOW_CENTRE_ST)


def keep_except(st, free):
    """Every non-centre piece but `free` as solved (after some U), yellow centres yellow."""
    ps = [i for p in NONCENTRE if p not in free for i in m.PIECE_ST[p]]
    return yellow_centres_ok(st) and any(all(st[i] == s[i] for i in ps) for s in S0U)


def step5b(r):
    score = lambda st: max(sum(all(st[i] == s[i] for i in m.PIECE_ST[p]) for p in SIDE5B) for s in S0U)
    greedy(r, "6a", score, lambda st: keep_except(st, set(SIDE5B) | set(SLOTS5C)), len(SIDE5B))
    u = aligned(r.st, UT, keep5c)          # the white layer lined up: as 5c starts
    if u is None:
        raise Fail("step 5b: the cube doesn't line up")
    r.play(u, "6a", trailing=("U",))


def score5c(st):
    return sum(all(st[i] == S0[i] for i in m.PIECE_ST[p]) for p in SLOTS5C)


def keep5c(st):
    return all(st[i] == S0[i] for p in NONCENTRE if p not in SLOTS5C for i in m.PIECE_ST[p]) and yellow_centres_ok(st)


def step5c(r, parity_done=False):
    try:
        greedy(r, "6b", score5c, keep5c, 8)
    except Stuck:
        if parity_done or score5c(r.st) != 6 or not m.white_parity(r.st, S0) or "s6b-parity" not in BY_ID:
            raise
        r.play(BY_ID["s6b-parity"]["moves"], "6b", ["s6b-parity"])
        step5b(r)
        step5c(r, True)


CENTRE_ST = [i for p in m.POSITIONS if m.kind(p) in ("x", "t") for i in m.PIECE_ST[p]]
SIDE_CENTRE_ST = [i for i in CENTRE_ST if m.STICKERS[i][0][1] != 2]     # white top is the store
OTHER_ST = [i for p in NONCENTRE for i in m.PIECE_ST[p]]


def step5d(r):
    score = lambda st: sum(m.STICKERS[st[i]][1] == m.STICKERS[S0[i]][1] for i in SIDE_CENTRE_ST)
    keep = lambda st: any(all(st[i] == s[i] for i in OTHER_ST) for s in S0U)
    greedy(r, "6c", score, keep, len(SIDE_CENTRE_ST), limit=80)
    u = aligned(r.st, UT, m.solved)
    if u is None:
        raise Fail("step 5d: not solved after any U turn")
    r.play(u, "6c", trailing=("U",))


# Page order since 2026-12-21 (Boaz): 1, 2, 3 tiles home, 4 yellow centres (step5a below), 5 finish the
# 3x3 (step4 below), then 6a-6c turned over (step5b-step5d below). Function names are the old ones.
STEPS = [("1", step1), ("2", step2), ("3", step3), ("4", step5a), ("5", step4),
         ("hold", lambda r: r.turn(m.HOLD5B)), ("6a", step5b), ("6b", step5c), ("6c", step5d)]


def follow(st):
    """(result, info, ids used, turns): result solved / stuck / FAIL."""
    r = Run(st)
    try:
        for name, f in STEPS:
            f(r)
        return "solved", "", dict(r.used), r.n
    except Stuck as e:
        return "stuck", str(e), dict(r.used), r.n
    except Fail as e:
        return "FAIL", str(e), dict(r.used), r.n
    except Exception as e:      # a bug in the test or the model counts as a failure too
        return "FAIL", f"{type(e).__name__}: {e}", dict(r.used), r.n


def tiles_up_mix(rng):
    """The 8 edge-half tiles up; everything else mixed with page algs and two-layer turns."""
    st = m.SOLVED
    later = [c for c in ALLOWED if c["step"] in ("3", "4", "6a", "6b", "6c")]
    for _ in range(30):
        c = rng.choice(later)
        hold = m.HOLD5B if c["conditions"]["hold"] == "white up" else ""
        t = rng.choice(YT)
        u = rng.choice(UT) if c["step"] in ("6a", "6c") else ""
        seq = join(hold, t, u, c["moves"], inv(t), inv(hold))
        if m.legal(seq, st, m.BARS):
            st = m.run(seq, st)
    if rng.random() < 0.5 and "s6b-parity" in BY_ID:
        st = m.run(join(m.HOLD5B, BY_ID["s6b-parity"]["moves"], inv(m.HOLD5B)), st)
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
    return (kind, i) + follow(make(kind, seed, i))


def code_key():
    h = hashlib.sha1(DB["version"].encode())
    for f in ("model.py", "solve_test.py", "index.html", os.path.join("..", "beginner-3x3", "model.py")):
        with open(os.path.join(HERE, f), "rb") as fh:
            h.update(fh.read())
    return h.hexdigest()[:12]


PROGRESS_FILE = None     # --progress FILE: the bar also goes to this file, rewritten at every 1%
PROGRESS_DONE = []       # finished runs, kept at the top of that file


class Progress:
    """A progress bar on stderr: share done, cubes, time so far and time left. On a terminal it
    redraws one line; in a log (CI) it prints a line at every 10%. With --progress FILE it also
    rewrites FILE at every 1%, so someone can open it while the test runs."""
    def __init__(self, label, n):
        self.label, self.n, self.k, self.t0 = label, n, 0, time.time()
        self.tty = sys.stderr.isatty()
        self.last = 0

    def line(self):
        el = time.time() - self.t0
        left = el / self.k * (self.n - self.k) if self.k else 0
        pct = 100 * self.k // self.n
        fill = pct // 5
        return (f"  {self.label:14} [{'#' * fill}{'.' * (20 - fill)}] {pct:3}%  {self.k}/{self.n}"
                f"  {el:5.0f}s so far, about {left:4.0f}s left")

    def step(self):
        self.k += 1
        pct = 100 * self.k // self.n
        if PROGRESS_FILE and (pct != self.last or self.k == self.n):
            with open(PROGRESS_FILE, "w") as f:
                f.write("\n".join(PROGRESS_DONE + [self.line(), time.strftime("updated %H:%M:%S UTC", time.gmtime())]) + "\n")
        if self.tty:
            if pct != self.last or self.k == self.n:
                sys.stderr.write("\r" + self.line())
                sys.stderr.flush()
        elif pct // 10 != self.last // 10 and pct % 10 == 0 or self.k == self.n:
            sys.stderr.write(self.line() + "\n")
            sys.stderr.flush()
        self.last = pct

    def done(self):
        PROGRESS_DONE.append(self.line())
        if self.tty:
            sys.stderr.write("\r" + " " * 90 + "\r")
            sys.stderr.flush()


def report(kind, n, seed, rows):
    solved = [t for _, _, r, _, _, t in rows if r == "solved"]
    stuck = Counter(x.split(":")[0] for _, _, r, x, _, _ in rows if r == "stuck")
    fails = [(i, x) for _, i, r, x, _, _ in rows if r == "FAIL"]
    line = f"{kind:8} {n:5}: {len(solved)} solved"
    if solved:
        line += f" ({min(solved)}-{max(solved)} turns, mean {sum(solved) // len(solved)})"
    line += f", {sum(stuck.values())} stuck, {len(fails)} FAIL"
    out = [line]
    for k, v in sorted(stuck.items()):
        ex = [i for _, i, r, x, _, _ in rows if r == "stuck" and x.startswith(k + ":")][:40]
        out.append(f"           stuck in {k}: {v}   e.g. {kind}:{seed}:" + " ".join(map(str, ex)))
    cubes = Counter(k for *_, u, _ in rows for k in u)
    out.append("           ids used (cubes): " + ", ".join(f"{k} {v}" for k, v in sorted(cubes.items())))
    for i, x in fails[:10]:
        out.append(f"   FAIL {kind}:{seed}:{i}  {x}")
    return out, len(fails)


def main():
    args = sys.argv[1:]
    print(f"cases version {DB['version']}: {len(ALLOWED)} algs on the page and in algs.json"
          + ("" if STEP1_CHECKED else "; step 1 = the linked beginner guide (counts as the page, Boaz 2026-12-21)"))
    if UNCHECKED:
        print(f"conditions without a machine check ({len(UNCHECKED)}): used wherever they help, so results for "
              "their steps are 'model', not 'the guide': " + " ".join(UNCHECKED))
    if "--replay" in args:
        kind, seed, i = args[args.index("--replay") + 1].split(":")
        print(follow(make(kind, int(seed), int(i))))
        return
    seed = int(args[args.index("--seed") + 1]) if "--seed" in args else 1
    use_cache = "--no-cache" not in args
    global PROGRESS_FILE
    if "--progress" in args:
        PROGRESS_FILE = args[args.index("--progress") + 1]
    sizes = [int(a) for k, a in enumerate(args) if a.isdigit() and (k == 0 or args[k - 1] != "--seed")] or [10, 100, 1000]
    key = code_key()
    cache = {}
    if use_cache and os.path.exists(CACHE):
        with open(CACHE) as f:
            cache = json.load(f)
    total_fail = 0
    with mp.Pool() as pool:
        for n in sizes:
            for kind in ("full", "tiles-up"):
                ck = f"{key}:{kind}:{n}:{seed}"
                if ck in cache:
                    lines, nf = cache[ck]
                    print("\n".join(lines) + "   (cached)")
                else:
                    rows = []
                    bar = Progress(f"{kind} {n}", n)
                    for row in pool.imap(one, [(kind, seed, i) for i in range(n)], chunksize=4):
                        rows.append(row)
                        bar.step()
                    bar.done()
                    lines, nf = report(kind, n, seed, rows)
                    print("\n".join(lines))
                    cache[ck] = [lines, nf]
                total_fail += nf
                sys.stdout.flush()
    if use_cache:
        with open(CACHE, "w") as f:
            json.dump(cache, f, indent=0)
    if total_fail:
        print(f"FAIL: {total_fail} cubes failed a check")
        sys.exit(1)
    print("ok  no check failed (stuck cubes are gaps in the guide, not failures)")


if __name__ == "__main__":
    main()
