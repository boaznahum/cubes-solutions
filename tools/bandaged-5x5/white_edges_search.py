"""White edges (page step 6b; model.py STEP5C): the first design search (2026-12-21), Boaz's
edge-filling approach: fill the front edge's two halves, turn U, fill the next edge.

Held as on the page (z2: yellow at the bottom, blue in front, white on top). Uses the side-edge
search (side_edges_search.py), turned over, and keeps the 3-cycles that move only white edge halves
(the top layer, y = 2) and are never blocked after any U turn. Then prints:
1. those top-only 3-cycles (found: 12, of 8 moves, each touching 3 different edges);
2. for the front edge's halves (F-right, F-left), which top slots a sequence brings a half from,
   with a set-up turn and / or a U turn around it, and where the third half goes;
3. pairs of them done back to back that move only 3 halves lying in two edges (an 8-move one
   never does), for the last two edges.

What the page uses was designed after this, by another session (STEP5C, STEP5C_LAST, check_step5c).
Pieces are named by their stickers (frozenset), not by one sticker slot: one slot gave wrong answers.

Usage (from the repository root): python3 tools/bandaged-5x5/white_edges_search.py
Takes a few minutes (the side-edge search).
"""
import collections
import itertools
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import side_edges_search as SE  # noqa: E402

M, S0 = SE.M, SE.S0
NAMES = {(1, 2, 2): "F-right", (-1, 2, 2): "F-left", (2, 2, 1): "R-front", (2, 2, -1): "R-back",
         (1, 2, -2): "B-right", (-1, 2, -2): "B-left", (-2, 2, 1): "L-front", (-2, 2, -1): "L-back"}
EDGE = {p: n.split("-")[0] for p, n in NAMES.items()}


def pid(st, p):
    return frozenset(st[i] for i in M.PIECE_ST[p])


ID0 = {pid(S0, p): p for p in M.POSITIONS}


def top_cycle(seq):
    """{from: to} if seq (held) moves exactly 3 pieces, all white edge halves, else None."""
    st = SE.run(seq, S0)
    if st is None:
        return None
    mv = [p for p in M.POSITIONS if pid(st, p) != pid(S0, p)]
    if len(mv) != 3 or not all(p in NAMES for p in mv):
        return None
    return {ID0[pid(st, p)]: p for p in mv}


def fmt(cyc):
    return ", ".join(f"{NAMES[a]} -> {NAMES[b]}" for a, b in cyc.items())


def main():
    t = time.time()
    res = SE.search()
    print(len(res), "edge-half 3-cycles (yellow on top),", round(time.time() - t), "s")
    tops = {}
    for seq in res:
        fs = SE.turn_over(seq)
        if not SE.never_blocked(fs):
            continue
        c = top_cycle(fs)
        if c:
            tops[fs] = c
    print(f"\n1. {len(tops)} top-only 3-cycles, never blocked after any U turn:")
    for fs, c in sorted(tops.items()):
        print(f"   {fs:32} {fmt(c)}   edges: {len({EDGE[p] for p in c})}")

    print("\n2. Into the front edge (with a set-up turn and / or a U turn around the sequence):")
    setups = [""] + [m + s for m in ["F", "R", "L", "f", "r", "l", "U", "Fw", "Rw", "Lw", "M", "S", "u"]
                     for s in ("", "'", "2")]
    cov = collections.defaultdict(set)
    singles = sorted(set(tops) | {M.invert(s) for s in tops})       # each one's inverse is often in the list too
    for seq0 in singles:
        for x in setups:
            seq = f"{x} {seq0} {M.invert(x)}".strip() if x else seq0
            if not SE.never_blocked(seq):
                continue
            for u in ("", "U", "U2", "U'"):
                full = f"{u} {seq} {M.invert(u)}".strip() if u else seq
                c = top_cycle(full)
                if not c:
                    break
                for a, bb in c.items():
                    if bb in ((1, 2, 2), (-1, 2, 2)):
                        third = [q for q in c if q not in (a, bb)][0]
                        cov[(NAMES[bb], NAMES[a])].add((len(full.split()), full, NAMES[third]))
    for key in sorted(cov):
        n, full, third = sorted(cov[key])[0]
        print(f"   to {key[0]:8} from {key[1]:8} ({len(cov[key])} ways) shortest: {full}   third half: {third}")

    print("\n3. Two back to back, moving only 3 halves in two edges:")
    pairs = []
    for s1, s2 in itertools.product(singles, repeat=2):
        c = top_cycle(f"{s1} {s2}")
        if c and len({EDGE[p] for p in c}) == 2:
            pairs.append((f"{s1} {s2}", c))
    print(f"   {len(pairs)} found; those in the front and right edges:")
    for seq, c in sorted(pairs):
        if {EDGE[p] for p in c} == {"F", "R"}:
            print(f"   {seq}   {fmt(c)}")


if __name__ == "__main__":
    main()
