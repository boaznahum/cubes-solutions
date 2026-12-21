"""Step 4 before step 3: what does it cost when only the yellow layer must be kept?
(Boaz, 2026-12-21: "If we do step 4 before 3 we have less pieces to preserve, can you measure the cost".)

Shortest move sequences (any single, inner, two-layer or middle turn the tiles allow; no whole-cube
turns) that end with the yellow layer whole (top corners, top edge middles, the 6 centres) and the
8 edge-half tiles up in a given order. Small pieces and the rest of the 3x3 may end anywhere.
Meet in the middle: a forward search from solved (depth D1) and a backward search from each target
order (depth D2), on the pieces that matter (the 16 tiles' 32 pieces and the 6 centres).

Prints, for each kind of swap and for every order of the 8 tiles, the fewest turns, against the
page's step 4 (3x3 kept: front-back swap 3 turns, neighbour swap 7).

Usage (from the repository root): python3 tools/bandaged-5x5/step4_yellow_only_search.py [D1] [D2]
"""
import multiprocessing as mp
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5"))
import model as m  # noqa: E402

BASES = ["U", "D", "F", "B", "R", "L", "u", "d", "f", "b", "r", "l",
         "Uw", "Dw", "Fw", "Bw", "Rw", "Lw", "M", "E", "S"]
MOVES = [b + s for b in BASES for s in ("", "'", "2")]
INV = {mv: m.invert(mv) for mv in MOVES}
PERM = {mv: m.perm(mv) for mv in MOVES}
SPEC = {mv: m.move_spec(mv) for mv in MOVES}

PIECES = sorted({x for bar in m.BARS for x in bar} | {p for p in m.POSITIONS if m.kind(p) == "centre"})
TRACK = [i for p in PIECES for i in m.PIECE_ST[p]]          # sticker ids we follow
REP = {p: TRACK.index(m.PIECE_ST[p][0]) for p in PIECES}     # index of one sticker of each piece
BAR_IDX = [(REP[a], REP[b]) for a, b in m.BARS]
POS = [s[0] for s in m.STICKERS]                             # slot -> position


def proj(state):
    """slot of each tracked sticker (state[slot] = sticker)."""
    at = {s: i for i, s in enumerate(state)}
    return tuple(at[t] for t in TRACK)


def step(pr, mv):
    pm = PERM[mv]
    return tuple(pm[s] for s in pr)


def ok(pr, mv):
    ax, layers, _ = SPEC[mv]
    for a, b in BAR_IDX:
        if (POS[pr[a]][ax] in layers) != (POS[pr[b]][ax] in layers):
            return False
    return True


def same_axis(a, b):
    return SPEC[a][0] == SPEC[b][0]


def forward(depth):
    """proj -> shortest word, from solved."""
    start = proj(m.SOLVED)
    seen = {start: ""}
    front = [(start, "")]
    for _ in range(depth):
        nxt = []
        for pr, w in front:
            last = w.split()[-1] if w else None
            for mv in MOVES:
                if last and same_axis(last, mv) and SPEC[last][1] == SPEC[mv][1]:
                    continue
                if not ok(pr, mv):
                    continue
                q = step(pr, mv)
                if q not in seen:
                    seen[q] = (w + " " + mv).strip()
                    nxt.append((q, seen[q]))
        front = nxt
    return seen


def targets():
    """Every order of the 8 tiles (yellow layer kept), built from the page's swaps: key -> state."""
    home = {m.tile_place(p): m.tile_place(p) for p, q in m.EDGE_TILES}
    gens = [" ".join(s for s in (t, seq, m.invert(t) if t else "") if s)
            for t in ("", "y", "y2", "y'") for seq in m.STEP4.values()]
    seen = {tuple(sorted(home.items())): m.SOLVED}
    todo = [m.SOLVED]
    while todo:
        st = todo.pop()
        for g in gens:
            n = m.run(g, st)
            key = tuple(sorted(m.tile_places(n).items()))
            if key not in seen:
                seen[key] = n
                todo.append(n)
    return seen


FWD = None


def best(args):
    """Fewest turns from solved to the target (and the word), backward search to depth d2."""
    key, st, d2 = args
    goal = proj(st)
    if goal in FWD:
        return key, len(FWD[goal].split()), FWD[goal]
    bestn, bestw = None, None
    front = [(goal, "")]          # (proj, word that takes this proj to the goal)
    seen = {goal}
    for d in range(1, d2 + 1):
        nxt = []
        for pr, w in front:
            first = w.split()[0] if w else None
            for mv in MOVES:
                if first and same_axis(first, mv) and SPEC[first][1] == SPEC[mv][1]:
                    continue
                x = step(pr, INV[mv])
                if not ok(x, mv) or x in seen:
                    continue
                seen.add(x)
                ww = (mv + " " + w).strip()
                if x in FWD:
                    n = len(FWD[x].split()) + d
                    if bestn is None or n < bestn:
                        bestn, bestw = n, (FWD[x] + " " + ww).strip()
                nxt.append((x, ww))
        front = nxt
        if bestn is not None:
            return key, bestn, bestw
    return key, None, None


def swaps(key):
    """How many tiles are out of place."""
    return sum(1 for h, at in key if h != at)


def main():
    global FWD
    d1 = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    d2 = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    FWD = forward(d1)
    print(f"forward search: {len(FWD)} positions within {d1} turns")
    tg = targets()
    print(f"{len(tg)} orders of the 8 tiles")
    with mp.Pool() as pool:
        res = pool.map(best, [(k, st, d2) for k, st in tg.items()], chunksize=4)
    # check every word: allowed, yellow kept, tiles where they should be
    for key, n, w in res:
        if w:
            st = m.run(w, m.SOLVED, m.BARS, check=True)
            assert proj(st) == proj(tg[key]), (key, w)
    single = {}
    for key, n, w in res:
        wrong = [(h, at) for h, at in key if h != at]
        if len(wrong) == 2:
            (h1, a1), _ = wrong
            kind = "front-back" if {h1[0], a1[0]} in ({"F", "B"}, {"L", "R"}) else "neighbour"
            single.setdefault(kind, []).append((n, w))
    for kind, lst in sorted(single.items()):
        ns = Counter(n for n, w in lst)
        ex = min((x for x in lst if x[0] is not None), default=(None, None), key=lambda x: x[0])
        print(f"one swap, {kind}: fewest turns {dict(ns)} (None = more than {d1 + d2}); e.g. {ex[1]}")
    for key, n, w in sorted(res, key=lambda r: (r[1] is None, r[1] or 0)):
        if n:
            st = m.run(w)
            moved = ", ".join(f"{h[0]}{h[1]}->{at[0]}{at[1]}" for h, at in key if h != at)
            print(f"  {n} turns: {w:28} 3x3 kept: {'yes' if m.frame_ok(st) else 'no '}  tile from its home -> now at: {moved}")
    dist = Counter(n for k, n, w in res)
    print(f"whole step 4 at once, fewest turns per order (None = more than {d1 + d2}): {dict(sorted(dist.items(), key=lambda x: (x[0] is None, x[0] or 0)))}")


if __name__ == "__main__":
    main()
